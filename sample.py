"""Sample script to demonstrate the DataGenerator pipeline.

Running this script will execute the default data generation pipeline,
save a candlestick chart, and print a summary of the generated data
including label information.
"""

from pipeline import run_pipeline
from visualization import plot_candlestick


def main() -> None:
    """Execute the pipeline and display basic information about the results."""
    data = run_pipeline()

    for name, result in data.items():
        bars = result["bars"]
        labels = result["labels"]

        # Save candlestick chart
        plot_candlestick(
            bars,
            title=f"{name} — OHLC ({len(bars)} bars)",
            save_path=f"output/{name}.png",
        )

        # Print summary
        print(f"\n{'=' * 50}")
        print(f"Pattern : {name}")
        print(f"Total bars     : {labels['total_bars']}")
        print(f"Pattern start  : {labels['pattern_start']}")
        print(f"Pattern end    : {labels['pattern_end']}")
        print(f"Pattern length : {labels['pattern_end'] - labels['pattern_start']}")
        print(f"Noise bars     : {labels['total_bars'] - (labels['pattern_end'] - labels['pattern_start'])}")
        print(f"First bar      : {bars[0]}")
        print(f"{'=' * 50}")


if __name__ == "__main__":
    main()
