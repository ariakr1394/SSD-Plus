import machine
import framebuf
import math
import time as _time


class SSDP:

    def __init__(self):

        self.display = None
        self.i2c = None
        self.buffer = None

        self.width = 128
        self.height = 64
        self.address = 0x3C
        self.freq = 400000

        self.scl = None
        self.sda = None
        self.bus_id = 0

        self.objects = []
        self.pending = []
        self.rotations = {}
        self.hidden = set()

        self._replaying = False

    def init(self, scl=None, sda=None, address=0x3C,
             width=128, height=64, freq=400000):

        self.scl = scl if scl is not None else machine.Pin(17)
        self.sda = sda if sda is not None else machine.Pin(16)

        self.address = address
        self.width = width
        self.height = height
        self.freq = freq

        self.i2c = machine.I2C(
            self.bus_id,
            scl=self.scl,
            sda=self.sda,
            freq=self.freq
        )

        self.buffer = bytearray(
            self.width * self.height // 8
        )

        self.display = framebuf.FrameBuffer(
            self.buffer,
            self.width,
            self.height,
            framebuf.MONO_VLSB
        )

        self.objects = []
        self.pending = []
        self.rotations = {}
        self.hidden = set()

        commands = (
            0xAE, 0x20, 0x00, 0x40, 0xA1, 0xA8,
            self.height - 1, 0xC8, 0xD3, 0x00,
            0xDA, 0x12 if self.height == 64 else 0x02,
            0xD5, 0x80, 0xD9, 0xF1,
            0xDB, 0x30, 0x81, 0xCF,
            0xA4, 0xA6, 0x8D, 0x14, 0xAF
        )

        for command in commands:
            self._command(command)

        self.update()

        return self

    def _command(self, command):

        self.i2c.writeto(
            self.address,
            bytes([0x00, command])
        )

    def _data(self, data):

        for i in range(0, len(data), 16):

            self.i2c.writeto(
                self.address,
                b'\x40' + data[i:i + 16]
            )

    def _submit(self, object_id, method, args, autoupdate):

        command = (object_id, method, args)

        if autoupdate:

            self.objects.append(command)
            self._render_and_send()

        else:

            self.pending.append(command)

    def delete(self, object_id, autoupdate=True):

        self.objects = [
            obj for obj in self.objects
            if obj[0] != object_id
        ]

        self.pending = [
            obj for obj in self.pending
            if obj[0] != object_id
        ]

        self.rotations.pop(object_id, None)
        self.hidden.discard(object_id)

        if autoupdate:
            self._render_and_send()

    def hide(self, object_id, autoupdate=True):

        found = any(
            obj[0] == object_id
            for obj in self.objects
        )

        if not found:
            return

        self.hidden.add(object_id)

        if autoupdate:
            self._render_and_send()

    def show(self, object_id, autoupdate=True):

        if object_id not in self.hidden:
            return

        self.hidden.remove(object_id)

        if autoupdate:
            self._render_and_send()

    def clear(self):

        self.objects = []
        self.pending = []
        self.rotations = {}
        self.hidden = set()

        if self.display is not None:

            self.display.fill(0)
            self._send_buffer()

    def _rotate_point(self, px, py, cx, cy, angle):

        angle = math.radians(angle)

        dx = px - cx
        dy = py - cy

        nx = cx + dx * math.cos(angle) - dy * math.sin(angle)
        ny = cy + dx * math.sin(angle) + dy * math.cos(angle)

        return int(round(nx)), int(round(ny))

    def _draw_object(self, obj):

        object_id, method, args = obj

        angle = self.rotations.get(object_id, 0)

        if angle and method in ("rect", "trg", "polygon", "_custom_polygon"):

            if method == "rect":

                x1, y1, x2, y2, solid = args

                vertices = [
                    (x1, y1),
                    (x2, y1),
                    (x2, y2),
                    (x1, y2)
                ]

                cx = (x1 + x2) / 2
                cy = (y1 + y2) / 2

            elif method == "trg":

                x1, y1, x2, y2, x3, y3, solid = args

                vertices = [
                    (x1, y1),
                    (x2, y2),
                    (x3, y3)
                ]

                cx = sum(p[0] for p in vertices) / 3
                cy = sum(p[1] for p in vertices) / 3

            elif method == "polygon":

                points, x, y, radius, solid = args

                vertices = []

                for i in range(points):

                    a = math.radians(
                        -90 + (360 / points) * i
                    )

                    vertices.append((
                        int(x + radius * math.cos(a)),
                        int(y + radius * math.sin(a))
                    ))

                cx = x
                cy = y

            else:

                vertices, solid = args

                cx = sum(p[0] for p in vertices) / len(vertices)
                cy = sum(p[1] for p in vertices) / len(vertices)

            rotated = [
                self._rotate_point(px, py, cx, cy, angle)
                for px, py in vertices
            ]

            self._custom_polygon_draw(rotated, solid)
            return

        if method == "write":

            text, x, y, vertical = args

            self.write(
                text,
                x,
                y,
                autoupdate=False,
                id=object_id,
                vertical=vertical
            )

        else:

            getattr(self, method)(
                *args,
                autoupdate=False,
                id=object_id
            )

    def _render_and_send(self):

        if self.display is None:
            return

        self.display.fill(0)

        self._replaying = True

        try:

            for obj in self.objects:

                if obj[0] in self.hidden:
                    continue

                self._draw_object(obj)

        finally:

            self._replaying = False

        self._send_buffer()

    def _send_buffer(self):

        self._command(0x21)
        self._command(0)
        self._command(self.width - 1)

        self._command(0x22)
        self._command(0)
        self._command((self.height // 8) - 1)

        self._data(self.buffer)

    def update(self):

        if self.display is None:
            return

        if self.pending:

            self.objects.extend(self.pending)
            self.pending = []

        self._render_and_send()

    def off(self):
        self._command(0xAE)

    def on(self):

        self._command(0xAF)
        self.update()

    def _size(self, value):

        if isinstance(value, str):

            return int(
                value.replace("px", "").strip()
            )

        return int(value)

    def write(self, text, x, y,
              autoupdate=True, id=None, vertical=False):

        if self.display is None:
            return

        text = str(text)

        if not self._replaying:

            self._submit(
                id,
                "write",
                (text, x, y, vertical),
                autoupdate
            )

            return

        if vertical:

            for char in text:

                self.display.text(char, x, y, 1)
                y += 8

        else:

            self.display.text(text, x, y, 1)

    def pixel(self, x, y, state,
              autoupdate=True, id=None):

        if self.display is None:
            return

        if not self._replaying:

            self._submit(
                id,
                "pixel",
                (x, y, state),
                autoupdate
            )

            return

        self.display.pixel(
            x, y,
            1 if state else 0
        )

    def get_pixel(self, x, y):

        if self.display is None:
            return False

        return bool(
            self.display.pixel(x, y)
        )

    def line(self, x1, y1, x2, y2,
             thickness="1px",
             autoupdate=True, id=None):

        if self.display is None:
            return

        thickness = max(1, self._size(thickness))

        if not self._replaying:

            self._submit(
                id,
                "line",
                (x1, y1, x2, y2, thickness),
                autoupdate
            )

            return

        if thickness == 1:

            self.display.line(
                x1, y1, x2, y2, 1
            )

        else:

            dx = x2 - x1
            dy = y2 - y1

            length = max(abs(dx), abs(dy), 1)

            for i in range(length + 1):

                x = x1 + dx * i // length
                y = y1 + dy * i // length

                self.display.fill_rect(
                    x - thickness // 2,
                    y - thickness // 2,
                    thickness,
                    thickness,
                    1
                )

    def rect(self, x1, y1, x2, y2,
             solid=False,
             autoupdate=True, id=None):

        if self.display is None:
            return

        if not self._replaying:

            self._submit(
                id,
                "rect",
                (x1, y1, x2, y2, solid),
                autoupdate
            )

            return

        width = x2 - x1 + 1
        height = y2 - y1 + 1

        if solid:

            self.display.fill_rect(
                x1, y1, width, height, 1
            )

        else:

            self.display.rect(
                x1, y1, width, height, 1
            )

    def circle(self, x, y, radius,
               solid=False,
               autoupdate=True, id=None):

        if self.display is None:
            return

        radius = self._size(radius)

        if not self._replaying:

            self._submit(
                id,
                "circle",
                (x, y, radius, solid),
                autoupdate
            )

            return

        if solid:

            for dy in range(-radius, radius + 1):

                dx = int(
                    (radius * radius - dy * dy) ** 0.5
                )

                self.display.hline(
                    x - dx,
                    y + dy,
                    dx * 2 + 1,
                    1
                )

        else:

            px = radius
            py = 0
            error = 1 - radius

            while px >= py:

                points = (
                    (x + px, y + py),
                    (x + py, y + px),
                    (x - py, y + px),
                    (x - px, y + py),
                    (x - px, y - py),
                    (x - py, y - px),
                    (x + py, y - px),
                    (x + px, y - py)
                )

                for point in points:

                    self.display.pixel(
                        point[0],
                        point[1],
                        1
                    )

                py += 1

                if error < 0:

                    error += 2 * py + 1

                else:

                    px -= 1
                    error += 2 * (py - px) + 1

    def trg(self, x1, y1, x2, y2, x3, y3,
            solid=False,
            autoupdate=True, id=None):

        if self.display is None:
            return

        if not self._replaying:

            self._submit(
                id,
                "trg",
                (x1, y1, x2, y2, x3, y3, solid),
                autoupdate
            )

            return

        vertices = (
            (x1, y1),
            (x2, y2),
            (x3, y3)
        )

        if solid:

            self._fill_polygon(vertices)

        else:

            self.display.line(x1, y1, x2, y2, 1)
            self.display.line(x2, y2, x3, y3, 1)
            self.display.line(x3, y3, x1, y1, 1)

    def polygon(self, points, X, Y, Radius,
                solid=False,
                autoupdate=True, id=None):

        if self.display is None:
            return

        points = int(points)
        Radius = self._size(Radius)

        if points < 3 or Radius < 1:
            return

        if not self._replaying:

            self._submit(
                id,
                "polygon",
                (points, X, Y, Radius, solid),
                autoupdate
            )

            return

        vertices = []

        for i in range(points):

            angle = math.radians(
                -90 + (360 / points) * i
            )

            px = int(X + Radius * math.cos(angle))
            py = int(Y + Radius * math.sin(angle))

            vertices.append((px, py))

        self._custom_polygon_draw(vertices, solid)

    def _custom_polygon(self, vertices, solid=False,
                        autoupdate=False, id=None):

        if self.display is None:
            return

        if not self._replaying:

            self._submit(
                id,
                "_custom_polygon",
                (vertices, solid),
                autoupdate
            )

            return

        self._custom_polygon_draw(vertices, solid)

    def _custom_polygon_draw(self, vertices, solid=False):

        if solid:
            self._fill_polygon(vertices)

        for i in range(len(vertices)):

            x1, y1 = vertices[i]
            x2, y2 = vertices[(i + 1) % len(vertices)]

            self.display.line(
                x1, y1, x2, y2, 1
            )

    def _fill_polygon(self, vertices):

        min_y = min(p[1] for p in vertices)
        max_y = max(p[1] for p in vertices)

        for y in range(min_y, max_y + 1):

            intersections = []

            for i in range(len(vertices)):

                x1, y1 = vertices[i]
                x2, y2 = vertices[(i + 1) % len(vertices)]

                if y1 == y2:
                    continue

                if min(y1, y2) <= y < max(y1, y2):

                    x = x1 + (
                        (y - y1) * (x2 - x1) / (y2 - y1)
                    )

                    intersections.append(int(x))

            intersections.sort()

            for i in range(0, len(intersections) - 1, 2):

                left = intersections[i]
                right = intersections[i + 1]

                self.display.hline(
                    left, y, right - left + 1, 1
                )

    def rotate(self, object_id, amountofrotation,
               autoupdate=True, istime=False, time=0.01):

        if object_id is None:
            return

        found = any(
            obj[0] == object_id
            for obj in self.objects + self.pending
        )

        if not found:
            return

        direction = 1 if amountofrotation >= 0 else -1
        steps = int(abs(amountofrotation))
        remainder = abs(amountofrotation) - steps

        if istime:

            for _ in range(steps):

                self.rotations[object_id] = (
                    self.rotations.get(object_id, 0) + direction
                )

                if autoupdate:
                    self._render_and_send()

                _time.sleep(max(0, time))

            if remainder:

                self.rotations[object_id] = (
                    self.rotations.get(object_id, 0)
                    + direction * remainder
                )

                if autoupdate:
                    self._render_and_send()

        else:

            self.rotations[object_id] = (
                self.rotations.get(object_id, 0)
                + amountofrotation
            )

            if autoupdate:
                self._render_and_send()

    def move(self, object_id, distance, angle,
             autoupdate=True, istime=False, time=0.01):

        if object_id is None:
            return

        angle_rad = math.radians(angle)

        total_dx = int(round(distance * math.sin(angle_rad)))
        total_dy = int(round(-distance * math.cos(angle_rad)))

        def transform(obj, dx, dy):

            oid, method, args = obj

            if oid != object_id:
                return obj

            args = list(args)

            if method == "write":

                args[1] += dx
                args[2] += dy

            elif method == "pixel":

                args[0] += dx
                args[1] += dy

            elif method == "line":

                args[0] += dx
                args[1] += dy
                args[2] += dx
                args[3] += dy

            elif method == "rect":

                args[0] += dx
                args[1] += dy
                args[2] += dx
                args[3] += dy

            elif method == "circle":

                args[0] += dx
                args[1] += dy

            elif method == "trg":

                for i in range(0, 6, 2):
                    args[i] += dx
                    args[i + 1] += dy

            elif method == "polygon":

                args[1] += dx
                args[2] += dy

            elif method == "_custom_polygon":

                args[0] = [
                    (x + dx, y + dy)
                    for x, y in args[0]
                ]

            return (oid, method, tuple(args))

        def apply_move(dx, dy):

            self.objects = [
                transform(obj, dx, dy)
                for obj in self.objects
            ]

            self.pending = [
                transform(obj, dx, dy)
                for obj in self.pending
            ]

            if autoupdate:
                self._render_and_send()

        if not istime:

            apply_move(total_dx, total_dy)
            return

        steps = max(1, int(round(abs(distance))))

        previous_x = 0
        previous_y = 0

        for i in range(1, steps + 1):

            current_x = int(round(total_dx * i / steps))
            current_y = int(round(total_dy * i / steps))

            dx = current_x - previous_x
            dy = current_y - previous_y

            apply_move(dx, dy)

            previous_x = current_x
            previous_y = current_y

            _time.sleep(max(0, time))


_ssdp = SSDP()

init = _ssdp.init
write = _ssdp.write
update = _ssdp.update
clear = _ssdp.clear
delete = _ssdp.delete
hide = _ssdp.hide
show = _ssdp.show
on = _ssdp.on
off = _ssdp.off
pixel = _ssdp.pixel
get_pixel = _ssdp.get_pixel
line = _ssdp.line
rect = _ssdp.rect
circle = _ssdp.circle
trg = _ssdp.trg
polygon = _ssdp.polygon
rotate = _ssdp.rotate
move = _ssdp.move

