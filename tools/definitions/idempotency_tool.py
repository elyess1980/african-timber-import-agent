"""Idempotency helper."""

from __future__ import annotations

_seen: set[str] = set()


def is_duplicate(key: str) -> bool:
    if key in _seen:
        return True
    _seen.add(key)
    return False
