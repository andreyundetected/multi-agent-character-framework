from __future__ import annotations
from app.core.character import Character
from app.core.character_manager import CharacterManager

class CharacterRegistry:
    def __init__(
        self,
        manager: CharacterManager,
    ):
        self.manager = manager
        self._characters: dict[str, Character] = {}
        self.refresh()

    def refresh(self) -> None:
        self._characters = {
            character.name: character
            for character in self.manager.list_characters()
        }

    def get(self, name: str) -> Character | None:
        return self._characters.get(name)

    def require(self, name: str) -> Character:
        character = self.get(name)

        if character is None:
            raise KeyError(
                f"Character '{name}' does not exist."
            )

        return character

    def all(self) -> list[Character]:
        return list(self._characters.values())

    def by_caste(
        self,
        caste: str,
    ) -> list[Character]:
        return [
            character
            for character in self._characters.values()
            if character.caste == caste
        ]

    def find_alias(
        self,
        alias: str,
    ) -> Character | None:
        normalized = alias.casefold()

        for character in self._characters.values():
            candidates = [
                character.name,
                *character.aliases,
            ]

            if any(
                value.casefold() == normalized
                for value in candidates
            ):
                return character

        return None

    def register(
        self,
        character: Character,
    ) -> None:
        self._characters[character.name] = character

    def unregister(
        self,
        name: str,
    ) -> None:
        self._characters.pop(
            name,
            None,
        )
