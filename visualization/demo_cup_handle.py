"""Demo: Generate and visualize a Cup & Handle pattern as OHLC candles."""

import sys
import os

# Ensure the root directory is in sys.path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from generators.cup_handle import CupHandleGenerator
from visualization.candlestick import plot_candlestick


def generate():
    generator = CupHandleGenerator(config={
        "total_length": 120,
        "start_price": 150.0,
        "cup_depth": 0.18,
        "handle_depth_ratio": 0.35,
        "noise_magnitude": 0.008,
        "ohlc_volatility": 0.012,
        "avg_volume": 2_500_000,
        "seed": 42,
    })

    # generate_ohlc() does: base prices → noise → OHLC bars → volume
    ohlc_data = generator.generate_ohlc()

    print(f"Pattern : {generator.name}")
    print(f"Bars    : {len(ohlc_data)}")
    print(f"Sample  : {ohlc_data[0]}")

    plot_candlestick(ohlc_data, title=f"Cup & Handle — {generator.name}")


# if __name__ == "__main__":
#     main()
