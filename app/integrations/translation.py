from __future__ import annotations
from deep_translator import GoogleTranslator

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
