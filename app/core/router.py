from __future__ import annotations
import re
from app.core.character import Character
from app.core.registry import CharacterRegistry

class CharacterRouter:
    def __init__(
        self,
        registry: CharacterRegistry,
    ):
        self.registry = registry

    def route(
        self,
        text: str,
    ) -> list[Character]:
        matches: list[tuple[int, Character]] = []

        for character in self.registry.all():
            positions: list[int] = []

            aliases = [
                character.name,
                *character.aliases,
            ]

            for alias in aliases:
                if not alias.strip():
                    continue

                match = re.search(
                    rf"(?<!\w)"
                    rf"{re.escape(alias)}"
                    rf"(?!\w)",
                    text,
                    flags=re.IGNORECASE,
                )

                if match:
                    positions.append(
                        match.start()
                    )

            if positions:
                matches.append(
                    (
                        min(positions),
                        character,
                    )
                )

        matches.sort(
            key=lambda item: item[0]
        )

        return [
            character
            for _, character in matches
            if character.enabled
        ]
