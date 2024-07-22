from __future__ import annotations
from dataclasses import asdict, dataclass
from datetime import datetime, timezone

@dataclass
class MemoryEntry:
    speaker: str
    text: str
    message_type: str = "dialogue"
    timestamp: str = ""

    def __post_init__(self) -> None:
        if not self.timestamp:
            self.timestamp = (
                datetime.now(
                    timezone.utc
                ).isoformat()
            )

    def to_dict(self) -> dict:
        return asdict(self)

    @classmethod
    def from_dict(
        cls,
        data: dict,
    ) -> "MemoryEntry":
        return cls(
            speaker=data["speaker"],
            text=data["text"],
            message_type=data.get(
                "message_type",
                "dialogue",
            ),
            timestamp=data.get(
                "timestamp",
                "",
            ),
        )
