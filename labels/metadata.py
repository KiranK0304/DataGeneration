"""Metadata label utilities.

Provides functions to generate and manage metadata for synthetic data.
"""

from typing import Dict

def create_metadata(**kwargs) -> Dict[str, str]:
    """Create a simple metadata dictionary from given keyword arguments.

    Returns
    -------
    Dict[str, str]
        Metadata mapping keys to string values.
    """
    return {str(k): str(v) for k, v in kwargs.items()}
