"""Auth middleware (scaffold)."""

import hmac
import os
from typing import Optional


def verify_api_key(provided: Optional[str], allowed: list[str]) -> bool:
    if not provided or not allowed:
        return False
    return any(hmac.compare_digest(provided, k) for k in allowed)


def get_user_keys() -> list[str]:
    raw = os.getenv("API_KEYS", "")
    return [k for k in raw.split(",") if k.strip()]


def get_reviewer_keys() -> list[str]:
    raw = os.getenv("REVIEWER_API_KEYS", "")
    return [k for k in raw.split(",") if k.strip()]
