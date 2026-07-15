"""Image exporter placeholder.

Provides a simple function to save a numpy array as an image file.
"""

import os
from pathlib import Path
import numpy as np
from PIL import Image

def export_image(array: np.ndarray, file_path: str | Path) -> None:
    """Save a numpy array as an image (PNG).

    Parameters
    ----------
    array : np.ndarray
        Image data array. Expected shape (H, W) or (H, W, 3).
    file_path : str or Path
        Destination file path (should end with .png).
    """
    file_path = Path(file_path)
    file_path.parent.mkdir(parents=True, exist_ok=True)
    img = Image.fromarray(array)
    img.save(file_path, format="PNG")
