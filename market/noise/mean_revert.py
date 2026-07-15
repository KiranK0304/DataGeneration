"""Ornstein‑Uhlenbeck (mean‑reverting) noise generator.

Adds a mean‑reverting component to a return series so that prices
don't drift too far from a baseline.  The discrete‑time OU process:

    r_t = θ × (μ − cumulative_t) + σ_ou × ε_t

where:
* *θ*  — speed of mean reversion (higher = snaps back faster)
* *μ*  — long‑run mean (we target zero cumulative drift)
* *σ_ou* — volatility of the mean‑reverting shocks
"""

import random
from typing import List, Optional


def mean_revert_returns(
    base_returns: List[float],
    theta: float = 0.05,
    sigma_ou: float = 0.005,
    seed: Optional[int] = None,
) -> List[float]:
    """Layer mean‑reverting adjustments onto an existing return series.

    Parameters
    ----------
    base_returns : List[float]
        Existing log‑returns (e.g. from GBM).
    theta : float
        Mean‑reversion speed.  ``0.0`` = no reversion, ``1.0`` = very
        aggressive snap‑back.
    sigma_ou : float
        Additional OU noise volatility.
    seed : int, optional
        Random seed for reproducibility.

    Returns
    -------
    List[float]
        Adjusted returns (same length as *base_returns*).
    """
    rng = random.Random(seed)
    adjusted: List[float] = []
    cumulative = 0.0

    for r in base_returns:
        # Pull the cumulative return back toward zero
        reversion = theta * (0.0 - cumulative)
        shock = sigma_ou * rng.gauss(0.0, 1.0)
        new_r = r + reversion + shock
        cumulative += new_r
        adjusted.append(new_r)

    return adjusted
