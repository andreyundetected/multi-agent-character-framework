from __future__ import annotations
import json
from pathlib import Path
from app.memory.models import MemoryEntry

class JsonMemoryStorage:
    def __init__(self, path: str):
        self.path = Path(path)

    def load(self) -> list[MemoryEntry]:
        if not self.path.exists():
            return []

        data = json.loads(
            self.path.read_text(
                encoding="utf-8"
            )
        )

        return [
            MemoryEntry.from_dict(item)
            for item in data
        ]

    def save(
        self,
        entries: list[MemoryEntry],
    ) -> None:
        self.path.parent.mkdir(
            parents=True,
            exist_ok=True,
        )

        payload = [
            entry.to_dict()
            for entry in entries
        ]

        self.path.write_text(
            json.dumps(
                payload,
                ensure_ascii=False,
                indent=2,
            ),
            encoding="utf-8",
        )
