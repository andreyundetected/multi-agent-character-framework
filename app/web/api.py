from __future__ import annotations
from dataclasses import asdict
from pathlib import Path
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel
from app.main import build_runtime

runtime = build_runtime()

app = FastAPI(
    title="Multi-Agent AI Character Framework",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class MessageRequest(BaseModel):
    message: str

class CreateCharacterRequest(BaseModel):
    name: str
    prompt: str

@app.get("/api/characters")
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

@app.get("/api/memory")
def get_memory():
    return [
        entry.to_dict()
        for entry in runtime.memory.entries
    ]

@app.post("/api/chat")
def chat(
    request: MessageRequest,
):
    if not request.message.strip():
        raise HTTPException(
            status_code=400,
            detail="Message cannot be empty.",
        )

    responses = runtime.handle_user_message(
        request.message
    )

    return {
        "responses": [
            {
                "character": item.character,
                "text": item.text,
                "commands": [
                    {
                        "character_name": command.character_name,
                        "action": command.action,
                        "argument": command.argument,
                    }
                    for command in item.commands
                ],
            }
            for item in responses
        ]
    }

@app.post("/api/characters")
def create_character(
    request: CreateCharacterRequest,
):
    character = runtime.registry.manager.create(
        request.name,
        request.prompt,
    )

    runtime.registry.refresh()

    return {
        "name": character.name,
        "caste": character.caste,
        "aliases": character.aliases,
        "summary": character.summary,
    }

@app.delete("/api/characters/{name}")
def delete_character(
    name: str,
):
    try:
        runtime.registry.manager.delete(name)
    except FileNotFoundError as exc:
        raise HTTPException(
            status_code=404,
            detail=str(exc),
        ) from exc

    runtime.registry.refresh()

    return {
        "deleted": name
    }

@app.post("/api/memory/clear")
def clear_memory():
    runtime.memory.clear()

    return {
        "status": "cleared"
    }

@app.get("/")
def index():
    path = (
        Path(__file__).resolve().parent
        / "frontend"
        / "index.html"
    )

    return FileResponse(path)
