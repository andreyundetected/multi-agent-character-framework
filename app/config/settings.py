from __future__ import annotations
from dataclasses import dataclass
import os
from dotenv import load_dotenv

load_dotenv()

@dataclass(frozen=True)
class Settings:
    openai_api_key: str = os.getenv("OPENAI_API_KEY", "")
    openai_model: str = os.getenv("OPENAI_MODEL", "gpt-4o")

    local_server_url: str = os.getenv(
        "LOCAL_LLM_URL",
        "http://127.0.0.1:8000/generate",
    )
    local_server_password: str = os.getenv(
        "LOCAL_LLM_PASSWORD",
        "",
    )

    llama_cpp_binary: str = os.getenv(
        "LLAMA_CPP_BINARY",
        "",
    )
    llama_cpp_model: str = os.getenv(
        "LLAMA_CPP_MODEL",
        "",
    )

    provider: str = os.getenv(
        "LLM_PROVIDER",
        "openai",
    )

    max_output_tokens: int = int(
        os.getenv(
            "MAX_OUTPUT_TOKENS",
            "2048",
        )
    )

    temperature: float = float(
        os.getenv(
            "LLM_TEMPERATURE",
            "0.8",
        )
    )

    characters_directory: str = os.getenv(
        "CHARACTERS_DIRECTORY",
        "characters",
    )

    memory_file: str = os.getenv(
        "MEMORY_FILE",
        "data/memory.json",
    )

    enable_thoughts: bool = (
        os.getenv(
            "ENABLE_CHARACTER_THOUGHTS",
            "true",
        ).lower()
        == "true"
    )

settings = Settings()
