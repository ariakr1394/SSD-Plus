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
- Display horizontal and vertical text.
- Manage graphical objects using IDs.
- Delete individual objects.
- Update the display manually.
- Rotate supported graphical objects.
- Create timed rotation animations.
- Create animations using simple Python loops.
- Control the OLED display (ON/OFF).
- Move graphical objects in a specified direction and distance, with optional timed animation.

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

### Parameter Guide

Each function has required and optional parameters.

- **Required:** Must be provided when calling the function.
- **Optional:** Can be omitted. If omitted, the default value is used.
- Parameters without a default value are required.

## 1. Initialization

### `init(scl=None, sda=None, address=0x3C, width=128, height=64, freq=400000)`

Initializes the OLED display and graphics engine.

| Parameter | Requirement | Default | Description |
| --------- | ----------- | ------- | ----------- |
| `scl` | Optional | GP17 | I2C SCL pin |
| `sda` | Optional | GP16 | I2C SDA pin |
| `address` | Optional | `0x3C` | I2C device address |
| `width` | Optional | `128` | Display width |
| `height` | Optional | `64` | Display height |
| `freq` | Optional | `400000` | I2C frequency |

Example:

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

All initialization parameters are optional.

Returns the initialized SSDP instance.

## 2. Text

### `write(text, x, y, autoupdate=True, id=None, vertical=False)`

Displays text at the specified coordinates.

| Parameter | Requirement | Default | Description |
| ---------- | ----------- | ------- | ----------- |
| `text` | Required | — | Text to display |
| `x` | Required | — | Horizontal position |
| `y` | Required | — | Vertical position |
| `autoupdate` | Optional | `True` | Automatically update the display |
| `id` | Optional | `None` | Object identifier |
| `vertical` | Optional | `False` | Display text vertically |

Example:

```python
ssdp.write("Hello World", 0, 0)
ssdp.write("SSD+", 20, 25, id="logo", vertical=True)
```

**Note:** Text uses the built-in MicroPython FrameBuffer font. Custom fonts and font-size selection are not supported.

## 3. Pixels

### `pixel(x, y, state, autoupdate=True, id=None)`

Draws or clears an individual pixel.

| Parameter | Requirement | Default | Description |
| ---------- | ----------- | ------- | ----------- |
| `x` | Required | — | Horizontal position |
| `y` | Required | — | Vertical position |
| `state` | Required | — | Pixel state (`1` or `0`) |
| `autoupdate` | Optional | `True` | Automatically update the display |
| `id` | Optional | `None` | Object identifier |

- `state=1`: Pixel ON
- `state=0`: Pixel OFF

Example:

```python
ssdp.pixel(20, 30, 1)
ssdp.pixel(21, 30, 0)
```

### `get_pixel(x, y)`

Returns the state of a pixel.

| Parameter | Requirement | Description |
| ---------- | ----------- | ----------- |
| `x` | Required | Horizontal position |
| `y` | Required | Vertical position |

Example:

```python
value = ssdp.get_pixel(20, 30)
print(value)
```

Returns `True` if the pixel is ON, otherwise `False`.

## 4. Lines

### `line(x1, y1, x2, y2, thickness="1px", autoupdate=True, id=None)`

Draws a line between two points.

| Parameter | Requirement | Default | Description |
| ---------- | ----------- | ------- | ----------- |
| `x1` | Required | — | Starting X coordinate |
| `y1` | Required | — | Starting Y coordinate |
| `x2` | Required | — | Ending X coordinate |
| `y2` | Required | — | Ending Y coordinate |
| `thickness` | Optional | `"1px"` | Line thickness |
| `autoupdate` | Optional | `True` | Automatic display update |
| `id` | Optional | `None` | Object identifier |

Example:

```python
ssdp.line(0, 0, 127, 63)
ssdp.line(10, 20, 100, 20, "3px")
```

## 5. Rectangles

### `rect(x1, y1, x2, y2, solid=False, autoupdate=True, id=None)`

Draws a rectangle.

| Parameter | Requirement | Default | Description |
| ---------- | ----------- | ------- | ----------- |
| `x1` | Required | — | First corner X |
| `y1` | Required | — | First corner Y |
| `x2` | Required | — | Opposite corner X |
| `y2` | Required | — | Opposite corner Y |
| `solid` | Optional | `False` | Filled or outlined rectangle |
| `autoupdate` | Optional | `True` | Automatic display update |
| `id` | Optional | `None` | Object identifier |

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

| Parameter | Requirement | Default | Description |
| ---------- | ----------- | ------- | ----------- |
| `x` | Required | — | Center X coordinate |
| `y` | Required | — | Center Y coordinate |
| `radius` | Required | — | Circle radius |
| `solid` | Optional | `False` | Filled or outlined circle |
| `autoupdate` | Optional | `True` | Automatic display update |
| `id` | Optional | `None` | Object identifier |

Example:

```python
ssdp.circle(64, 32, 20)
ssdp.circle(64, 32, 10, solid=True)
```

## 7. Triangles

### `trg(x1, y1, x2, y2, x3, y3, solid=False, autoupdate=True, id=None)`

Draws a triangle using three vertices.

| Parameter | Requirement | Default | Description |
| ---------- | ----------- | ------- | ----------- |
| `x1` | Required | — | First vertex X |
| `y1` | Required | — | First vertex Y |
| `x2` | Required | — | Second vertex X |
| `y2` | Required | — | Second vertex Y |
| `x3` | Required | — | Third vertex X |
| `y3` | Required | — | Third vertex Y |
| `solid` | Optional | `False` | Filled or outlined triangle |
| `autoupdate` | Optional | `True` | Automatic display update |
| `id` | Optional | `None` | Object identifier |

Example:

```python
ssdp.trg(10, 55, 64, 5, 118, 55)
ssdp.trg(10, 55, 64, 5, 118, 55, solid=True)
```

## 8. Regular Polygons

### `polygon(points, X, Y, Radius, solid=False, autoupdate=True, id=None)`

Creates a regular polygon.

| Parameter | Requirement | Default | Description |
| ---------- | ----------- | ------- | ----------- |
| `points` | Required | — | Number of vertices |
| `X` | Required | — | Center X coordinate |
| `Y` | Required | — | Center Y coordinate |
| `Radius` | Required | — | Distance from center to a vertex |
| `solid` | Optional | `False` | Filled or outlined polygon |
| `autoupdate` | Optional | `True` | Automatic display update |
| `id` | Optional | `None` | Object identifier |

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

| Parameter | Requirement | Default | Description |
| ---------- | ----------- | ------- | ----------- |
| `object_id` | Required | — | ID of the object to delete |
| `autoupdate` | Optional | `True` | Whether to refresh the display |

```python
ssdp.delete("box")
ssdp.delete("ball", autoupdate=False)
```

If multiple objects share the same ID, all of them are deleted.

### `clear()`

Removes all registered and pending objects and clears the display.

This function has no parameters.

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

This function has no parameters.

```python
ssdp.update()
```

This is useful when you want to draw multiple objects and display them together.

## 11. Object Rotation

### `rotate(object_id, amountofrotation, autoupdate=True, istime=False, time=0.01)`

Rotates a supported graphical object around its center.

| Parameter | Requirement | Default | Description |
| ---------- | ----------- | ------- | ----------- |
| `object_id` | Required | — | ID of the object |
| `amountofrotation` | Required | — | Rotation angle in degrees |
| `autoupdate` | Optional | `True` | Whether to refresh the display |
| `istime` | Optional | `False` | Enables step-by-step animated rotation |
| `time` | Optional | `0.01` | Delay between rotation steps in seconds |

Example:

```python
ssdp.rect(40, 20, 80, 40, id="box")

ssdp.rotate("box", 45)
```

Rotation is cumulative. Calling `rotate()` repeatedly adds the specified angle to the object's current orientation.

### Timed Rotation

Set `istime=True` to rotate the object one degree at a time.

```python
ssdp.rotate(
    "box",
    45,
    istime=True,
    time=0.01
)
```

This performs 45 one-degree rotation steps, with a delay between steps.

Negative angles rotate in the opposite direction.

**Supported object types:** Rectangles, triangles, regular polygons, and custom polygons.

## 12. Object Movement

### `move(object_id, distance, angle, autoupdate=True, istime=False, time=0.01)`

Moves a graphical object in a specified direction and distance.

| Parameter | Requirement | Default | Description |
| ---------- | ----------- | ------- | ----------- |
| `object_id` | Required | — | ID of the object to move |
| `distance` | Required | — | Movement distance in pixels |
| `angle` | Required | — | Movement direction in degrees |
| `autoupdate` | Optional | `True` | Whether to refresh the display |
| `istime` | Optional | `False` | Enables step-by-step animated movement |
| `time` | Optional | `0.01` | Delay between movement steps in seconds |

**Direction angles:**

- `0°`: Up
- `90°`: Right
- `180°`: Down
- `270°`: Left

Example:

```python
ssdp.rect(40, 20, 60, 40, id="box")

ssdp.move("box", 10, 90)
```

### Timed Movement

Set `istime=True` to move the object gradually instead of instantly.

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

**Note:** Movement is supported for text, pixels, lines, rectangles, circles, triangles, and polygons.

## 13. Display Power

### `off()`

Turns off the OLED panel.

This function has no parameters.

```python
ssdp.off()
```

### `on()`

Turns the OLED panel back on and updates the display.

This function has no parameters.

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

ssdp.circle(10, 32, 7, solid=True, id="ball")

while True:
    ssdp.move("ball", 2, 90)
    time.sleep(0.03)
```

## Example 2: Smooth Object Movement

You can use `istime=True` to animate an object's movement automatically.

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

## Example 3: Moving and Recreating Objects

Use `delete()` to remove an object and create a new one during an animation.

```python
import time
import ssdp

ssdp.init()

for x in range(10, 110, 10):
    ssdp.rect(x, 20, x + 10, 40, solid=True, id="box")
    time.sleep(0.1)
    ssdp.delete("box")
```

## Example 4: Rotating Polygon

```python
import time
import ssdp

ssdp.init()

ssdp.polygon(5, 64, 32, 22, id="shape")

while True:
    ssdp.rotate("shape", 5)
    time.sleep(0.04)
```

## Example 5: Timed Rotation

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

## Example 6: Drawing Multiple Objects Together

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
- Rotation is supported for rectangles, triangles, regular polygons, and custom polygons.
- Movement supports text, pixels, lines, rectangles, circles, triangles, and polygons.

# License

Add your chosen open-source license here.

---

**SSD+ — Simple graphics. Creative possibilities.**
