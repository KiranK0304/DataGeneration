"""Export data to JSON format.

Utility function to serialize data to a JSON file.
"""

import json
from pathlib import Path
from typing import Any

def export_to_json(data: Any, file_path: str | Path, *, indent: int = 2) -> None:
    """Write data to a JSON file.

    Parameters
    ----------
    data : Any
        JSON‑serializable data.
    file_path : str or Path
        Destination file path.
    indent : int, optional
        Indentation level for pretty printing.
    """
    file_path = Path(file_path)
    file_path.parent.mkdir(parents=True, exist_ok=True)
    with file_path.open("w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=indent)
