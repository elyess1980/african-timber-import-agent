"""FastAPI application (scaffold)."""

from fastapi import FastAPI

from api.schemas.request_models import HealthResponse

app = FastAPI(title="african-timber-import-agent")


@app.get("/health", response_model=HealthResponse)
def health() -> HealthResponse:
    return HealthResponse(status="ok")
