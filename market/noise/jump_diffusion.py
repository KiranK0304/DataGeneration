"""Merton jump‑diffusion (Poisson) noise generator.

Adds sudden, discrete price jumps to a return series, modelling
events like earnings surprises, news shocks, or flash crashes.

At each step there is a probability *λ* that a jump occurs.  If it
does, a normally‑distributed jump of mean *jump_mu* and std
*jump_sigma* is added to that step's return.
"""

import random
from typing import List, Optional


def add_jumps(
    base_returns: List[float],
    lam: float = 0.02,
    jump_mu: float = 0.0,
    jump_sigma: float = 0.03,
    seed: Optional[int] = None,
) -> List[float]:
    """Add Poisson‑distributed jumps to a return series.

    Parameters
    ----------
    base_returns : List[float]
        Input log‑returns.
    lam : float
        Jump probability per step (0.0–1.0).  ``0.02`` means roughly
        2 % of bars experience a jump.
    jump_mu : float
        Mean jump size.  ``0.0`` = symmetric up/down jumps.
    jump_sigma : float
        Standard deviation of jump sizes.
    seed : int, optional
        Random seed for reproducibility.

    Returns
    -------
    List[float]
        Returns with jumps overlaid (same length as input).
    """
    rng = random.Random(seed)
    result: List[float] = []

    for r in base_returns:
        if rng.random() < lam:
            jump = rng.gauss(jump_mu, jump_sigma)
            result.append(r + jump)
        else:
            result.append(r)

    return result
