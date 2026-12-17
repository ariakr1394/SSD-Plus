# SSD+

**A simple MicroPython library for SSD1306 OLED displays.**

SSD+ is a lightweight MicroPython library designed to make working with SSD1306 OLED displays easier. It provides simple functions for displaying text, drawing shapes, controlling pixels, and managing the display.

## ✨ Features

- Initialize SSD1306 OLED displays.
- Display text with a simple function.
- Draw lines with adjustable thickness.
- Draw rectangles (outlined and filled).
- Draw circles (outlined and filled).
- Draw triangles (outlined and filled).
- Turn individual pixels ON or OFF.
- Read pixel states.
- Control display updates manually or automatically.
- Turn the display ON and OFF.

## 🔌 Hardware & Wiring

SSD+ is designed for MicroPython and Raspberry Pi Pico with an SSD1306 I2C OLED display.

| OLED | Raspberry Pi Pico |
|---|---|
| VCC | 3V3(OUT) |
| GND | GND |
| SCL | GP17 |
| SDA | GP16 |

Default display configuration: **128×64 pixels**, I2C address `0x3C`.

## 📦 Installation

1. Download `ssdp.py` from this repository.
2. Copy it to your Raspberry Pi Pico.
3. Make sure your project file is in the same directory.

Your project should look like this:

```text
/
├── main.py
└── ssdp.py
```

## 🚀 Getting Started

Import SSD+ and initialize the display:

```python
import ssdp
import time

ssdp.init()

ssdp.write("Hello SSD+!", 0, 0)
```

That's it! Your OLED display is ready.

## 📖 Documentation

### Initialization

```python
ssdp.init(
    scl=None,
    sda=None,
    id=0x3C,
    width=128,
    height=64,
    freq=400000
)
```

Initializes the OLED display.

Default settings:
- SCL: GP17
- SDA: GP16
- I2C address: `0x3C`
- Resolution: 128×64
- I2C frequency: 400000 Hz

### Display Text

```python
ssdp.write(text, x, y, autoupdate=True)
```

Displays text at the specified coordinates.

```python
ssdp.write("Hello World!", 2, 20)
```

Set `autoupdate=False` to postpone updating the display.

### Update Display

```python
ssdp.update()
```

Sends the framebuffer contents to the OLED display.

### Clear Display

```python
ssdp.clear()
```

Clears the display.

### Display Power

```python
ssdp.on()
ssdp.off()
```

Turns the OLED display ON or OFF.

### Pixel

```python
ssdp.pixel(x, y, state, autoupdate=True)
```

Turns an individual pixel ON or OFF.

```python
ssdp.pixel(20, 20, True)
ssdp.pixel(21, 20, False)
```

### Get Pixel State

```python
state = ssdp.get_pixel(x, y)
```

Returns `True` if the pixel is ON, otherwise returns `False`.

```python
print(ssdp.get_pixel(20, 20))
```

### Draw Line

```python
ssdp.line(x1, y1, x2, y2, thickness="1px", autoupdate=True)
```

Draws a line between two points.

```python
ssdp.line(0, 0, 127, 63)
ssdp.line(0, 63, 127, 0, thickness="3px")
```

### Draw Rectangle

```python
ssdp.rect(x1, y1, x2, y2, solid=False, autoupdate=True)
```

Draws a rectangle.

- `solid=False`: Outlined rectangle.
- `solid=True`: Filled rectangle.

```python
ssdp.rect(10, 10, 60, 40)
ssdp.rect(70, 10, 120, 40, solid=True)
```

### Draw Circle

```python
ssdp.circle(x, y, radius, solid=False, autoupdate=True)
```

Draws a circle using its center coordinates and radius.

```python
ssdp.circle(64, 32, 20)
ssdp.circle(64, 32, 15, solid=True)
```

### Draw Triangle

```python
ssdp.trg(x1, y1, x2, y2, x3, y3, solid=False, autoupdate=True)
```

Draws a triangle using three vertices.

```python
ssdp.trg(10, 10, 60, 10, 35, 55)
ssdp.trg(70, 10, 120, 10, 95, 55, solid=True)
```

## 🔄 Manual Display Updates

Drawing functions support `autoupdate`.

When `autoupdate=True`, changes are sent to the display automatically.

When `autoupdate=False`, changes are only made to the framebuffer until `ssdp.update()` is called.

Example:

```python
ssdp.init()
ssdp.clear()

ssdp.write("Hello World!", 2, 20, autoupdate=False)
ssdp.line(0, 0, 127, 63, autoupdate=False)
ssdp.rect(10, 10, 50, 40, autoupdate=False)

time.sleep(2)

ssdp.update()
```
