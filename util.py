import cv2
import numpy as np

def get_limits(color):
    color = np.uint8([[color]])

    hsv_color = cv2.cvtColor(
        color,
        cv2.COLOR_BGR2HSV
    )

    hue = hsv_color[0][0][0]

    lower_limit = np.array(
        [max(0, hue - 10), 100, 100],
        dtype=np.uint8
    )

    upper_limit = np.array(
        [min(179, hue + 10), 255, 255],
        dtype=np.uint8
    )

    return lower_limit, upper_limit