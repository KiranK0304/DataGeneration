"""Noise engine — composes all noise models into a single API.

Usage::

    from market.noise import NoiseEngine

    engine = NoiseEngine(intensity=0.5, seed=42)
    prices = engine.generate(length=300, base_price=100.0)

The ``intensity`` parameter (0.0 – 1.0) is the **single master knob**
that scales every sub‑model's amplitude.
"""

import math
from typing import List, Optional

from .brownian import brownian_returns
from .mean_revert import mean_revert_returns
from .garch import garch_filter
from .jump_diffusion import add_jumps


def _lerp(lo: float, hi: float, t: float) -> float:
    """Linear interpolation: lo at t=0, hi at t=1."""
    return lo + (hi - lo) * t


class NoiseEngine:
    """Compose Brownian motion, mean‑reversion, GARCH, and jump diffusion.

    Parameters
    ----------
    intensity : float
        Master amplitude knob (0.0 = nearly silent, 1.0 = very noisy).
    seed : int or None
        Master seed.  Sub‑models get derived seeds (seed+10, +20, …)
        so their randomness is independent but reproducible.
    """

    def __init__(self, intensity: float = 0.5, seed: Optional[int] = None):
        if not 0.0 <= intensity <= 1.0:
            raise ValueError("intensity must be between 0.0 and 1.0")
        self.intensity = intensity
        self.seed = seed

    # ── internal: map intensity → per‑model params ──────────────

    def _gbm_sigma(self) -> float:
        """GBM volatility per step: 0.001 … 0.02."""
        return _lerp(0.001, 0.02, self.intensity)

    def _ou_theta(self) -> float:
        """Mean‑reversion speed: 0.02 … 0.10."""
        return _lerp(0.02, 0.10, self.intensity)

    def _ou_sigma(self) -> float:
        """OU noise vol: 0.0005 … 0.008."""
        return _lerp(0.0005, 0.008, self.intensity)

    def _garch_alpha(self) -> float:
        """GARCH α (shock): 0.02 … 0.15."""
        return _lerp(0.02, 0.15, self.intensity)

    def _garch_beta(self) -> float:
        """GARCH β (persistence): 0.80 … 0.88."""
        return _lerp(0.80, 0.88, self.intensity)

    def _garch_omega(self) -> float:
        """GARCH ω: scaled from sigma²."""
        sigma = self._gbm_sigma()
        alpha = self._garch_alpha()
        beta = self._garch_beta()
        # ω = σ² × (1 − α − β)  so unconditional var ≈ σ²
        return (sigma ** 2) * max(1.0 - alpha - beta, 0.01)

    def _jump_lambda(self) -> float:
        """Jump probability per bar: 0.0 … 0.05."""
        return _lerp(0.0, 0.05, self.intensity)

    def _jump_sigma(self) -> float:
        """Jump size std: 0.005 … 0.04."""
        return _lerp(0.005, 0.04, self.intensity)

    # ── public API ──────────────────────────────────────────────

    def _derive_seed(self, offset: int) -> Optional[int]:
        """Return seed + offset, or None if no master seed."""
        return self.seed + offset if self.seed is not None else None

    def generate_returns(self, length: int) -> List[float]:
        """Generate a composed return series of *length* steps.

        Pipeline: GBM → mean‑reversion → GARCH → jumps.

        Returns
        -------
        List[float]
            Log‑returns ready to be converted to prices.
        """
        # 1. Geometric Brownian Motion — base random walk
        returns = brownian_returns(
            length,
            mu=0.0,
            sigma=self._gbm_sigma(),
            seed=self._derive_seed(10),
        )

        # 2. Ornstein–Uhlenbeck mean reversion
        returns = mean_revert_returns(
            returns,
            theta=self._ou_theta(),
            sigma_ou=self._ou_sigma(),
            seed=self._derive_seed(20),
        )

        # 3. GARCH(1,1) volatility clustering
        returns = garch_filter(
            returns,
            omega=self._garch_omega(),
            alpha=self._garch_alpha(),
            beta=self._garch_beta(),
            seed=self._derive_seed(30),
        )

        # 4. Poisson jump diffusion
        returns = add_jumps(
            returns,
            lam=self._jump_lambda(),
            jump_mu=0.0,
            jump_sigma=self._jump_sigma(),
            seed=self._derive_seed(40),
        )

        return returns

    def generate(self, length: int, base_price: float = 100.0) -> List[float]:
        """Generate a realistic noisy price series.

        Parameters
        ----------
        length : int
            Number of price points.
        base_price : float
            Starting price.

        Returns
        -------
        List[float]
            Simulated market prices of *length* points.
        """
        returns = self.generate_returns(length)

        # Convert log‑returns → prices
        prices: List[float] = []
        price = base_price
        for r in returns:
            price *= math.exp(r)
            prices.append(round(price, 4))

        return prices
