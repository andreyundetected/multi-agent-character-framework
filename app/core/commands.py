from __future__ import annotations
from dataclasses import dataclass
import re
from app.core.character_manager import CharacterManager
from app.core.registry import CharacterRegistry
from app.memory.manager import MemoryManager
from app.prompts.builder import PromptBuilder
from app.providers.base import LLMProvider

@dataclass
class CharacterCommand:
    character_name: str
    action: str
    argument: str = ""

class CommandParser:
    PATTERN = re.compile(
        r"<"
        r"(?P<character>[a-zA-Z0-9_-]+)"
        r":"
        r"(?P<action>"
        r"start|prompt|delete|create"
        r")"
        r"(?:\s+(?P<argument>.*?))?"
        r">",
        flags=re.IGNORECASE,
    )

    def parse(
        self,
        text: str,
    ) -> list[CharacterCommand]:
        commands = []

        for match in self.PATTERN.finditer(text):
            commands.append(
                CharacterCommand(
                    character_name=match.group(
                        "character"
                    ),
                    action=match.group(
                        "action"
                    ).lower(),
                    argument=(
                        match.group("argument")
                        or ""
                    ).strip(),
                )
            )

        return commands

class CommandExecutor:
    def __init__(
        self,
        characters: CharacterManager,
        registry: CharacterRegistry,
        memory: MemoryManager,
        prompt_builder: PromptBuilder,
        provider: LLMProvider,
    ):
        self.characters = characters
        self.registry = registry
        self.memory = memory
        self.prompt_builder = prompt_builder
        self.provider = provider

    def execute(
        self,
        source_character,
        command: CharacterCommand,
    ) -> str | None:
        permission = self._permission_for(
            command.action
        )

        if not source_character.can(
            permission
        ):
            self.memory.add(
                "system",
                (
                    f"Permission denied: "
                    f"{source_character.name} cannot "
                    f"execute {command.action}."
                ),
                message_type="system",
            )
            return None

        if (
            command.action != "create"
            and not self.characters.exists(
                command.character_name
            )
        ):
            self.memory.add(
                "system",
                (
                    f"Command failed: character "
                    f"'{command.character_name}' "
                    f"does not exist."
                ),
                message_type="system",
            )
            return None

        if command.action == "start":
            return self._start(
                command.character_name
            )

        if command.action == "prompt":
            return self._prompt(
                command.character_name
            )

        if command.action == "delete":
            return self._delete(
                command.character_name
            )

        if command.action == "create":
            return self._create(
                command.argument
            )

        return None

    def _start(
        self,
        character_name: str,
    ) -> str:
        character = self.characters.load(
            character_name
        )

        prompt = self.prompt_builder.build(
            character,
            self.memory,
        )

        response = self.provider.generate(
            prompt
        )

        self.memory.add(
            character.name,
            response,
        )

        return response

    def _prompt(
        self,
        character_name: str,
    ) -> str:
        prompt = self.characters.load_prompt(
            character_name
        )

        self.memory.add(
            "system",
            prompt,
            message_type="character_prompt",
        )

        return prompt

    def _delete(
        self,
        character_name: str,
    ) -> str:
        self.characters.delete(
            character_name
        )

        self.registry.unregister(
            character_name
        )

        result = (
            f"Character '{character_name}' "
            "was deleted."
        )

        self.memory.add(
            "system",
            result,
            message_type="system",
        )

        return result

    def _create(
        self,
        specification: str,
    ) -> str:
        if "|" not in specification:
            return (
                "Create command requires "
                "'name | prompt'."
            )

        name, prompt = (
            part.strip()
            for part in specification.split(
                "|",
                1,
            )
        )

        character = self.characters.create(
            name,
            prompt,
        )

        self.registry.register(
            character
        )

        result = (
            f"Character '{character.name}' "
            "was created."
        )

        self.memory.add(
            "system",
            result,
            message_type="character_created",
        )

        return result

    @staticmethod
    def _permission_for(
        action: str,
    ) -> str:
        mapping = {
            "start": "start_character",
            "prompt": "read_character_prompt",
            "delete": "delete_character",
            "create": "create_character",
        }

        return mapping[action]
