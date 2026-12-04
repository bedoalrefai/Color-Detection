# Color Detection using Python and OpenCV

## Overview

This project detects a selected color in a live webcam feed using **Python**, **OpenCV**, and **NumPy**. The program converts each camera frame from BGR to HSV, creates a mask for the selected color, finds matching regions, and draws a bounding box around the detected areas.

## How It Works

1. Open the webcam and read frames using `cv2.VideoCapture()`.
2. Convert each frame from the BGR color space to HSV with `cv2.cvtColor()`.
3. Define lower and upper HSV limits for the target color.
4. Create a binary mask using `cv2.inRange()`.
5. Find the detected regions with `cv2.findContours()`.
6. Ignore very small regions and draw rectangles around the remaining detections.
7. Display the camera frame and mask. Press **Q** to exit.

## Technologies

- Python
- OpenCV (`cv2`)
- NumPy

## Concepts Practiced

- BGR and HSV color spaces
- Color thresholds and HSV limits
- Binary masks
- Contour detection
- Bounding rectangles
- Real-time webcam processing

## Requirements

```bash
pip install opencv-python numpy
```

## Project Files

A typical project layout is:

```text
color-detection/
├── main.py
├── util.py
└── README.md
```

`util.py` contains the `get_limits(color)` helper, which converts the supplied BGR color into HSV and returns lower and upper HSV thresholds. Keep `main.py` and `util.py` in the same directory so the import works:

```python
from util import get_limits
```

## Run

From the project directory, run:

```bash
python main.py
```

If your script has a different filename, replace `main.py` with that filename. If the webcam does not open, try a different camera index in `cv2.VideoCapture(0)` (for example, `1` or `2`).

## Customize the Target Color

The target color is supplied as a BGR list. For example, this value represents yellow in BGR:

```python
yellow = [0, 255, 255]
```

Change the color and its HSV limits to detect another target color. Red may need two HSV ranges because its hue values wrap around the ends of the HSV hue scale.

## Expected Result

The program displays the live webcam image and a mask showing pixels that fall within the selected color range. Detected regions that pass the minimum-area filter are outlined with green rectangles.

## Notes

Detection quality depends on lighting, camera quality, and the chosen HSV thresholds. You may need to tune the limits for your environment.
