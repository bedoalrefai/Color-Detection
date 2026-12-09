# Real-Time Color Detection using Python, OpenCV, and HSV

## Overview
#
A lightweight, modular Python CLI tool for real-time color detection and tracking from a live webcam feed using **OpenCV** and the **HSV color space**. It supports multiple color presets (including wrap-around hues like red), applies morphological noise filtering to stabilize masks, and draws bounding boxes around detected objects.

## Key Features

- **Multi-Color Presets:** Detect `yellow`, `red`, `green`, `blue`, `orange`, `cyan`, or `purple` directly via CLI arguments.
- **Accurate Red Hue Wrapping:** Handles OpenCV's circular HSV hue range (`0–179`) by combining dual ranges with `cv2.bitwise_or` for colors near the red boundary.
- **Morphological Mask Cleaning:** Applies `MORPH_OPEN` and `MORPH_CLOSE` with an elliptical kernel to remove background noise and fill gaps inside detected regions.
- **Configurable CLI:** Adjust target color, camera index, minimum contour area, and hue tolerance without editing the code.

## Project Structure

```text
.
├── main.py            # Webcam capture, mask cleaning, contour detection, and CLI
├── util.py            # Color presets and HSV range calculation
├── requirements.txt   # Project dependencies
└── README.md
```

## How It Works

1. Convert the selected target BGR color into HSV range(s) once before starting the video loop.
2. Read frames from the webcam and convert each frame from `BGR` to `HSV`.
3. Build a binary mask using `cv2.inRange` (merging dual ranges when hue wraps around `0/179`).
4. Clean the mask using morphological opening and closing operations.
5. Extract external contours with `cv2.findContours` and filter out regions smaller than `--min-area`.
6. Draw bounding boxes and labels on the live feed alongside the binary mask window.

## Requirements

- Python 3.10+
- OpenCV (`opencv-python`)
- NumPy (`numpy`)

Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

### CLI Arguments

| Argument | Default | Description |
| :--- | :--- | :--- |
| `--color` | `yellow` | Target color (`yellow`, `red`, `green`, `blue`, `orange`, `cyan`, `purple`) |
| `--camera` | `0` | Webcam device index |
| `--min-area` | `500` | Minimum contour area in pixels to ignore small noise |
| `--tolerance` | `10` | Hue tolerance (`±`) around the target color |

### Examples

**Default (Yellow):**
```bash
python main.py
```

**Detect Red:**
```bash
python main.py --color red
```

**Detect Blue with custom area filter and tolerance:**
```bash
python main.py --color blue --min-area 800 --tolerance 15
```

Press **`q`** to exit the live windows.

## Notes

- Lighting conditions and camera white balance can shift HSV values; adjust `--tolerance` if detection is too strict or too loose.
- If the default camera does not open, try another index using `--camera 1`.
