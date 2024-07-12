

class Translator:
    def translate(
        self,
        text: str,
        source: str,
        target: str,
    ) -> str:
        return GoogleTranslator(
            source=source,
            target=target,
        ).translate(text)
