"""Default configuration for the DataGenerator pipeline."""

from typing import Any, Dict


def get_defaults() -> Dict[str, Any]:
    """Return the default configuration dictionary.

    Returns
    -------
    Dict[str, Any]
        Keys understood by the generators and market utilities.
    """
    return {
        # Pattern shape
        "start_price": 100.0,
        "total_length": 200,

        # Cup & Handle specifics
        "cup_depth": 0.15,
        "handle_depth_ratio": 0.33,
        "cup_ratio": 0.70,

        # Noise & embedding
        "intensity": 0.5,           # 0.0 (clean) → 1.0 (very noisy)
        "padding_ratio": 1.5,       # output = pattern_length × this
        "ohlc_volatility": 0.015,   # OHLC wick size as fraction of price

        # Volume
        "avg_volume": 1_000_000,

        # Reproducibility (None = non-deterministic)
        "seed": None,
    }
