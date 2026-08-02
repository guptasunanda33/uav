"""Replay detection placeholder module."""

from __future__ import annotations


class ReplayDetector:
    """Placeholder class for replay attack detection."""

    def __init__(self) -> None:
        self.seen_signatures: set[str] = set()

    def is_replay(self, signature: str) -> bool:
        """Return whether a signature looks like a replay."""
        if signature in self.seen_signatures:
            return True
        self.seen_signatures.add(signature)
        return False
