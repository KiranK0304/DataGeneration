"""Market volatility generation utilities.

Provides functions to simulate market volatility for synthetic data.
"""

import random
from typing import List

def generate_volatility(length: int = 100, base_vol: float = 0.02) -> List[float]:
    """Generate a volatility series.

    Parameters
    ----------
    length : int
        Number of data points.
    base_vol : float
        Base volatility level.
    """
    return [base_vol * random.uniform(0.5, 1.5) for _ in range(length)]
