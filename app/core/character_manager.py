from __future__ import annotations
from pathlib import Path
import re
import shutil
from app.core.character import Character

class CharacterManager:
    def __init__(self, root: str):
        self.root = Path(root)
        self.root.mkdir(
            parents=True,
            exist_ok=True,
        )

    def list_names(self) -> list[str]:
        names = []

        for directory in self.root.iterdir():
            if not directory.is_dir():
                continue

            if (
                directory / "prompt.txt"
            ).exists():
                names.append(directory.name)

        return sorted(names)

    def list_characters(self) -> list[Character]:
        return [
            self.load(name)
            for name in self.list_names()
        ]

    def exists(self, name: str) -> bool:
        return (
            self.root
            / name
            / "prompt.txt"
        ).exists()

    def path_for(self, name: str) -> Path:
        self._validate_name(name)
        return self.root / name

    def prompt_path(self, name: str) -> Path:
        return self.path_for(name) / "prompt.txt"

    def load(self, name: str) -> Character:
        path = self.prompt_path(name)

        if not path.exists():
            raise FileNotFoundError(
                f"Character '{name}' was not found."
            )

        prompt = path.read_text(
            encoding="utf-8",
        )

        caste = self._extract_tag(
            prompt,
            "CASTE",
        )

        aliases_text = self._extract_tag(
            prompt,
            "NAMES",
        )

        aliases = [
            item.strip()
            for item in aliases_text.split(",")
            if item.strip()
        ]

        summary = self._extract_section(
            prompt,
            "SUMMARIZE_START",
            "SUMMARIZE_END",
        )

        permissions = self._permissions_for_caste(
            caste,
        )

        return Character(
            name=name,
            caste=caste,
            aliases=aliases,
            prompt=prompt,
            summary=summary,
            permissions=permissions,
        )

    def create(
        self,
        name: str,
        prompt: str,
    ) -> Character:
        self._validate_name(name)

        directory = self.root / name

        if directory.exists():
            raise FileExistsError(
                f"Character '{name}' already exists."
            )

        directory.mkdir(parents=True)

        prompt_path = directory / "prompt.txt"
        prompt_path.write_text(
            prompt,
            encoding="utf-8",
        )

        return self.load(name)

    def delete(self, name: str) -> None:
        self._validate_name(name)

        directory = self.root / name

        if not directory.exists():
            raise FileNotFoundError(
                f"Character '{name}' does not exist."
            )

        shutil.rmtree(directory)

    def get_registry_data(self) -> list[dict]:
        result = []

        for character in self.list_characters():
            result.append(
                {
                    "name": character.name,
                    "caste": character.caste,
                    "aliases": character.aliases,
                    "summary": character.summary,
                    "enabled": character.enabled,
                }
            )

        return result

    @staticmethod
    def _extract_tag(
        prompt: str,
        tag: str,
    ) -> str:
        match = re.search(
            rf"<{re.escape(tag)}>\s*(.+)",
            prompt,
            flags=re.IGNORECASE,
        )

        if not match:
            return ""

        return match.group(1).strip()

    @staticmethod
    def _extract_section(
        prompt: str,
        start_tag: str,
        end_tag: str,
    ) -> str:
        match = re.search(
            rf"<{re.escape(start_tag)}>"
            rf"(.*?)"
            rf"<{re.escape(end_tag)}>",
            prompt,
            flags=re.IGNORECASE | re.DOTALL,
        )

        if not match:
            return ""

        return match.group(1).strip()

    @staticmethod
    def _permissions_for_caste(
        caste: str,
    ) -> set[str]:
        if caste == "module":
            return {
                "start_character",
                "read_character_prompt",
                "delete_character",
                "create_character",
            }

        if caste == "assistant":
            return {
                "start_character",
                "read_character_prompt",
            }

        return set()

    @staticmethod
    def _validate_name(name: str) -> None:
        if not re.fullmatch(
            r"[a-zA-Z0-9_-]+",
            name,
        ):
            raise ValueError(
                "Character names may contain only "
                "letters, digits, underscores and hyphens."
            )
