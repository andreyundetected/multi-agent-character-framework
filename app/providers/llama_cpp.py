from __future__ import annotations
import subprocess
from typing import Any
from app.config.settings import Settings
from app.providers.base import LLMProvider

class LlamaCppProvider(LLMProvider):
    def __init__(
        self,
        settings: Settings,
    ):
        if not settings.llama_cpp_binary:
            raise RuntimeError(
                "LLAMA_CPP_BINARY is not configured."
            )

        if not settings.llama_cpp_model:
            raise RuntimeError(
                "LLAMA_CPP_MODEL is not configured."
            )

        self.binary = (
            settings.llama_cpp_binary
        )
        self.model = (
            settings.llama_cpp_model
        )
        self.temperature = (
            settings.temperature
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
                "llama.cpp provider currently "
                "supports text input only."
            )

        command = [
            self.binary,
            "-m",
            self.model,
            "-p",
            prompt,
            "--temp",
            str(self.temperature),
            "-n",
            str(self.max_tokens),
        ]

        process = subprocess.run(
            command,
            capture_output=True,
            text=True,
            check=False,
        )

        if process.returncode != 0:
            raise RuntimeError(
                "llama.cpp failed: "
                + process.stderr.strip()
            )

        return process.stdout.strip()
