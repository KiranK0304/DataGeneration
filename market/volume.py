"""Market volume generation utilities.

Provides functions to simulate trading volume for synthetic data.
"""

import random
from typing import List, Optional


def generate_volume(
    length: int = 100,
    avg_volume: float = 1_000_000,
    seed: Optional[int] = None,
) -> List[float]:
    """Generate a synthetic volume series.

    Parameters
    ----------
    length : int
        Number of data points.
    avg_volume : float
        Average volume per period.
    seed : int, optional
        Random seed for reproducibility.

    Returns
    -------
    List[float]
        Volume values, each randomly varying ±20 % around *avg_volume*.
    """
    rng = random.Random(seed)
    return [avg_volume * rng.uniform(0.8, 1.2) for _ in range(length)]
