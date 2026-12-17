# SSD+ Driver and Graphics Engine
import machine
import framebuf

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

    def init(self, scl=None, sda=None, id=0x3C, width=128, height=64, freq=400000):
        self.scl = scl if scl is not None else machine.Pin(17)
        self.sda = sda if sda is not None else machine.Pin(16)
        self.address = id
        self.width = width
        self.height = height
        self.freq = freq

        self.i2c = machine.I2C(
            self.bus_id,
            scl=self.scl,
            sda=self.sda,
            freq=self.freq
        )

        self.buffer = bytearray(self.width * self.height // 8)
        self.display = framebuf.FrameBuffer(
            self.buffer,
            self.width,
            self.height,
            framebuf.MONO_VLSB
        )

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
        self.i2c.writeto(self.address, bytes([0x00, command]))

    def _data(self, data):
        for i in range(0, len(data), 16):
            self.i2c.writeto(self.address, b'\x40' + data[i:i + 16])

    def update(self):
        if self.display is None:
            return

        self._command(0x21)
        self._command(0)
        self._command(self.width - 1)
        self._command(0x22)
        self._command(0)
        self._command((self.height // 8) - 1)
        self._data(self.buffer)

    def clear(self):
        if self.display is None:
            return

        self.display.fill(0)
        self.update()

    def off(self):
        self._command(0xAE)

    def on(self):
        self._command(0xAF)
        self.update()

    def _size(self, value):
        if isinstance(value, str):
            return int(value.replace("px", "").strip())
        return int(value)

    
    def write(self, text, x, y, autoupdate=True):
        if self.display is None:
            return

        self.display.text(str(text), x, y, 1)

        if autoupdate:
            self.update()


    def pixel(self, x, y, state, autoupdate=True):
        self.display.pixel(x, y, 1 if state else 0)

        if autoupdate:
            self.update()

    def get_pixel(self, x, y):
        return bool(self.display.pixel(x, y))

    def line(self, x1, y1, x2, y2, thickness="1px", autoupdate=True):
        thickness = max(1, self._size(thickness))

        if thickness == 1:
            self.display.line(x1, y1, x2, y2, 1)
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

        if autoupdate:
            self.update()

    def rect(self, x1, y1, x2, y2, solid=False, autoupdate=True):
        width = x2 - x1 + 1
        height = y2 - y1 + 1

        if solid:
            self.display.fill_rect(x1, y1, width, height, 1)
        else:
            self.display.rect(x1, y1, width, height, 1)

        if autoupdate:
            self.update()

    def circle(self, x, y, radius, solid=False, autoupdate=True):
        radius = self._size(radius)

        if solid:
            for dy in range(-radius, radius + 1):
                dx = int((radius * radius - dy * dy) ** 0.5)
                self.display.hline(x - dx, y + dy, dx * 2 + 1, 1)
        else:
            px = radius
            py = 0
            error = 1 - radius

            while px >= py:
                points = (
                    (x + px, y + py), (x + py, y + px),
                    (x - py, y + px), (x - px, y + py),
                    (x - px, y - py), (x - py, y - px),
                    (x + py, y - px), (x + px, y - py)
                )

                for point in points:
                    self.display.pixel(point[0], point[1], 1)

                py += 1

                if error < 0:
                    error += 2 * py + 1
                else:
                    px -= 1
                    error += 2 * (py - px) + 1

        if autoupdate:
            self.update()

    def trg(self, x1, y1, x2, y2, x3, y3, solid=False, autoupdate=True):
        if solid:
            min_y = min(y1, y2, y3)
            max_y = max(y1, y2, y3)

            for y in range(min_y, max_y + 1):
                intersections = []

                edges = (
                    (x1, y1, x2, y2),
                    (x2, y2, x3, y3),
                    (x3, y3, x1, y1)
                )

                for ax, ay, bx, by in edges:
                    if ay == by:
                        continue

                    if min(ay, by) <= y < max(ay, by):
                        x = ax + (y - ay) * (bx - ax) / (by - ay)
                        intersections.append(int(x))

                if len(intersections) >= 2:
                    left = min(intersections)
                    right = max(intersections)
                    self.display.hline(left, y, right - left + 1, 1)
        else:
            self.display.line(x1, y1, x2, y2, 1)
            self.display.line(x2, y2, x3, y3, 1)
            self.display.line(x3, y3, x1, y1, 1)

        if autoupdate:
            self.update()


_ssdp = SSDP()

init = _ssdp.init
write = _ssdp.write
update = _ssdp.update
clear = _ssdp.clear
on = _ssdp.on
off = _ssdp.off
pixel = _ssdp.pixel
get_pixel = _ssdp.get_pixel
line = _ssdp.line
rect = _ssdp.rect
circle = _ssdp.circle
trg = _ssdp.trg
