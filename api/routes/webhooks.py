"""Webhook route (scaffold)."""

import hmac
import hashlib

from fastapi import APIRouter, HTTPException, Request

router = APIRouter()


def verify_body(secret: str, body: bytes, signature: str) -> bool:
    expected = hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()
    return hmac.compare_digest(expected, signature)


@router.post("/webhook")
async def webhook(request: Request) -> dict:
    return {"status": "ok"}
