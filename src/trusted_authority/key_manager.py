"""Key management for the Trusted Authority Phase 2."""

from __future__ import annotations

from typing import Any

from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import ed25519


class KeyManager:
    """Create simple Ed25519 key pairs for each UAV."""

    def __init__(self) -> None:
        self.keys: dict[str, dict[str, str]] = {}
        self._private_keys: dict[str, Any] = {}

    def create_key_pair(self, drone_id: str) -> tuple[str, str]:
        """Create an Ed25519 public/private key pair for one UAV."""
        private_key = ed25519.Ed25519PrivateKey.generate()

        private_pem = private_key.private_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PrivateFormat.PKCS8,
            encryption_algorithm=serialization.NoEncryption(),
        ).decode("utf-8")

        public_pem = private_key.public_key().public_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PublicFormat.SubjectPublicKeyInfo,
        ).decode("utf-8")

        self.keys[drone_id] = {
            "public_key": public_pem,
            "private_key": private_pem,
        }
        self._private_keys[drone_id] = private_key
        return public_pem, private_pem

    def get_private_key(self, drone_id: str) -> Any | None:
        """Return the private key object for a UAV if it exists."""
        return self._private_keys.get(drone_id)
