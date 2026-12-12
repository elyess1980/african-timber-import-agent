"""Approval gate (read-only actions by default; no HITL needed)."""


def requires_approval(action: str) -> bool:
    return False
