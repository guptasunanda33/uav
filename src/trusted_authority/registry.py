"""Registry placeholder module."""

from __future__ import annotations


class Registry:
    """Placeholder class for the registry of UAVs and assignments."""

    def __init__(self) -> None:
        self.entries: list[dict[str, object]] = []

    def add_entry(self, entry: dict[str, object]) -> None:
        """Add a registry entry."""
        self.entries.append(entry)
