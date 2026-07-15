"""Candlestick chart visualization utilities.

Provides a function to plot OHLC data as a candlestick chart using matplotlib.
Accepts the ``List[Dict]`` format returned by ``BaseGenerator.generate_ohlc()``.
"""

import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
from typing import Any, Dict, List, Optional


def plot_candlestick(
    ohlc: List[Dict[str, Any]],
    title: str = "Candlestick Chart",
    show_volume: bool = True,
    save_path: str = "output/candlestick.png",
) -> None:
    """Plot a candlestick chart from OHLC dictionaries.

    Parameters
    ----------
    ohlc : List[Dict[str, Any]]
        Each dict must have keys: ``open``, ``high``, ``low``, ``close``.
        Optionally ``volume`` and ``bar`` (bar index).
    title : str, optional
        Chart title.
    show_volume : bool
        If *True* and volume data is present, render a volume sub‑plot.
    save_path : str, optional
        If provided, save the figure to this path instead of showing it.
    """
    has_volume = show_volume and "volume" in ohlc[0]

    # ── Set up figure ───────────────────────────────────────────
    if has_volume:
        fig, (ax_price, ax_vol) = plt.subplots(
            2, 1, figsize=(14, 7), sharex=True,
            gridspec_kw={"height_ratios": [3, 1]},
        )
        fig.subplots_adjust(hspace=0.05)
    else:
        fig, ax_price = plt.subplots(figsize=(14, 5))
        ax_vol = None

    color_up = "#26a69a"      # green
    color_down = "#ef5350"    # red
    wick_color = "#555555"
    body_width = 0.6
    wick_width = 1.0

    for bar in ohlc:
        idx = bar.get("bar", ohlc.index(bar))
        o, h, l, c = bar["open"], bar["high"], bar["low"], bar["close"]
        color = color_up if c >= o else color_down

        # Wick (high → low)
        ax_price.plot(
            [idx, idx], [l, h],
            color=wick_color, linewidth=wick_width, zorder=1,
        )
        # Body (open → close)
        body_bottom = min(o, c)
        body_height = abs(c - o) or (h - l) * 0.01  # avoid zero‑height rect
        ax_price.bar(
            idx, body_height, bottom=body_bottom, width=body_width,
            color=color, edgecolor=color, zorder=2,
        )

    ax_price.set_title(title, fontsize=14, fontweight="bold")
    ax_price.set_ylabel("Price")
    ax_price.grid(True, alpha=0.3)

    # ── Volume subplot ──────────────────────────────────────────
    if has_volume and ax_vol is not None:
        for bar in ohlc:
            idx = bar.get("bar", ohlc.index(bar))
            o, c = bar["open"], bar["close"]
            vol = bar["volume"]
            color = color_up if c >= o else color_down
            ax_vol.bar(idx, vol, width=body_width, color=color, alpha=0.6)

        ax_vol.set_ylabel("Volume")
        ax_vol.grid(True, alpha=0.3)
        ax_vol.yaxis.set_major_formatter(
            mticker.FuncFormatter(lambda x, _: f"{x / 1e6:.1f}M" if x >= 1e6 else f"{x / 1e3:.0f}K")
        )

    ax_price.set_xlabel("Bar")
    plt.tight_layout()

    if save_path:
        fig.savefig(save_path, dpi=150, bbox_inches="tight")
        print(f"Chart saved to {save_path}")
    else:
        plt.show()
