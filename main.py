"""Entry point for the UAV Hierarchical Blockchain Logging Framework."""

from __future__ import annotations

from src.common.config import load_config
from src.common.logger import get_logger


def main() -> None:
    """Run the Phase 1 initialization flow."""
    config = load_config()
    logger = get_logger("main")
    logger.info("Phase 1 scaffold initialized")
    logger.info("Configuration loaded from configs")


if __name__ == "__main__":
    main()
