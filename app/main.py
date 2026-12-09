from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse


app = FastAPI(docs_url=None, redoc_url=None, openapi_url=None)
PAGE_PATH = Path(__file__).parent / "templates" / "index.html"


@app.get("/", response_class=FileResponse)
def home():
    # Serve the placeholder page from the app's templates folder.
    return FileResponse(PAGE_PATH, media_type="text/html")
