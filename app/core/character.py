from __future__ import annotations
from dataclasses import dataclass, field

@dataclass
class Character:
    name: str
    caste: str
    aliases: list[str]
    prompt: str
    summary: str = ""
    permissions: set[str] = field(default_factory=set)
    enabled: bool = True

    def matches(self, text: str) -> bool:
        normalized = text.casefold()

        candidates = [self.name, *self.aliases]

        return any(
            candidate.casefold() in normalized
            for candidate in candidates
            if candidate.strip()
        )

    def can(self, permission: str) -> bool:
        return permission in self.permissions
