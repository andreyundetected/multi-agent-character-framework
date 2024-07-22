from __future__ import annotations
from app.core.character import Character
from app.memory.manager import MemoryManager

class ContextBuilder:
    def build(
        self,
        character: Character,
        memory: MemoryManager,
    ) -> dict[str, str]:
        return {
            "character_name": character.name,
            "caste": character.caste,
            "summary": character.summary,
            "memory": memory.render(),
        }
