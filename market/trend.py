"""Market trend generation utilities.

Provides functions to simulate market trends for synthetic data.
"""

import random
from typing import List

def generate_trend(length: int = 100, slope: float = 0.01) -> List[float]:
    """Generate a simple linear trend.

    Parameters
    ----------
    length : int
        Number of data points.
    slope : float
        Slope of the trend.
    """
    return [slope * i + random.uniform(-0.01, 0.01) for i in range(length)]
