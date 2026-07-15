"""Pattern label generation utilities.

Creates per‑bar labels indicating where a pattern occurs within a
generated price series.  Used for training ML models to detect
chart patterns.
"""

from dataclasses import dataclass, field
from typing import Any, Dict, List


@dataclass
class PatternLabel:
    """Label metadata for a single generated sample.

    Attributes
    ----------
    pattern_name : str
        Snake‑case name of the pattern (e.g. ``"cup_handle"``).
    total_bars : int
        Total number of bars in the series.
    pattern_start : int
        Bar index where the pattern begins (inclusive).
    pattern_end : int
        Bar index where the pattern ends (exclusive).
    bar_labels : List[str]
        Per‑bar label: ``"noise"`` or the *pattern_name* for each bar.
    """
    pattern_name: str
    total_bars: int
    pattern_start: int
    pattern_end: int
    bar_labels: List[str] = field(default_factory=list)

    def to_dict(self) -> Dict[str, Any]:
        """Serialise to a JSON‑friendly dictionary."""
        return {
            "pattern_name": self.pattern_name,
            "total_bars": self.total_bars,
            "pattern_start": self.pattern_start,
            "pattern_end": self.pattern_end,
            "bar_labels": self.bar_labels,
        }


def create_pattern_labels(
    pattern_name: str,
    total_bars: int,
    pattern_start: int,
    pattern_end: int,
) -> PatternLabel:
    """Build per‑bar labels for a generated sample.

    Parameters
    ----------
    pattern_name : str
        Name of the pattern (from ``generator.name``).
    total_bars : int
        Total number of bars in the series.
    pattern_start : int
        Bar index where the pattern region starts (inclusive).
    pattern_end : int
        Bar index where the pattern region ends (exclusive).

    Returns
    -------
    PatternLabel
        Dataclass containing the label metadata and per‑bar labels.
    """
    bar_labels: List[str] = []
    for i in range(total_bars):
        if pattern_start <= i < pattern_end:
            bar_labels.append(pattern_name)
        else:
            bar_labels.append("noise")

    return PatternLabel(
        pattern_name=pattern_name,
        total_bars=total_bars,
        pattern_start=pattern_start,
        pattern_end=pattern_end,
        bar_labels=bar_labels,
    )
