"""Flag data generator implementation.

Generates synthetic flag pattern data commonly used in technical analysis.
"""

from .base import BaseGenerator
from typing import Dict, List

class FlagGenerator(BaseGenerator):
    def __init__(self, config: Dict = None):
        super().__init__(config)
        self.amplitude = config.get("amplitude", 1.0)

    def generate(self) -> List[float]:
        """Generate a simple flag pattern.

        Returns
        -------
        List[float]
            Synthetic price points forming a flag shape.
        """
        length = self.config.get("length", 80)
        # Placeholder: short flat segment followed by a small upward trend
        flat = [0.0 for _ in range(length // 2)]
        upward = [self.amplitude * (i / (length // 2)) for i in range(1, length // 2 + 1)]
        return flat + upward
