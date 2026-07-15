"""Validation utilities for generated data.

Provides basic validation functions to ensure synthetic data meets expected constraints.
"""

from typing import Iterable, Any

def validate_non_empty(data: Iterable[Any]) -> bool:
    """Check that the iterable contains at least one item.
    """
    return any(True for _ in data)

def validate_numeric(data: Iterable[Any]) -> bool:
    """Ensure all items in the iterable are numeric types (int or float).
    """
    return all(isinstance(item, (int, float)) for item in data)

def run_validations(data: Iterable[Any]) -> dict:
    """Run a suite of validations on the data and return a results dict.
    """
    results = {
        "non_empty": validate_non_empty(data),
        "numeric": validate_numeric(data),
    }
    return results
