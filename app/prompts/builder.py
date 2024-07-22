from __future__ import annotations
from app.core.character import Character
from app.core.character_manager import CharacterManager
from app.core.registry import CharacterRegistry
from app.memory.manager import MemoryManager
from app.prompts.templates import DEFAULT_COMMAND_RULES

class PromptBuilder:
    def __init__(
        self,
        characters: CharacterManager,
        registry: CharacterRegistry,
        memory: MemoryManager,
    ):
        self.characters = characters
        self.registry = registry
        self.memory = memory

    def build(
        self,
        character: Character,
        memory: MemoryManager,
    ) -> str:
        prompt = character.prompt

        prompt = self._replace(
            prompt,
            "{{MEMORY}}",
            memory.render(),
        )

        prompt = self._replace(
            prompt,
            "{{CHARACTER_REGISTRY}}",
            self._render_registry(),
        )

        prompt = self._replace(
            prompt,
            "{{PERSONALITIES}}",
            self._render_caste("personality"),
        )

        prompt = self._replace(
            prompt,
            "{{ASSISTANTS}}",
            self._render_caste("assistant"),
        )

        prompt = self._replace(
            prompt,
            "{{MODULES}}",
            self._render_caste("module"),
        )

        prompt = self._replace(
            prompt,
            "{{COMMAND_RULES}}",
            DEFAULT_COMMAND_RULES,
        )

        return prompt

    def _render_registry(self) -> str:
        lines = []

        for character in self.registry.all():
            lines.append(
                f"- {character.name} "
                f"[{character.caste}]"
                f": {character.summary}"
            )

        return "\n".join(lines) or "None"

    def _render_caste(
        self,
        caste: str,
    ) -> str:
        lines = []

        for character in self.registry.by_caste(
            caste
        ):
            lines.append(
                f"- {character.name}: "
                f"{character.summary}"
            )

        return "\n".join(lines) or "None"

    @staticmethod
    def _replace(
        text: str,
        placeholder: str,
        value: str,
    ) -> str:
        return text.replace(
            placeholder,
            value,
        )
