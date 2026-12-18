# SSD+

### SSD+ Driver and Graphics Engine

**A Lightweight Graphics Engine for SSD1306 OLED Displays**

SSD+ is a graphics library for MicroPython, designed primarily for Raspberry Pi Pico and SSD1306 OLED displays.

It provides a simple API for drawing shapes, displaying text, managing graphical objects, creating animations, and controlling display updates.

---

## Features

- Pixel drawing and pixel-state reading.
- Line drawing with adjustable thickness.
- Rectangle, circle, and triangle drawing.
- Regular polygon generation.
- Filled and outlined shapes.
- Horizontal and vertical text rendering.
- Object identification and management using IDs.
- Individual object deletion.
- Object visibility control.
- Automatic and manual display updates.
- Object movement using distance and direction.
- Timed movement animations.
- Object rotation with cumulative angles.
- Step-by-step timed rotation animations.
- OLED display power control.
- FrameBuffer-based graphics rendering.

---

## Requirements

- Raspberry Pi Pico or another MicroPython-compatible board.
- SSD1306 I2C OLED display.
- MicroPython firmware.
- `ssdp.py` library file.

Recommended display resolution: **128 × 64 pixels**.

---

## Installation

1. Download `ssdp.py` from this repository.
2. Connect your SSD1306 display to your microcontroller.
3. Copy `ssdp.py` to your device using Thonny or another MicroPython editor.
4. Import SSD+ into your program.

```python
import ssdp
```

---

## Hardware Connection

Default Raspberry Pi Pico I2C configuration:

| SSD1306 | Raspberry Pi Pico |
| ------- | ----------------- |
| VCC     | 3.3V              |
| GND     | GND               |
| SCL     | GP17              |
| SDA     | GP16              |

Default I2C address: `0x3C`

---

# Getting Started

Initialize the display:

```python
import ssdp

ssdp.init()
```

Draw some objects:

```python
ssdp.write("Hello SSD+!", 0, 0)
ssdp.rect(10, 15, 60, 50)
ssdp.circle(95, 32, 20)
ssdp.line(0, 63, 127, 0)
```

You can now use the SSD+ graphics engine.

---

# API Reference

## Parameter Conventions

Each function documents its parameters using the following conventions:

- **Required:** Must be provided.
- **Optional:** Can be omitted.
- **Default:** The value used when an optional parameter is omitted.
- `None`: No value is assigned by default.

Unless otherwise specified, drawing functions use `autoupdate=True`.

---

## 1. Display Initialization

### `init(scl=None, sda=None, address=0x3C, width=128, height=64, freq=400000)`

Initializes the OLED display, I2C connection, and graphics engine.

| Parameter | Type      | Requirement | Default  | Description      |
| --------- | --------- | ----------- | -------- | ---------------- |
| `scl`     | Pin / int | Optional    | GP17     | I2C clock pin    |
| `sda`     | Pin / int | Optional    | GP16     | I2C data pin     |
| `address` | int       | Optional    | `0x3C`   | OLED I2C address |
| `width`   | int       | Optional    | `128`    | Display width    |
| `height`  | int       | Optional    | `64`     | Display height   |
| `freq`    | int       | Optional    | `400000` | I2C frequency    |

**Example:**

```python
ssdp.init()
```

Custom configuration:

```python
ssdp.init(
    scl=17,
    sda=16,
    address=0x3C,
    width=128,
    height=64,
    freq=400000
)
```

All parameters are optional.

Returns the initialized SSDP instance.

---

## 2. Text Rendering

### `write(text, x, y, autoupdate=True, id=None, vertical=False)`

Displays text at the specified screen coordinates.

| Parameter    | Type      | Requirement | Default | Description                       |
| ------------ | --------- | ----------- | ------- | --------------------------------- |
| `text`       | str       | Required    | —       | Text to display                   |
| `x`          | int       | Required    | —       | Horizontal position               |
| `y`          | int       | Required    | —       | Vertical position                 |
| `autoupdate` | bool      | Optional    | `True`  | Automatically refresh the display |
| `id`         | str / any | Optional    | `None`  | Object identifier                 |
| `vertical`   | bool      | Optional    | `False` | Display text vertically           |

**Example:**

```python
ssdp.write("Hello World", 0, 0)
```

Vertical text:

```python
ssdp.write("SSD+", 20, 10, vertical=True)
```

Object identification:

```python
ssdp.write("STATUS: OK", 0, 50, id="status")
```

**Notes:**

- Uses the built-in MicroPython FrameBuffer font.
- Custom fonts and font-size selection are not supported.

---

## 3. Pixel Operations

### `pixel(x, y, state, autoupdate=True, id=None)`

Draws or clears an individual pixel.

| Parameter    | Type       | Requirement | Default | Description                       |
| ------------ | ---------- | ----------- | ------- | --------------------------------- |
| `x`          | int        | Required    | —       | Horizontal coordinate             |
| `y`          | int        | Required    | —       | Vertical coordinate               |
| `state`      | int / bool | Required    | —       | Pixel state                       |
| `autoupdate` | bool       | Optional    | `True`  | Automatically refresh the display |
| `id`         | str / any  | Optional    | `None`  | Object identifier                 |

Pixel states:

- `1`: ON
- `0`: OFF

**Example:**

```python
ssdp.pixel(20, 30, 1)
ssdp.pixel(21, 30, 0)
```

### `get_pixel(x, y)`

Returns the current state of a pixel.

| Parameter | Type | Requirement | Description           |
| --------- | ---- | ----------- | --------------------- |
| `x`       | int  | Required    | Horizontal coordinate |
| `y`       | int  | Required    | Vertical coordinate   |

**Example:**

```python
value = ssdp.get_pixel(20, 30)

print(value)
```

**Return value:**

- `True`: Pixel is ON.
- `False`: Pixel is OFF.

---

## 4. Line Drawing

### `line(x1, y1, x2, y2, thickness="1px", autoupdate=True, id=None)`

Draws a line between two coordinates.

| Parameter    | Type      | Requirement | Default | Description              |
| ------------ | --------- | ----------- | ------- | ------------------------ |
| `x1`         | int       | Required    | —       | Starting X coordinate    |
| `y1`         | int       | Required    | —       | Starting Y coordinate    |
| `x2`         | int       | Required    | —       | Ending X coordinate      |
| `y2`         | int       | Required    | —       | Ending Y coordinate      |
| `thickness`  | str       | Optional    | `"1px"` | Line thickness           |
| `autoupdate` | bool      | Optional    | `True`  | Automatic display update |
| `id`         | str / any | Optional    | `None`  | Object identifier        |

**Examples:**

```python
ssdp.line(0, 0, 127, 63)
```

Thicker line:

```python
ssdp.line(10, 20, 100, 20, thickness="3px")
```

With an ID:

```python
ssdp.line(0, 32, 127, 32, id="center_line")
```

---

## 5. Rectangle Drawing

### `rect(x1, y1, x2, y2, solid=False, autoupdate=True, id=None)`

Draws a rectangle using two opposite corners.

| Parameter    | Type      | Requirement | Default | Description              |
| ------------ | --------- | ----------- | ------- | ------------------------ |
| `x1`         | int       | Required    | —       | First corner X           |
| `y1`         | int       | Required    | —       | First corner Y           |
| `x2`         | int       | Required    | —       | Opposite corner X        |
| `y2`         | int       | Required    | —       | Opposite corner Y        |
| `solid`      | bool      | Optional    | `False` | Fill the rectangle       |
| `autoupdate` | bool      | Optional    | `True`  | Automatic display update |
| `id`         | str / any | Optional    | `None`  | Object identifier        |

**Outlined rectangle:**

```python
ssdp.rect(10, 10, 60, 50)
```

**Filled rectangle:**

```python
ssdp.rect(70, 10, 120, 50, solid=True)
```

**With an ID:**

```python
ssdp.rect(20, 20, 60, 40, id="box")
```

---

## 6. Circle Drawing

### `circle(x, y, radius, solid=False, autoupdate=True, id=None)`

Draws a circle using its center and radius.

| Parameter    | Type      | Requirement | Default | Description              |
| ------------ | --------- | ----------- | ------- | ------------------------ |
| `x`          | int       | Required    | —       | Center X coordinate      |
| `y`          | int       | Required    | —       | Center Y coordinate      |
| `radius`     | int       | Required    | —       | Circle radius            |
| `solid`      | bool      | Optional    | `False` | Fill the circle          |
| `autoupdate` | bool      | Optional    | `True`  | Automatic display update |
| `id`         | str / any | Optional    | `None`  | Object identifier        |

**Outlined circle:**

```python
ssdp.circle(64, 32, 20)
```

**Filled circle:**

```python
ssdp.circle(64, 32, 10, solid=True)
```

---

## 7. Triangle Drawing

### `trg(x1, y1, x2, y2, x3, y3, solid=False, autoupdate=True, id=None)`

Draws a triangle using three vertices.

| Parameter    | Type      | Requirement | Default | Description              |
| ------------ | --------- | ----------- | ------- | ------------------------ |
| `x1`         | int       | Required    | —       | First vertex X           |
| `y1`         | int       | Required    | —       | First vertex Y           |
| `x2`         | int       | Required    | —       | Second vertex X          |
| `y2`         | int       | Required    | —       | Second vertex Y          |
| `x3`         | int       | Required    | —       | Third vertex X           |
| `y3`         | int       | Required    | —       | Third vertex Y           |
| `solid`      | bool      | Optional    | `False` | Fill the triangle        |
| `autoupdate` | bool      | Optional    | `True`  | Automatic display update |
| `id`         | str / any | Optional    | `None`  | Object identifier        |

**Outlined triangle:**

```python
ssdp.trg(10, 55, 64, 5, 118, 55)
```

**Filled triangle:**

```python
ssdp.trg(10, 55, 64, 5, 118, 55, solid=True)
```

---

## 8. Regular Polygon Drawing

### `polygon(points, X, Y, Radius, solid=False, autoupdate=True, id=None)`

Creates a regular polygon around a specified center.

| Parameter    | Type      | Requirement | Default | Description                      |
| ------------ | --------- | ----------- | ------- | -------------------------------- |
| `points`     | int       | Required    | —       | Number of vertices               |
| `X`          | int       | Required    | —       | Center X coordinate              |
| `Y`          | int       | Required    | —       | Center Y coordinate              |
| `Radius`     | int       | Required    | —       | Distance from center to a vertex |
| `solid`      | bool      | Optional    | `False` | Fill the polygon                 |
| `autoupdate` | bool      | Optional    | `True`  | Automatic display update         |
| `id`         | str / any | Optional    | `None`  | Object identifier                |

At least three vertices are required.

**Pentagon:**

```python
ssdp.polygon(5, 64, 32, 25)
```

**Filled hexagon:**

```python
ssdp.polygon(6, 64, 32, 25, solid=True)
```

**Octagon:**

```python
ssdp.polygon(8, 64, 32, 20)
```

---

## 9. Object Management

SSD+ allows graphical objects to be identified using IDs.

IDs make it possible to move, rotate, hide, show, or delete objects after drawing them.

**Example:**

```python
ssdp.rect(10, 10, 50, 50, id="box")
ssdp.circle(80, 30, 15, id="ball")
```

### `delete(object_id, autoupdate=True)`

Deletes objects associated with a specified ID.

| Parameter    | Type      | Requirement | Default | Description      |
| ------------ | --------- | ----------- | ------- | ---------------- |
| `object_id`  | str / any | Required    | —       | ID of the object |
| `autoupdate` | bool      | Optional    | `True`  | Refresh display  |

**Example:**

```python
ssdp.delete("box")
```

Delete without immediately refreshing:

```python
ssdp.delete("ball", autoupdate=False)
```

If multiple objects share the same ID, all matching objects are deleted.

### `hide(object_id, autoupdate=True)`

Hides an object from the display without deleting it.

The object remains stored in the graphics engine and can be displayed again using `show()`.

| Parameter    | Type      | Requirement | Default | Description      |
| ------------ | --------- | ----------- | ------- | ---------------- |
| `object_id`  | str / any | Required    | —       | ID of the object |
| `autoupdate` | bool      | Optional    | `True`  | Refresh display  |

**Example:**

```python
ssdp.rect(10, 10, 50, 50, id="box")

ssdp.hide("box")
```

Hide without immediately refreshing:

```python
ssdp.hide("box", autoupdate=False)
```

### `show(object_id, autoupdate=True)`

Makes a previously hidden object visible again.

The object is restored using its stored graphical data.

| Parameter    | Type      | Requirement | Default | Description      |
| ------------ | --------- | ----------- | ------- | ---------------- |
| `object_id`  | str / any | Required    | —       | ID of the object |
| `autoupdate` | bool      | Optional    | `True`  | Refresh display  |

**Example:**

```python
ssdp.show("box")
```

Show without immediately refreshing:

```python
ssdp.show("box", autoupdate=False)
```

### Hide and Show Example

```python
import ssdp
import time

ssdp.init()

ssdp.rect(20, 15, 100, 50, id="box")
ssdp.write("SSD+", 40, 28, id="text")

time.sleep(2)

ssdp.hide("box")
ssdp.hide("text")

time.sleep(2)

ssdp.show("box")
ssdp.show("text")
```

**Notes:**

- `hide()` does not delete the object.
- `show()` makes a hidden object visible again.
- Both functions require an object ID.
- Multiple objects sharing the same ID are managed together.
- Objects must be registered in the graphics engine before they can be hidden or shown.

### `clear()`

Removes all registered and pending objects and clears the display.

No parameters.

**Example:**

```python
ssdp.clear()
```

---

## 10. Display Updates

SSD+ supports automatic and manual display updates.

### `autoupdate`

Drawing and object-management functions use this optional parameter.

| Value   | Behavior                                    |
| ------- | ------------------------------------------- |
| `True`  | Immediately refreshes the display           |
| `False` | Defers the display refresh until `update()` |

**Example:**

```python
ssdp.rect(10, 10, 50, 50, autoupdate=False)
ssdp.circle(80, 30, 15, autoupdate=False)

ssdp.update()
```

### `update()`

Commits pending drawing operations and refreshes the OLED display.

No parameters.

**Example:**

```python
ssdp.update()
```

This is useful for drawing multiple objects before refreshing the display.

---

## 11. Object Rotation

### `rotate(object_id, amountofrotation, autoupdate=True, istime=False, time=0.01)`

Rotates a supported graphical object around its center.

| Parameter          | Type        | Requirement | Default | Description                             |
| ------------------ | ----------- | ----------- | ------- | --------------------------------------- |
| `object_id`        | str / any   | Required    | —       | ID of the object                        |
| `amountofrotation` | int / float | Required    | —       | Rotation angle in degrees               |
| `autoupdate`       | bool        | Optional    | `True`  | Automatically refresh the display       |
| `istime`           | bool        | Optional    | `False` | Enable timed rotation                   |
| `time`             | float       | Optional    | `0.01`  | Delay between rotation steps in seconds |

**Immediate rotation:**

```python
ssdp.rect(40, 20, 80, 40, id="box")

ssdp.rotate("box", 45)
```

**Timed rotation:**

```python
ssdp.rotate(
    "box",
    45,
    istime=True,
    time=0.01
)
```

With `istime=True`, the object rotates one degree at a time, with a delay between steps.

Negative angles rotate in the opposite direction.

Rotation is cumulative: each call adds its angle to the object's current rotation.

**Supported object types:**

- Rectangles
- Triangles
- Regular polygons
- Custom polygons

---

## 12. Object Movement

### `move(object_id, distance, angle, autoupdate=True, istime=False, time=0.01)`

Moves an object by a specified distance and direction.

| Parameter    | Type        | Requirement | Default | Description                             |
| ------------ | ----------- | ----------- | ------- | --------------------------------------- |
| `object_id`  | str / any   | Required    | —       | ID of the object                        |
| `distance`   | int / float | Required    | —       | Movement distance in pixels             |
| `angle`      | int / float | Required    | —       | Movement direction in degrees           |
| `autoupdate` | bool        | Optional    | `True`  | Automatically refresh the display       |
| `istime`     | bool        | Optional    | `False` | Enable timed movement                   |
| `time`       | float       | Optional    | `0.01`  | Delay between movement steps in seconds |

### Direction Angles

| Angle  | Direction |
| ------ | --------- |
| `0°`   | Up        |
| `90°`  | Right     |
| `180°` | Down      |
| `270°` | Left      |

**Example:**

```python
ssdp.rect(40, 20, 60, 40, id="box")

ssdp.move("box", 10, 90)
```

Moves the rectangle 10 pixels to the right.

### Timed Movement

Set `istime=True` to move the object gradually.

```python
ssdp.move(
    "box",
    20,
    90,
    istime=True,
    time=0.01
)
```

The `time` parameter controls the delay between movement steps.

**Supported object types:**

- Text
- Pixels
- Lines
- Rectangles
- Circles
- Triangles
- Polygons

---

## 13. Display Power Control

### `off()`

Turns off the OLED display.

No parameters.

**Example:**

```python
ssdp.off()
```

### `on()`

Turns the OLED display back on and refreshes it.

No parameters.

**Example:**

```python
ssdp.on()
```

---

# Animation Examples

SSD+ can create animations using its movement and rotation functions or ordinary Python loops.

## 1. Moving Circle

```python
import time
import ssdp

ssdp.init()

ssdp.circle(10, 32, 7, solid=True, id="ball")

while True:
    ssdp.move("ball", 2, 90)
    time.sleep(0.03)
```

## 2. Timed Movement

```python
import ssdp

ssdp.init()

ssdp.rect(10, 20, 30, 40, solid=True, id="box")

ssdp.move(
    "box",
    40,
    90,
    istime=True,
    time=0.02
)
```

## 3. Rotating Polygon

```python
import time
import ssdp

ssdp.init()

ssdp.polygon(5, 64, 32, 22, id="shape")

while True:
    ssdp.rotate("shape", 5)
    time.sleep(0.04)
```

## 4. Timed Rotation

```python
import ssdp

ssdp.init()

ssdp.rect(40, 20, 80, 40, id="box")

ssdp.rotate(
    "box",
    90,
    istime=True,
    time=0.01
)
```

## 5. Multiple Objects in One Update

```python
import ssdp

ssdp.init()

ssdp.rect(5, 5, 122, 58, autoupdate=False)
ssdp.circle(64, 32, 15, autoupdate=False)
ssdp.line(5, 32, 122, 32, autoupdate=False)

ssdp.update()
```

## 6. Hide and Show Animation

```python
import time
import ssdp

ssdp.init()

ssdp.circle(64, 32, 15, solid=True, id="ball")

while True:
    ssdp.hide("ball")
    time.sleep(1)

    ssdp.show("ball")
    time.sleep(1)
```

---

# Important Notes

- SSD+ uses a monochrome FrameBuffer.
- The default display resolution is 128×64 pixels.
- The origin `(0, 0)` is located at the top-left corner.
- Text rendering uses the built-in FrameBuffer font.
- Custom fonts and font-size selection are not supported.
- Object IDs should be unique when objects need independent management.
- Multiple objects can share an ID and will be managed together.
- `clear()` removes all registered and pending objects.
- `hide()` makes an object invisible without deleting it.
- `show()` makes a previously hidden object visible again.
- Objects must be registered before they can be hidden or shown.
- Operations with `autoupdate=False` defer the display refresh until `update()` is called.
- Rotation is supported for rectangles, triangles, regular polygons, and custom polygons.
- Movement supports text, pixels, lines, rectangles, circles, triangles, and polygons.
- Timed animations use delays between individual movement or rotation steps.
