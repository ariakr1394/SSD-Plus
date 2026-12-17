# SSD+

### SSD+ Driver and Graphics Engine

A lightweight graphics engine for SSD1306 OLED displays, designed for Raspberry Pi Pico and MicroPython.

SSD+ makes it easy to draw shapes, display text, manage graphical objects, and create animations on a monochrome OLED display.

---

## Features

- Draw pixels and read their states.
- Draw lines with adjustable thickness.
- Draw rectangles, circles, and triangles.
- Create regular polygons with a customizable number of vertices.
- Draw filled and outlined shapes.
- Display text.
- Manage graphical objects using IDs.
- Delete individual objects.
- Update the display manually.
- Rotate graphical objects.
- Create animations using simple Python loops.
- Control the OLED display (ON/OFF).

## Requirements

- Raspberry Pi Pico or another MicroPython-compatible board.
- SSD1306 OLED display (128×64 recommended).
- MicroPython firmware.
- SSD+ library file (`ssdp.py`).

## Installation

1. Download `ssdp.py`.
2. Connect your SSD1306 display to your Raspberry Pi Pico.
3. Copy `ssdp.py` to the Pico using Thonny or another MicroPython editor.
4. Import the library in your program.

## Hardware Connection

| SSD1306 | Raspberry Pi Pico |
| ------- | ----------------- |
| VCC     | 3.3V              |
| GND     | GND               |
| SCL     | GP17              |
| SDA     | GP16              |

Default I2C address: `0x3C`

---

## Getting Started

Import SSD+ and initialize the display:

```python
import ssdp

ssdp.init(scl=17, sda=16)
```

You can now start drawing!

```python
ssdp.write("Hello SSD+!", 0, 0)
ssdp.rect(10, 15, 60, 50)
ssdp.circle(95, 32, 20)
```

---

# API Reference

## 1. Initialization

### `init(scl=None, sda=None, id=0x3C, width=128, height=64, freq=400000)`

Initializes the OLED display and graphics engine.

| Parameter | Description        |
| --------- | ------------------ |
| `scl`     | I2C SCL pin        |
| `sda`     | I2C SDA pin        |
| `id`      | I2C device address |
| `width`   | Display width      |
| `height`  | Display height     |
| `freq`    | I2C frequency      |

Example:

```python
ssdp.init(
    scl=17,
    sda=16,
    id=0x3C,
    width=128,
    height=64,
    freq=400000
)
```

Returns the initialized SSDP instance.

## 2. Text

### `write(text, x, y, autoupdate=True, id=None)`

Displays text at the specified coordinates.

| Parameter    | Description                      |
| ------------ | -------------------------------- |
| `text`       | Text to display                  |
| `x`          | Horizontal position              |
| `y`          | Vertical position                |
| `autoupdate` | Automatically update the display |
| `id`         | Optional object identifier       |

Example:

```python
ssdp.write("Hello World", 0, 0)
ssdp.write("SSD+", 20, 25, id="logo")
```

**Note:** Text uses the built-in MicroPython FrameBuffer font. Custom fonts and font-size selection are not supported.

## 3. Pixels

### `pixel(x, y, state, autoupdate=True, id=None)`

Draws or clears an individual pixel.

- `state=1`: Pixel ON
- `state=0`: Pixel OFF

Example:

```python
ssdp.pixel(20, 30, 1)
ssdp.pixel(21, 30, 0)
```

### `get_pixel(x, y)`

Returns the state of a pixel.

Example:

```python
value = ssdp.get_pixel(20, 30)
print(value)
```

Returns `True` if the pixel is ON, otherwise `False`.

## 4. Lines

### `line(x1, y1, x2, y2, thickness="1px", autoupdate=True, id=None)`

Draws a line between two points.

| Parameter    | Description              |
| ------------ | ------------------------ |
| `x1`, `y1`   | Starting point           |
| `x2`, `y2`   | Ending point             |
| `thickness`  | Line thickness           |
| `autoupdate` | Automatic display update |
| `id`         | Optional object ID       |

Example:

```python
ssdp.line(0, 0, 127, 63)
ssdp.line(10, 20, 100, 20, "3px")
```

## 5. Rectangles

### `rect(x1, y1, x2, y2, solid=False, autoupdate=True, id=None)`

Draws a rectangle.

- `solid=False`: Outline rectangle.
- `solid=True`: Filled rectangle.

Example:

```python
ssdp.rect(10, 10, 60, 50)
ssdp.rect(70, 10, 120, 50, solid=True)
```

## 6. Circles

### `circle(x, y, radius, solid=False, autoupdate=True, id=None)`

Draws a circle using its center and radius.

| Parameter    | Description               |
| ------------ | ------------------------- |
| `x`, `y`     | Circle center             |
| `radius`     | Circle radius             |
| `solid`      | Filled or outlined circle |
| `autoupdate` | Automatic display update  |
| `id`         | Optional object ID        |

Example:

```python
ssdp.circle(64, 32, 20)
ssdp.circle(64, 32, 10, solid=True)
```

## 7. Triangles

### `trg(x1, y1, x2, y2, x3, y3, solid=False, autoupdate=True, id=None)`

Draws a triangle using three vertices.

Example:

```python
ssdp.trg(10, 55, 64, 5, 118, 55)
ssdp.trg(10, 55, 64, 5, 118, 55, solid=True)
```

## 8. Regular Polygons

### `polygon(points, X, Y, Radius, solid=False, autoupdate=True, id=None)`

Creates a regular polygon.

| Parameter    | Description                      |
| ------------ | -------------------------------- |
| `points`     | Number of vertices               |
| `X`, `Y`     | Center coordinates               |
| `Radius`     | Distance from center to a vertex |
| `solid`      | Filled or outlined polygon       |
| `autoupdate` | Automatic display update         |
| `id`         | Optional object ID               |

At least 3 vertices are required.

Examples:

```python
# Pentagon
ssdp.polygon(5, 64, 32, 25)

# Filled hexagon
ssdp.polygon(6, 64, 32, 25, solid=True)

# Octagon
ssdp.polygon(8, 64, 32, 20)
```

## 9. Object Management

SSD+ supports graphical objects with identifiers.

An ID allows you to manage a drawn object after creating it.

Example:

```python
ssdp.rect(10, 10, 50, 50, id="box")
ssdp.circle(80, 30, 15, id="ball")
```

### `delete(object_id, autoupdate=True)`

Deletes objects associated with the specified ID.

```python
ssdp.delete("box")
```

If multiple objects share the same ID, all of them are deleted.

### `clear()`

Removes all registered and pending objects and clears the display.

```python
ssdp.clear()
```

## 10. Display Updates

SSD+ supports automatic and manual updates.

### `autoupdate=True`

The default behavior. The display is updated immediately after drawing.

```python
ssdp.rect(10, 10, 50, 50)
```

### `autoupdate=False`

Stores the drawing operation in the pending queue without immediately displaying it.

```python
ssdp.rect(10, 10, 50, 50, autoupdate=False)
ssdp.circle(80, 30, 15, autoupdate=False)
```

### `update()`

Commits pending drawing operations and updates the display.

```python
ssdp.update()
```

This is useful when you want to draw multiple objects and display them together.

## 11. Object Rotation

### `rotate(object_id, amountofrotation, autoupdate=True)`

Rotates a supported graphical object around its center.

| Parameter          | Description                    |
| ------------------ | ------------------------------ |
| `object_id`        | ID of the object               |
| `amountofrotation` | Rotation angle in degrees      |
| `autoupdate`       | Whether to refresh the display |

Example:

```python
ssdp.rect(40, 20, 80, 40, id="box")

ssdp.rotate("box", 45)
```

Rotation is cumulative. Calling `rotate()` repeatedly adds the specified angle to the object's current orientation.

**Supported object types:** Rectangles, lines, triangles, and polygons.

## 12. Display Power

### `off()`

Turns off the OLED panel.

```python
ssdp.off()
```

### `on()`

Turns the OLED panel back on and updates the display.

```python
ssdp.on()
```

---

# Creating Animations

SSD+ can be used with regular Python loops to create animations.

## Example 1: Moving Circle

```python
import time
import ssdp

ssdp.init()

for x in range(10, 119, 2):
    ssdp.clear()
    ssdp.circle(x, 32, 7, solid=True)
    time.sleep(0.03)
```

## Example 2: Rotating Polygon

```python
import time
import ssdp

ssdp.init()

ssdp.polygon(5, 64, 32, 22, id="shape")

while True:
    ssdp.rotate("shape", 5)
    time.sleep(0.04)
```

## Example 3: Drawing Multiple Objects Together

```python
import ssdp

ssdp.init()

ssdp.rect(5, 5, 122, 58, autoupdate=False)
ssdp.circle(64, 32, 15, autoupdate=False)
ssdp.line(5, 32, 122, 32, autoupdate=False)

ssdp.update()
```

---

# Important Notes

- The display uses a monochrome framebuffer.
- The default display configuration is 128×64 pixels.
- Coordinates start at `(0, 0)` in the top-left corner.
- The display uses the built-in FrameBuffer text rendering.
- Object IDs should be unique when you want to manage objects independently.
- `clear()` removes all objects, including pending operations.
- Drawing operations with `autoupdate=False` are not displayed until `update()` is called.
- Rotating an object changes its stored geometry.
- Rotation is currently supported for rectangles, lines, triangles, and polygons.
