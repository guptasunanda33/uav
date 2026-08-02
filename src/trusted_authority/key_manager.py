"""Key management placeholder module."""

from __future__ import annotations


class KeyManager:
    """Placeholder class for Ed25519 key pair management."""

    def __init__(self) -> None:
        self.keys: dict[str, tuple[str, str]] = {}

    def create_key_pair(self, drone_id: str) -> tuple[str, str]:
        """Create placeholder key pair metadata."""
        key_pair = (f"{drone_id}_public", f"{drone_id}_private")
        self.keys[drone_id] = key_pair
        return key_pair
