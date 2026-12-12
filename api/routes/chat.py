"""Chat route (scaffold)."""

from fastapi import APIRouter

router = APIRouter()


@router.post("/chat")
def chat() -> dict:
    return {"answer": "not implemented"}
