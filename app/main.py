from fastapi import FastAPI, HTTPException

from app.config import get_settings
from app.db import check_db

app = FastAPI(
    title="Prawo RAG",
    description="Asystent do polskich ustaw z cytowaniem źródeł. Narzędzie informacyjne, "
    "nie porada prawna.",
    version="0.1.0",
)


@app.get("/health")
def health() -> dict[str, str]:
    """Liveness – aplikacja działa."""
    return {"status": "ok"}


@app.get("/health/db")
def health_db() -> dict[str, str]:
    """Readiness – aplikacja widzi bazę danych."""
    if not check_db(get_settings().database_url):
        raise HTTPException(status_code=503, detail="database unavailable")
    return {"status": "ok"}
