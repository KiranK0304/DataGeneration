# DataGenerator

## Overview

**DataGenerator** is a lightweight framework for generating synthetic market data and associated labels.  The current repository provides a clear, extensible folder layout but contains only placeholder implementations.  The goal is to build a modular pipeline that can:

1. **Generate** various technical‑analysis patterns (e.g., VCP, cup‑handle, flag) and basic market series (trend, volatility, volume, noise, OHLC).
2. **Export** the generated data to common formats such as CSV, JSON, Parquet and images.
3. **Label** the data for downstream machine‑learning tasks, supporting simple metadata, YOLO‑style bounding‑box annotations and sequential labels.
4. **Validate** the synthetic series to ensure they meet basic numeric and non‑empty constraints.
5. **Visualise** the results, starting with a candlestick chart for OHLC data.

## Planned Development Roadmap

| Milestone | Description |
|-----------|-------------|
| **v0.1 – Scaffold** | Directory structure and placeholder files are in place. No functional code yet. |
| **v0.2 – Core Generators** | Implement realistic generation logic for VCP, cup‑handle, flag and basic market utilities. |
| **v0.3 – Export & Labels** | Provide robust exporters (CSV, JSON, Parquet, PNG) and finish label modules (metadata, YOLO, sequence). |
| **v0.4 – Validation & Tests** | Add comprehensive validation helpers and unit tests for all generators and exporters. |
| **v0.5 – Visualization** | Expand visualization utilities (candlestick, line charts) and optionally interactive notebooks. |
| **v1.0 – Release** | Publish the package on PyPI with documentation and example notebooks. |

## Repository Layout

```
DataGenerator/
├─ configs/          # Configuration files (default, VCP, preset options)
├─ generators/       # Abstract BaseGenerator and concrete pattern generators
├─ market/           # Utilities for market‑level series (trend, volatility, etc.)
├─ labels/           # Functions to create metadata, YOLO and sequential labels
├─ validation/       # Simple data‑validation helpers
├─ exporters/        # Export functions for CSV, JSON, Parquet, image files
├─ visualization/    # Plotting utilities (e.g., candlestick chart)
├─ pipeline.py       # Orchestrates generation and export (placeholder)
├─ sample.py         # Example script demonstrating pipeline usage
├─ main.py           # Entry point (currently empty)
└─ README.md         # This file
```

## Getting Started

```bash
# Clone the repository
git clone https://github.com/your-org/DataGenerator.git
cd DataGenerator

# (Future) Install dependencies
# pip install -r requirements.txt

# Run the sample script (once implementations are added)
python sample.py
```

*At the moment the modules contain only placeholders; the next steps involve implementing the actual generation logic.*
