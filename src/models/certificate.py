"""Certificate data model."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass(slots=True)
class Certificate:
    """Represents a digital certificate issued to a UAV."""

    subject_id: str
    public_key: str
    issued_at: str
    expires_at: str
    signature: str

    def to_dict(self) -> dict[str, Any]:
        """Convert the certificate object into a dictionary."""
        return {
            "subject_id": self.subject_id,
            "public_key": self.public_key,
            "issued_at": self.issued_at,
            "expires_at": self.expires_at,
            "signature": self.signature,
        }
