"""GARCH(1,1) volatility‑clustering noise generator.

Applies a GARCH(1,1) filter to a return series so that large moves
tend to cluster together (volatility clustering), a hallmark of real
financial data.

The model:

    σ²_t = ω + α × r²_{t−1} + β × σ²_{t−1}
    r_t  = r_t × (σ_t / σ_base)

where *ω*, *α*, *β* are GARCH parameters satisfying α + β < 1 for
stationarity.
"""

import math
import random
from typing import List, Optional


def garch_filter(
    base_returns: List[float],
    omega: float = 1e-6,
    alpha: float = 0.10,
    beta: float = 0.85,
    seed: Optional[int] = None,
) -> List[float]:
    """Apply GARCH(1,1) volatility clustering to a return series.

    Parameters
    ----------
    base_returns : List[float]
        Input log‑returns.
    omega : float
        Long‑run variance constant (ω).
    alpha : float
        Shock coefficient — how much yesterday's squared return
        feeds into today's variance.
    beta : float
        Persistence — how much yesterday's variance carries forward.
    seed : int, optional
        Random seed (used only for a tiny stabilisation jitter).

    Returns
    -------
    List[float]
        Returns rescaled by the GARCH conditional volatility.

    Notes
    -----
    The *base_returns* already contain the "shock direction"; this
    function only rescales their magnitude via the time‑varying σ.
    """
    rng = random.Random(seed)

    if not base_returns:
        return []

    # Initialise variance at the unconditional level ω / (1 − α − β)
    denom = max(1.0 - alpha - beta, 0.01)  # guard against degenerate params
    sigma2 = omega / denom
    sigma_base = math.sqrt(sigma2) if sigma2 > 0 else 1e-4

    filtered: List[float] = []
    prev_r = 0.0

    for r in base_returns:
        # Update conditional variance
        sigma2 = omega + alpha * (prev_r ** 2) + beta * sigma2
        sigma_t = math.sqrt(max(sigma2, 1e-10))

        # Rescale the return by the ratio of conditional vol to base vol
        scale = sigma_t / sigma_base if sigma_base > 0 else 1.0
        new_r = r * scale

        # Tiny jitter to break perfect symmetry
        new_r += rng.gauss(0.0, 1e-5)

        filtered.append(new_r)
        prev_r = new_r

    return filtered
