from __future__ import annotations
import speech_recognition as sr

class SpeechToText:
    def __init__(
        self,
        language: str = "ru-RU",
    ):
        self.language = language
        self.recognizer = sr.Recognizer()

    def listen(
        self,
        phrase_time_limit: int = 5,
    ) -> str:
        with sr.Microphone() as microphone:
            self.recognizer.adjust_for_ambient_noise(
                microphone
            )

            audio = self.recognizer.listen(
                microphone,
                phrase_time_limit=phrase_time_limit,
            )

        try:
            return self.recognizer.recognize_google(
                audio,
                language=self.language,
            )
        except sr.UnknownValueError:
            return ""
        except sr.RequestError as exc:
            raise RuntimeError(
                "Speech recognition failed."
            ) from exc
