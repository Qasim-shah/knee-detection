from __future__ import annotations

import json
import logging
import os
from typing import Any


def configure_logging(level: str | None = None) -> None:
    level = level or os.getenv("BKL_LOG_LEVEL", "INFO")
    logging.basicConfig(level=getattr(logging, level.upper(), logging.INFO), format="%(message)s")


def log_event(logger: logging.Logger, event: str, **payload: Any) -> None:
    record = {"event": event, **payload}
    logger.info(json.dumps(record, default=_json_default))


def _json_default(obj: Any) -> Any:  # pragma: no cover - fallback for non-serializable types
    if isinstance(obj, set):
        return list(obj)
    return str(obj)


__all__ = ["configure_logging", "log_event"]
