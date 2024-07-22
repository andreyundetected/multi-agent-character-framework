from __future__ import annotations
from typing import Any
from openai import OpenAI
from app.config.settings import Settings
from app.providers.base import LLMProvider

class OpenAIProvider(LLMProvider):
    def __init__(
        self,
        settings: Settings,
    ):
        if not settings.openai_api_key:
            raise RuntimeError(
                "OPENAI_API_KEY is not configured."
            )

        self.client = OpenAI(
            api_key=settings.openai_api_key
        )
        self.model = settings.openai_model
        self.max_tokens = (
            settings.max_output_tokens
        )
        self.temperature = settings.temperature

    def generate(
        self,
        prompt: str,
        image: Any | None = None,
    ) -> str:
        if image is None:
            content = prompt
        else:
            content = [
                {
                    "type": "text",
                    "text": prompt,
                },
                {
                    "type": "image_url",
                    "image_url": {
                        "url": image,
                    },
                },
            ]

        response = (
            self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {
                        "role": "user",
                        "content": content,
                    }
                ],
                max_tokens=self.max_tokens,
                temperature=self.temperature,
            )
        )

        return (
            response.choices[0]
            .message
            .content
            or ""
        )
