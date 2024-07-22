from __future__ import annotations
import base64
from pathlib import Path

def image_to_data_url(
    image_path: str,
) -> str:
    path = Path(image_path)

    if not path.exists():
        raise FileNotFoundError(
            f"Image not found: {image_path}"
        )

    mime = {
        ".jpg": "image/jpeg",
        ".jpeg": "image/jpeg",
        ".png": "image/png",
        ".webp": "image/webp",
    }.get(
        path.suffix.casefold(),
    )

    if mime is None:
        raise ValueError(
            "Unsupported image format."
        )

    encoded = base64.b64encode(
        path.read_bytes()
    ).decode("ascii")

    return (
        f"data:{mime};base64,{encoded}"
    )
