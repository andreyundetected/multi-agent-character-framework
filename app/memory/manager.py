from __future__ import annotations
from app.memory.models import MemoryEntry
from app.memory.storage import JsonMemoryStorage

class MemoryManager:
    def __init__(
        self,
        storage: JsonMemoryStorage,
    ):
        self.storage = storage
        self.entries = storage.load()

    def add(
        self,
        speaker: str,
        text: str,
        message_type: str = "dialogue",
    ) -> MemoryEntry:
        entry = MemoryEntry(
            speaker=speaker,
            text=text,
            message_type=message_type,
        )

        self.entries.append(entry)
        self.save()

        return entry

    def save(self) -> None:
        self.storage.save(
            self.entries
        )

    def clear(self) -> None:
        self.entries.clear()
        self.save()

    def recent(
        self,
        limit: int = 20,
    ) -> list[MemoryEntry]:
        return self.entries[-limit:]

    def for_character(
        self,
        character_name: str,
    ) -> list[MemoryEntry]:
        return [
            entry
            for entry in self.entries
            if entry.speaker == character_name
        ]

    def render(
        self,
        limit: int | None = None,
    ) -> str:
        entries = (
            self.recent(limit)
            if limit is not None
            else self.entries
        )

        return "\n".join(
            f"{entry.speaker} | {entry.text}"
            for entry in entries
        )
