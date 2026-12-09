from pathlib import Path
import sqlite3

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import FileResponse, JSONResponse
from pydantic import BaseModel, StrictStr

from app import database, gemini
from app.errors import EmptyInputError, UnsupportedError, normalize_error


app = FastAPI(docs_url=None, redoc_url=None, openapi_url=None)
PAGE_PATH = Path(__file__).parent / "templates" / "index.html"


class FixRequest(BaseModel):
    error: StrictStr


@app.exception_handler(RequestValidationError)
async def invalid_request(request: Request, exc: RequestValidationError):
    # Use the design's message for malformed JSON and invalid field types.
    return JSONResponse(
        status_code=400,
        content={
            "code": "invalid_request",
            "message": "Paste one setup error as text and try again.",
        },
    )


@app.get("/", response_class=FileResponse)
def home():
    # Serve the placeholder page from the app's templates folder.
    return FileResponse(PAGE_PATH, media_type="text/html")


@app.post("/api/fix")
def fix_error(body: FixRequest):
    # Reuse a saved answer, or generate and save a complete fix on a miss.
    try:
        error = normalize_error(body.error)
    except (EmptyInputError, UnsupportedError) as exc:
        status = 400 if isinstance(exc, EmptyInputError) else 422
        return JSONResponse(status_code=status, content={"code": exc.code, "message": str(exc)})

    try:
        saved_fix = database.read_fix(error.lookup_key)
        if saved_fix is not None:
            return saved_fix
        fix = gemini.generate_fix(error.case_id, error.detail)
        return database.save_fix(error.lookup_key, fix)
    except gemini.GeminiUnavailable as exc:
        return JSONResponse(
            status_code=503, content={"code": "gemini_unavailable", "message": str(exc)}
        )
    except (sqlite3.Error, OSError):
        return JSONResponse(
            status_code=503,
            content={
                "code": "database_unavailable",
                "message": "We could not access saved fixes right now. Please try again in a moment.",
            },
        )
