from __future__ import annotations
from dataclasses import dataclass
from app.core.character import Character
from app.core.commands import (
    CharacterCommand,
    CommandExecutor,
    CommandParser,
)
from app.memory.manager import MemoryManager
from app.prompts.builder import PromptBuilder
from app.providers.base import LLMProvider

@dataclass
class CharacterResponse:
    character: str
    text: str
    commands: list[CharacterCommand]

class CharacterExecutor:
    def __init__(
        self,
        provider: LLMProvider,
        prompt_builder: PromptBuilder,
        command_parser: CommandParser,
        command_executor: CommandExecutor,
        memory: MemoryManager,
    ):
        self.provider = provider
        self.prompt_builder = prompt_builder
        self.command_parser = command_parser
        self.command_executor = command_executor
        self.memory = memory

    def execute(
        self,
        character: Character,
    ) -> CharacterResponse:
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

        commands = self.command_parser.parse(
            response
        )

        for command in commands:
            self.command_executor.execute(
                character,
                command,
            )

        return CharacterResponse(
            character=character.name,
            text=response,
            commands=commands,
        )
