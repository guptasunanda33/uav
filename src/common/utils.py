"""Utility helpers for the simulation project."""

from __future__ import annotations

from datetime import datetime, timezone


def current_timestamp() -> str:
    """Return the current UTC timestamp as an ISO string."""
    return datetime.now(timezone.utc).isoformat()
