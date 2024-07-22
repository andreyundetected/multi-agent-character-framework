from __future__ import annotations
from typing import Any
import requests
from app.config.settings import Settings
from app.providers.base import LLMProvider

class LocalServerProvider(LLMProvider):
    def __init__(
        self,
        settings: Settings,
    ):
        self.url = settings.local_server_url
        self.password = (
            settings.local_server_password
        )
        self.max_tokens = (
            settings.max_output_tokens
        )

    def generate(
        self,
        prompt: str,
        image: Any | None = None,
    ) -> str:
        if image is not None:
            raise ValueError(
                "The local HTTP provider does not "
                "support image input."
            )

        response = requests.post(
            self.url,
            json={
                "prompt": prompt,
                "password": self.password,
                "num_token": self.max_tokens,
            },
            timeout=120,
        )

        response.raise_for_status()

        data = response.json()

        if "response" not in data:
            raise RuntimeError(
                "Local server response does not "
                "contain a 'response' field."
            )

        return str(
            data["response"]
        )
