"""Export data to CSV format.

Utility function to write iterable rows to a CSV file with optional header.
"""

import csv
from pathlib import Path
from typing import Iterable, Sequence, List, Optional

def export_to_csv(data: Iterable[Sequence], file_path: str | Path, header: Optional[List[str]] = None) -> None:
    """Write rows to a CSV file.

    Parameters
    ----------
    data : Iterable[Sequence]
        An iterable of row data (e.g., list of tuples).
    file_path : str or Path
        Destination file path.
    header : List[str], optional
        Optional header row.
    """
    file_path = Path(file_path)
    file_path.parent.mkdir(parents=True, exist_ok=True)
    with file_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if header:
            writer.writerow(header)
        writer.writerows(data)
