import argparse
import cv2
import numpy as np
#1
from util import COLOR_PRESETS, get_limits


def create_clean_mask(
    hsv_image: np.ndarray,
    hsv_ranges: list[tuple[np.ndarray, np.ndarray]],
    kernel: np.ndarray,
) -> np.ndarray:
    mask = np.zeros(hsv_image.shape[:2], dtype=np.uint8)

    for lower_limit, upper_limit in hsv_ranges:
        range_mask = cv2.inRange(hsv_image, lower_limit, upper_limit)
        mask = cv2.bitwise_or(mask, range_mask)

    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)
    mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel)
    return mask


def run_color_detection(
    color_name: str,
    camera_index: int,
    min_area: int,
    tolerance: int,
) -> None:
    bgr_color = COLOR_PRESETS[color_name]
    hsv_ranges = get_limits(bgr_color, hue_tolerance=tolerance)
    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))
    label = f"{color_name.capitalize()} Detected"

    cap = cv2.VideoCapture(camera_index)
    if not cap.isOpened():
        raise RuntimeError(
            f"Cannot open camera {camera_index}. Try another camera index."
        )

    try:
        while True:
            ret, frame = cap.read()
            if not ret:
                break

            hsv_image = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
            mask = create_clean_mask(hsv_image, hsv_ranges, kernel)

            contours, _ = cv2.findContours(
                mask,
                cv2.RETR_EXTERNAL,
                cv2.CHAIN_APPROX_SIMPLE,
            )

            for contour in contours:
                if cv2.contourArea(contour) < min_area:
                    continue

                x, y, w, h = cv2.boundingRect(contour)
                cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 3)
                cv2.putText(
                    frame,
                    label,
                    (x, max(25, y - 10)),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.7,
                    (0, 255, 0),
                    2,
                )

            cv2.imshow(f"{color_name.capitalize()} Color Detection", frame)
            cv2.imshow("Mask", mask)

            if cv2.waitKey(1) & 0xFF == ord("q"):
                break
    finally:
        cap.release()
        cv2.destroyAllWindows()


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Real-Time HSV Color Detection CLI")
    parser.add_argument(
        "--color",
        default="yellow",
        choices=list(COLOR_PRESETS.keys()),
    )
    parser.add_argument("--camera", type=int, default=0)
    parser.add_argument("--min-area", type=int, default=500)
    parser.add_argument("--tolerance", type=int, default=10)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    run_color_detection(
        color_name=args.color,
        camera_index=args.camera,
        min_area=args.min_area,
        tolerance=args.tolerance,
    )


if __name__ == "__main__":
    main()
