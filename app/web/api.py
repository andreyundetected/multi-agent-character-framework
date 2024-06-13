from fastapi.responses import FileResponse
from pathlib import Path



def index():
    path = (
        Path(__file__).resolve().parent
        / "frontend"
        / "index.html"
    )

    return FileResponse(path)
