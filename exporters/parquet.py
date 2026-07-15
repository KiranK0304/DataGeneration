"""Export data to Parquet format.

Utility function to export a pandas DataFrame to a Parquet file.
"""

from pathlib import Path
import pandas as pd

def export_to_parquet(data: pd.DataFrame, file_path: str | Path) -> None:
    """Write a DataFrame to a Parquet file.

    Parameters
    ----------
    data : pd.DataFrame
        DataFrame to export.
    file_path : str or Path
        Destination file path.
    """
    if not isinstance(data, pd.DataFrame):
        raise TypeError("data must be a pandas DataFrame")
    file_path = Path(file_path)
    file_path.parent.mkdir(parents=True, exist_ok=True)
    data.to_parquet(file_path)
