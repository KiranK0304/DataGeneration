"""YOLO label generation utilities.

Provides functions to generate YOLO‑style bounding box annotations for synthetic data.
"""

from typing import List, Tuple, Dict

def yolo_format(box: Tuple[float, float, float, float], image_width: int, image_height: int) -> str:
    """Convert a bounding box to YOLO annotation format.

    Parameters
    ----------
    box : Tuple[float, float, float, float]
        (x_min, y_min, x_max, y_max) in pixel coordinates.
    image_width : int
        Width of the image.
    image_height : int
        Height of the image.

    Returns
    -------
    str
        YOLO formatted string: "class_id x_center y_center width height".
    """
    x_min, y_min, x_max, y_max = box
    x_center = (x_min + x_max) / 2.0 / image_width
    y_center = (y_min + y_max) / 2.0 / image_height
    width = (x_max - x_min) / image_width
    height = (y_max - y_min) / image_height
    # Using class_id = 0 as placeholder
    return f"0 {x_center:.6f} {y_center:.6f} {width:.6f} {height:.6f}"

def batch_yolo(labels: List[Tuple[float, float, float, float]], img_w: int, img_h: int) -> List[str]:
    """Convert a list of boxes to YOLO strings.
    """
    return [yolo_format(b, img_w, img_h) for b in labels]
