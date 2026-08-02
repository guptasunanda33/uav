"""Block data model."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass(slots=True)
class Block:
    """Represents a blockchain block placeholder for later phases."""

    block_id: str
    previous_hash: str
    merkle_root: str
    ipfs_cid: str
    metadata: dict[str, Any] | None = None

    def to_dict(self) -> dict[str, Any]:
        """Convert the block object into a dictionary."""
        return {
            "block_id": self.block_id,
            "previous_hash": self.previous_hash,
            "merkle_root": self.merkle_root,
            "ipfs_cid": self.ipfs_cid,
            "metadata": self.metadata or {},
        }
