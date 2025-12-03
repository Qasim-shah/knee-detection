import os
from functools import lru_cache
from pathlib import Path
from typing import Any, Dict

import yaml

_DEFAULT_CONFIG_PATH = Path(__file__).resolve().parents[2] / "configs" / "datasets.yaml"


def _resolve_config_path(config_path: str | None) -> Path:
    if config_path is None:
        return _DEFAULT_CONFIG_PATH
    candidate = Path(config_path)
    if candidate.is_dir():
        candidate = candidate / "datasets.yaml"
    return candidate


@lru_cache(maxsize=4)
def load_datasets_config(config_path: str | None = None) -> Dict[str, Any]:
    path = _resolve_config_path(config_path)
    if not path.exists():
        raise FileNotFoundError(f"Dataset config not found at {path}")
    with path.open("r", encoding="utf-8") as fh:
        content = yaml.safe_load(fh) or {}
    datasets = content.get("datasets", {})
    if not datasets:
        raise ValueError(f"No datasets defined in {path}")
    return datasets


def explain_available_datasets(config_path: str | None = None) -> str:
    datasets = load_datasets_config(config_path)
    lines = []
    for key, meta in sorted(datasets.items()):
        desc = meta.get("description", "")
        pattern = meta.get("file_pattern", "*")
        lines.append(f"- {key}: {desc} (pattern: {pattern})")
    return "\n".join(lines)
