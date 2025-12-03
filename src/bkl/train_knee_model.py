from __future__ import annotations

import argparse
import json
import logging
import os
from pathlib import Path
from typing import Sequence

from .logutils import configure_logging, log_event
from .training_pipeline import DATASET_SOURCES, DatasetSource, run_training_pipeline

logger = logging.getLogger(__name__)


def _parse_args(argv: Sequence[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Train battery knee prediction model across lab and telematics datasets")
    parser.add_argument(
        "--datasets",
        nargs="*",
        default=list(DATASET_SOURCES.keys()),
        help="Dataset keys to include (default: all available)",
    )
    parser.add_argument(
        "--storage-dir",
        default="artifacts",
        help="Directory where downloaded/raw files and intermediate artifacts will be cached",
    )
    parser.add_argument(
        "--model-output",
        default="outputs/models/knee_gradient_model",
        help="File path prefix for saving the trained model",
    )
    parser.add_argument("--smartcar-token", default=os.getenv("SMARTCAR_TOKEN"), help="Smartcar API OAuth token")
    parser.add_argument(
        "--smartcar-vehicles",
        nargs="*",
        default=os.getenv("SMARTCAR_VEHICLES", "").split(",") if os.getenv("SMARTCAR_VEHICLES") else None,
        help="Smartcar vehicle IDs to query",
    )
    parser.add_argument("--dlp-api-key", default=os.getenv("DLP_API_KEY"), help="DLP Labs API key")
    parser.add_argument(
        "--dlp-vehicles",
        nargs="*",
        default=os.getenv("DLP_VEHICLES", "").split(",") if os.getenv("DLP_VEHICLES") else None,
        help="DLP Labs vehicle IDs",
    )
    parser.add_argument("--log-level", default=None, help="Logging level (DEBUG, INFO, WARNING, ...)")
    return parser.parse_args(argv)


def main(argv: Sequence[str] | None = None) -> None:
    args = _parse_args(argv)
    configure_logging(args.log_level)

    sources: list[DatasetSource] = []
    for key in args.datasets:
        if key not in DATASET_SOURCES:
            logger.warning("Unknown dataset key requested", extra={"dataset": key})
            continue
        sources.append(DATASET_SOURCES[key])
    if not sources:
        raise SystemExit("No valid datasets selected for training")

    log_event(logger, "training.start", datasets=[s.key for s in sources])
    results = run_training_pipeline(
        storage_dir=Path(args.storage_dir),
        dataset_sources=sources,
        smartcar_token=args.smartcar_token,
        smartcar_vehicle_ids=args.smartcar_vehicles,
        dlp_api_key=args.dlp_api_key,
        dlp_vehicle_ids=args.dlp_vehicles,
        model_output=Path(args.model_output),
    )
    log_event(logger, "training.complete", **results)
    print(json.dumps(results, indent=2, default=str))


if __name__ == "__main__":
    main()
