"""Geometric Brownian Motion (GBM) noise generator.

Simulates the base random‑walk behaviour of a stock price using the
classic GBM model:

    dS/S = μ·dt + σ·dW

where *dW* is a Wiener increment (normally distributed).

The function returns **log‑returns**, not prices, so they can be
composed with other noise models before conversion to prices.
"""

import math
import random
from typing import List, Optional


def brownian_returns(
    length: int,
    mu: float = 0.0,
    sigma: float = 0.01,
    seed: Optional[int] = None,
) -> List[float]:
    """Generate a series of GBM log‑returns.

    Parameters
    ----------
    length : int
        Number of return values to generate.
    mu : float
        Drift per step (annualised drift is not assumed — this is
        the raw per‑step mean).  Default ``0.0`` (no drift).
    sigma : float
        Volatility per step.  Controls how large each random move is.
    seed : int, optional
        Random seed for reproducibility.

    Returns
    -------
    List[float]
        Log‑returns of length *length*.
    """
    rng = random.Random(seed)
    dt = 1.0  # each step = 1 time unit
    returns: List[float] = []

    for _ in range(length):
        # Wiener increment: ε ~ N(0, 1)
        epsilon = rng.gauss(0.0, 1.0)
        r = (mu - 0.5 * sigma ** 2) * dt + sigma * math.sqrt(dt) * epsilon
        returns.append(r)

    return returns
