"""Cup‑and‑handle pattern generator.

Produces a cup‑and‑handle price series.  The **deterministic** shape is
built from two cosine‑based curves:

1. **Cup** – A smooth, symmetric U‑shaped dip from the left rim down to
   the cup bottom and back up to the right rim.
2. **Handle** – A shallower dip right after the right rim, recovering
   back to approximately the rim level.

Call ``generate()`` for the raw base prices (no noise).
Call ``generate_ohlc()`` for full OHLC bars with noise and volume — this
is what you should use for visualization and export.
"""

import math
from typing import Any, Dict, List

from .base import BaseGenerator


class CupHandleGenerator(BaseGenerator):
    """Generate a cup‑and‑handle price pattern.

    Config keys
    -----------
    start_price : float
        Price at the left rim of the cup (default ``100.0``).
    cup_depth : float
        Depth of the cup expressed as a **fraction** of ``start_price``
        (default ``0.15``, i.e. a 15 % dip).
    handle_depth_ratio : float
        Depth of the handle expressed as a **fraction** of the absolute
        cup depth (default ``0.33``, i.e. the handle is ≈ ⅓ as deep as
        the cup).
    cup_ratio : float
        Fraction of ``total_length`` allocated to the cup phase
        (default ``0.70``).
    total_length : int
        Total number of price points in the returned series
        (default ``200``).

    Inherited config keys (see ``BaseGenerator``)
    -----------------------------------------------
    noise_magnitude, ohlc_volatility, avg_volume, seed
    """

    def __init__(self, config: Dict[str, Any] = None):
        super().__init__(config)

        self.start_price: float = self.config.get("start_price", 100.0)
        self.cup_depth: float = self.config.get("cup_depth", 0.15)
        self.handle_depth_ratio: float = self.config.get("handle_depth_ratio", 0.33)
        self.cup_ratio: float = self.config.get("cup_ratio", 0.70)
        self.total_length: int = self.config.get("total_length", 200)

    # -----------------------------------------------------------------
    # Internal helpers
    # -----------------------------------------------------------------

    def _cosine_dip(self, length: int, depth: float) -> List[float]:
        """Return a symmetric cosine dip of *length* points.

        The curve starts at ``self.start_price``, dips by *depth* at
        the midpoint, and returns to ``self.start_price``.

        Math
        ----
        ``price_i = rim − (depth / 2) × (1 − cos(2π × i / (n − 1)))``

        At *i = 0* and *i = n − 1* the cosine term equals 1 → price = rim.
        At *i = (n − 1) / 2* the cosine term equals −1 → price = rim − depth.
        """
        rim = self.start_price
        half_depth = depth / 2.0
        prices: List[float] = []

        for i in range(length):
            t = i / (length - 1) if length > 1 else 0.0
            price = rim - half_depth * (1.0 - math.cos(2.0 * math.pi * t))
            prices.append(round(price, 4))

        return prices

    # -----------------------------------------------------------------
    # Public API
    # -----------------------------------------------------------------

    def generate(self) -> List[float]:
        """Generate the deterministic cup‑and‑handle base price series.

        Returns
        -------
        List[float]
            ``total_length`` price values forming the pattern.  The list
            is deterministic — calling ``generate()`` twice with the same
            config yields identical output.

        Notes
        -----
        For OHLC bars with noise and volume, use ``generate_ohlc()``
        (inherited from ``BaseGenerator``).
        """
        cup_length = int(self.total_length * self.cup_ratio)
        handle_length = self.total_length - cup_length

        # Absolute depths in price units
        cup_abs_depth = self.cup_depth * self.start_price
        handle_abs_depth = cup_abs_depth * self.handle_depth_ratio

        cup = self._cosine_dip(cup_length, cup_abs_depth)
        handle = self._cosine_dip(handle_length, handle_abs_depth)

        # Both curves start & end at the rim, so the junction point
        # (cup[-1] == handle[0] == rim) appears twice — that's fine,
        # it simply means two consecutive ticks at the rim before the
        # handle dips.
        return cup + handle
