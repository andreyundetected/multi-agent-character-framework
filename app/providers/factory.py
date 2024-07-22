from __future__ import annotations
from app.config.settings import Settings
from app.providers.base import LLMProvider
from app.providers.llama_cpp import LlamaCppProvider
from app.providers.local_server import (
    LocalServerProvider,
)
from app.providers.openai import OpenAIProvider

def create_provider(
    settings: Settings,
) -> LLMProvider:
    provider = settings.provider.casefold()

    if provider == "openai":
        return OpenAIProvider(settings)

    if provider in {
        "local",
        "local_server",
    }:
        return LocalServerProvider(settings)

    if provider in {
        "llama",
        "llama_cpp",
    }:
        return LlamaCppProvider(settings)

    raise ValueError(
        f"Unknown LLM provider: {settings.provider}"
    )
