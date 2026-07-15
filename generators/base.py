"""Abstract base class for all pattern generators.

Every concrete generator (cup‑handle, VCP, flag, …) inherits from
:class:`BaseGenerator` and implements the :meth:`generate` method.

The full generation pipeline is:

1. ``generate()`` → deterministic base price series (List[float]).
2. ``generate_ohlc()`` → embeds the pattern in noise → converts to
   OHLC bars → attaches volume + labels → returns a rich ``Dict``
   ready for visualization, export, or model training.
"""

from abc import ABC, abstractmethod
from typing import Any, Dict, List, Optional

from market.embed import embed_pattern
from market.ohlc import generate_ohlc
from market.volume import generate_volume
from labels.pattern import create_pattern_labels


class BaseGenerator(ABC):
    """Abstract base class for all pattern generators.

    Parameters
    ----------
    config : dict, optional
        Generator‑specific configuration.  Each subclass picks the keys
        it needs; unknown keys are silently ignored.

    Common config keys (used by the base class)
    --------------------------------------------
    intensity : float
        Noise amplitude, 0.0 (clean) to 1.0 (very noisy).
        Default ``0.5``.
    padding_ratio : float
        Output length multiplier vs. pattern length.
        Default ``1.5`` (50 % extra bars of noise).
    ohlc_volatility : float
        OHLC wick size as a fraction of price.  Default ``0.015``.
    avg_volume : float
        Average volume per bar.  Default ``1_000_000``.
    seed : int or None
        Master seed for reproducibility.  Default ``None``.
    """

    def __init__(self, config: Dict[str, Any] = None):
        self.config = config or {}

    @property
    def name(self) -> str:
        """Return a snake_case pattern name derived from the class name.

        Example: ``CupHandleGenerator`` → ``"cup_handle"``
        """
        cls_name = type(self).__name__.replace("Generator", "")
        result: list[str] = []
        for i, ch in enumerate(cls_name):
            if ch.isupper() and i > 0:
                result.append("_")
            result.append(ch.lower())
        return "".join(result)

    # -----------------------------------------------------------------
    # Abstract – subclasses MUST implement
    # -----------------------------------------------------------------

    @abstractmethod
    def generate(self) -> List[float]:
        """Generate and return a list of price points forming the pattern.

        Returns
        -------
        List[float]
            Deterministic price series with no randomness or market noise.
        """
        ...

    # -----------------------------------------------------------------
    # Concrete – full OHLC pipeline with embedding + labels
    # -----------------------------------------------------------------

    def generate_ohlc(self) -> Dict[str, Any]:
        """Run the full pipeline: pattern → embed in noise → OHLC + volume + labels.

        Returns
        -------
        Dict[str, Any]
            ``bars`` : List[Dict]
                OHLC bar dicts (``bar``, ``open``, ``high``, ``low``,
                ``close``, ``volume``, ``label``).
            ``labels`` : Dict
                Pattern label metadata (``pattern_name``,
                ``pattern_start``, ``pattern_end``, ``total_bars``,
                ``bar_labels``).
        """
        seed: Optional[int] = self.config.get("seed", None)
        intensity: float = self.config.get("intensity", 0.5)
        padding_ratio: float = self.config.get("padding_ratio", 1.5)
        ohlc_vol: float = self.config.get("ohlc_volatility", 0.015)
        avg_vol: float = self.config.get("avg_volume", 1_000_000)
        start_price: float = self.config.get("start_price", 100.0)

        # 1. Deterministic base prices from the subclass
        base_prices = self.generate()

        # 2. Embed pattern inside a longer noisy series
        embed = embed_pattern(
            pattern=base_prices,
            base_price=start_price,
            padding_ratio=padding_ratio,
            intensity=intensity,
            seed=seed,
        )

        # 3. Convert blended prices to OHLC bars
        ohlc_seed = seed + 300 if seed is not None else None
        bars = generate_ohlc(
            embed.prices, volatility=ohlc_vol, seed=ohlc_seed,
        )

        # 4. Attach volume
        vol_seed = seed + 400 if seed is not None else None
        volumes = generate_volume(
            length=len(bars), avg_volume=avg_vol, seed=vol_seed,
        )

        # 5. Create per‑bar labels
        label_info = create_pattern_labels(
            pattern_name=self.name,
            total_bars=embed.total_length,
            pattern_start=embed.pattern_start,
            pattern_end=embed.pattern_end,
        )

        # 6. Merge volume and labels into each bar dict
        for bar, vol, lbl in zip(bars, volumes, label_info.bar_labels):
            bar["volume"] = round(vol)
            bar["label"] = lbl

        return {
            "bars": bars,
            "labels": label_info.to_dict(),
        }
