"""Configuration loading helpers for the simulation project."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import yaml


BASE_DIR = Path(__file__).resolve().parents[1]
CONFIG_DIR = BASE_DIR.parent / "configs"


def load_config(config_name: str | None = None) -> dict[str, Any]:
    """Load a YAML configuration file from the configs directory."""
    if config_name is None:
        config_name = "simulation.yaml"

    config_path = CONFIG_DIR / config_name
    if not config_path.exists():
        raise FileNotFoundError(f"Configuration file not found: {config_path}")

    with config_path.open("r", encoding="utf-8") as handle:
        return yaml.safe_load(handle) or {}
