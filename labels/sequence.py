"""Sequence label generation utilities.

Provides functions to create sequential labels for time‑series data.
"""

from typing import List, Dict

def generate_sequence_labels(length: int) -> List[int]:
    """Generate a simple sequence of integer labels from 0 to length‑1.
    """
    return list(range(length))

def label_mapping(labels: List[int]) -> Dict[int, str]:
    """Map integer labels to string identifiers.
    """
    return {label: f"label_{label}" for label in labels}
