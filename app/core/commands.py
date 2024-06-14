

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
