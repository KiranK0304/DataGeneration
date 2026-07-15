"""Exporter utilities for DataGenerator.

Provides functions to export generated data to various formats.
"""

import json
import csv
from pathlib import Path


def export_to_json(data, file_path: str | Path):
    """Export data to a JSON file.

    Parameters
    ----------
    data : Any serializable
        Data to export.
    file_path : str or Path
        Destination file path.
    """
    file_path = Path(file_path)
    file_path.parent.mkdir(parents=True, exist_ok=True)
    with file_path.open("w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def export_to_csv(data, file_path: str | Path, header: list | None = None):
    """Export iterable rows to a CSV file.

    Parameters
    ----------
    data : Iterable[Sequence]
        Rows of data.
    file_path : str or Path
        Destination file path.
    header : list, optional
        Optional header row.
    """
    file_path = Path(file_path)
    file_path.parent.mkdir(parents=True, exist_ok=True)
    with file_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if header:
            writer.writerow(header)
        writer.writerows(data)

def export_to_parquet(data, file_path: str | Path):
    """Export a pandas DataFrame to Parquet.

    Parameters
    ----------
    data : pandas.DataFrame
        DataFrame to export.
    file_path : str or Path
        Destination parquet file.
    """
    import pandas as pd  # lazy import — pandas is optional

    if not isinstance(data, pd.DataFrame):
        raise TypeError("data must be a pandas DataFrame for parquet export")
    file_path = Path(file_path)
    file_path.parent.mkdir(parents=True, exist_ok=True)
    data.to_parquet(file_path)
