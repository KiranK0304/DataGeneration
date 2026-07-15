"""OHLC (Open‑High‑Low‑Close) data generation utilities.

Converts a base "close" price series into realistic OHLC bars by
simulating intra‑bar price action with configurable volatility.
"""

import random
from typing import Any, Dict, List, Optional


def generate_ohlc(
    base_prices: List[float],
    volatility: float = 0.015,
    seed: Optional[int] = None,
) -> List[Dict[str, Any]]:
    """Generate OHLC dictionaries from a list of base price values.

    Each base price is treated as the **close** of its bar.  Open, high,
    and low are derived by adding controlled randomness around that close.

    Rules that every real OHLC bar must satisfy:
    * ``low  <= open  <= high``
    * ``low  <= close <= high``

    Parameters
    ----------
    base_prices : List[float]
        Underlying price points (will become the close of each bar).
    volatility : float
        Controls how wide the high/low wicks are, expressed as a fraction
        of the close price (default ``0.015`` → ±1.5 %).
    seed : int, optional
        Random seed for reproducibility.

    Returns
    -------
    List[Dict[str, Any]]
        Each dict has keys: ``open``, ``high``, ``low``, ``close``, ``bar``.
    """
    rng = random.Random(seed)
    ohlc: List[Dict[str, Any]] = []

    prev_close: Optional[float] = None

    for idx, close in enumerate(base_prices):
        # ── Open ────────────────────────────────────────────────
        # First bar opens at its own close; subsequent bars open near
        # the previous bar's close with a small gap.
        if prev_close is None:
            open_price = close
        else:
            gap = rng.uniform(-volatility * 0.3, volatility * 0.3) * prev_close
            open_price = prev_close + gap

        # ── High / Low ──────────────────────────────────────────
        # Generate upper and lower wicks as fractions of close.
        upper_wick = rng.uniform(0.0, volatility) * close
        lower_wick = rng.uniform(0.0, volatility) * close

        body_top = max(open_price, close)
        body_bot = min(open_price, close)

        high = round(body_top + upper_wick, 4)
        low = round(body_bot - lower_wick, 4)

        ohlc.append(
            {
                "bar": idx,
                "open": round(open_price, 4),
                "high": high,
                "low": low,
                "close": round(close, 4),
            }
        )
        prev_close = close

    return ohlc
