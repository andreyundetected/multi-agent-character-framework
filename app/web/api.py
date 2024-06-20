from app.main import build_runtime
from fastapi.responses import FileResponse
from pathlib import Path



def index():
    path = (
        Path(__file__).resolve().parent
        / "frontend"
        / "index.html"
    )

    return FileResponse(path)


runtime = build_runtime()


def get_characters():
    return [
        {
            "name": character.name,
            "caste": character.caste,
            "aliases": character.aliases,
            "summary": character.summary,
            "enabled": character.enabled,
        }
        for character in runtime.registry.all()
    ]
