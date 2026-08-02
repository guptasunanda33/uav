"""Registry for the Trusted Authority Phase 2."""

from __future__ import annotations

from typing import Any


class Registry:
    """Store UAV registration details for later use."""

    def __init__(self) -> None:
        self.entries: list[dict[str, Any]] = []

    def add_entry(self, entry: dict[str, Any]) -> None:
        """Add one registry entry."""
        self.entries.append(entry)

    def clear(self) -> None:
        """Clear the registry."""
        self.entries.clear()
