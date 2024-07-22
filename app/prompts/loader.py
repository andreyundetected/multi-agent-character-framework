from __future__ import annotations
from pathlib import Path

class PromptLoader:
    def __init__(
        self,
        characters_directory: str,
    ):
        self.root = Path(
            characters_directory
        )

    def load(
        self,
        character_name: str,
    ) -> str:
        path = (
            self.root
            / character_name
            / "prompt.txt"
        )

        if not path.exists():
            raise FileNotFoundError(
                f"Prompt for '{character_name}' "
                "was not found."
            )

        return path.read_text(
            encoding="utf-8"
        )
