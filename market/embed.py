"""Pattern embedding — places a deterministic pattern inside noise.

The core idea:

1. Generate a noisy price series of length *N* > pattern length *P*.
2. Pick a random insertion offset.
3. In the pattern region, blend the noise into the pattern shape.
4. Smooth cosine transitions at the boundaries so there's no jarring
   price jump.

The function returns the blended prices **and** the offset/length so
the caller can create labels.
"""

import math
import random
from dataclasses import dataclass, field
from typing import Dict, List, Optional

from market.noise import NoiseEngine


@dataclass
class EmbedResult:
    """Container for the output of :func:`embed_pattern`.

    Attributes
    ----------
    prices : List[float]
        Full blended price series (length = *total_length*).
    pattern_start : int
        Bar index where the pattern begins (inclusive).
    pattern_end : int
        Bar index where the pattern ends (exclusive).
    total_length : int
        Length of the full series.
    """
    prices: List[float]
    pattern_start: int
    pattern_end: int
    total_length: int


def _cosine_blend(t: float) -> float:
    """Smooth step from 0 → 1 using a cosine curve (t ∈ [0, 1])."""
    return 0.5 * (1.0 - math.cos(math.pi * t))


def embed_pattern(
    pattern: List[float],
    base_price: float = 100.0,
    padding_ratio: float = 1.5,
    intensity: float = 0.5,
    seed: Optional[int] = None,
) -> EmbedResult:
    """Embed a deterministic pattern inside a longer noisy series.

    Parameters
    ----------
    pattern : List[float]
        Deterministic price series from a generator's ``generate()``.
    base_price : float
        Starting price for the noise series.
    padding_ratio : float
        How much longer the output is vs. the pattern.
        ``1.5`` means 50 % extra bars of pure noise around the pattern.
    intensity : float
        Master noise knob (0.0 – 1.0).
    seed : int or None
        Random seed.

    Returns
    -------
    EmbedResult
        Contains the blended prices and pattern location metadata.
    """
    pat_len = len(pattern)
    total_len = max(int(math.ceil(pat_len * padding_ratio)), pat_len + 4)
    max_offset = total_len - pat_len

    # ── Pick random insertion offset ────────────────────────────
    rng = random.Random(seed)
    offset = rng.randint(0, max_offset)

    # ── Generate noise for the full length ──────────────────────
    noise_seed = seed + 100 if seed is not None else None
    engine = NoiseEngine(intensity=intensity, seed=noise_seed)
    noise_prices = engine.generate(length=total_len, base_price=base_price)

    # ── Overlay noise on the pattern region (~30 % of intensity) ─
    overlay_seed = seed + 200 if seed is not None else None
    overlay_engine = NoiseEngine(intensity=intensity * 0.3, seed=overlay_seed)
    overlay_returns = overlay_engine.generate_returns(pat_len)

    # Convert pattern to prices with noise overlay
    noisy_pattern: List[float] = []
    for i, p in enumerate(pattern):
        noisy_p = p * math.exp(overlay_returns[i])
        noisy_pattern.append(round(noisy_p, 4))

    # ── Blend ───────────────────────────────────────────────────
    # Transition zone: 5 bars or 3% of pattern length, whichever is larger
    blend_len = max(5, int(pat_len * 0.03))
    blend_len = min(blend_len, pat_len // 2)  # safety cap

    blended: List[float] = list(noise_prices)  # start with full noise

    for i in range(pat_len):
        bar_idx = offset + i

        # Compute blend weight: 1.0 = fully pattern, 0.0 = fully noise
        if i < blend_len:
            # Entry transition: noise → pattern
            w = _cosine_blend(i / blend_len)
        elif i >= pat_len - blend_len:
            # Exit transition: pattern → noise
            w = _cosine_blend((pat_len - 1 - i) / blend_len)
        else:
            # Core pattern region
            w = 1.0

        # Price‑level blending (weighted average)
        blended[bar_idx] = round(
            w * noisy_pattern[i] + (1.0 - w) * noise_prices[bar_idx], 4
        )

    return EmbedResult(
        prices=blended,
        pattern_start=offset,
        pattern_end=offset + pat_len,
        total_length=total_len,
    )
