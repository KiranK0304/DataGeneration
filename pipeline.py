"""Pipeline orchestrator for DataGenerator.

Provides a simple function to run data generation using the configured
generators and export the results via the exporter utilities.
"""

from typing import Dict, Any
from configs.default import get_defaults
# from generators.vcp import VCPGenerator
from generators.cup_handle import CupHandleGenerator
# from generators.flag import FlagGenerator
from exporters.json import export_to_json


def run_pipeline(config: Dict[str, Any] = None) -> Dict[str, Any]:
    """Execute the data generation pipeline.

    Parameters
    ----------
    config : dict, optional
        Configuration dictionary. If omitted, defaults from
        ``configs.default`` are used.

    Returns
    -------
    Dict[str, Any]
        A dictionary keyed by pattern name.  Each value is a dict with:
        - ``bars``: List[Dict] — OHLC bars with volume and per‑bar label.
        - ``labels``: Dict — pattern location metadata.
    """
    cfg = config or get_defaults()

    # Instantiate generators
    # vcp = VCPGenerator(cfg)
    cup = CupHandleGenerator(cfg)
    # flag = FlagGenerator(cfg)

    # Generate OHLC data (pattern embedded in noise + labels)
    data: Dict[str, Any] = {
        # "vcp": vcp.generate_ohlc(),
        "cup_handle": cup.generate_ohlc(),
        # "flag": flag.generate_ohlc(),
    }

    # Export to JSON
    export_to_json(data, "output/data.json")

    return data
