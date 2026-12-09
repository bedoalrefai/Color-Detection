import cv2
import numpy as np


COLOR_PRESETS = {
    "yellow": (0, 255, 255),
    "red": (0, 0, 255),
    "green": (0, 255, 0),
    "blue": (255, 0, 0),
    "orange": (0, 165, 255),
    "cyan": (255, 255, 0),
    "purple": (128, 0, 128),
}


def get_limits(
    color: tuple[int, int, int] | list[int],
    hue_tolerance: int = 10,
    min_saturation: int = 100,
    min_value: int = 100,
) -> list[tuple[np.ndarray, np.ndarray]]:
    bgr_pixel = np.uint8([[color]])
    hsv_pixel = cv2.cvtColor(bgr_pixel, cv2.COLOR_BGR2HSV)
    hue = int(hsv_pixel[0][0][0])

    lower_hue = hue - hue_tolerance
    upper_hue = hue + hue_tolerance

    if lower_hue < 0:
        return [
            (
                np.array([0, min_saturation, min_value], dtype=np.uint8),
                np.array([upper_hue, 255, 255], dtype=np.uint8),
            ),
            (
                np.array([180 + lower_hue, min_saturation, min_value], dtype=np.uint8),
                np.array([179, 255, 255], dtype=np.uint8),
            ),
        ]

    if upper_hue > 179:
        return [
            (
                np.array([lower_hue, min_saturation, min_value], dtype=np.uint8),
                np.array([179, 255, 255], dtype=np.uint8),
            ),
            (
                np.array([0, min_saturation, min_value], dtype=np.uint8),
                np.array([upper_hue - 180, 255, 255], dtype=np.uint8),
            ),
        ]

    return [
        (
            np.array([lower_hue, min_saturation, min_value], dtype=np.uint8),
            np.array([upper_hue, 255, 255], dtype=np.uint8),
        )
    ]
