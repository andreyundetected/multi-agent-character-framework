

class TextToSpeech:
    def speak(
        self,
        text: str,
        language: str = "ru",
    ) -> None:
        file = tempfile.NamedTemporaryFile(
            suffix=".mp3",
            delete=False,
        )
        path = file.name
        file.close()

        try:
            tts = gTTS(
                text=text,
                lang=language,
            )
            tts.save(path)
            playsound(path)
        finally:
            if os.path.exists(path):
                os.remove(path)
