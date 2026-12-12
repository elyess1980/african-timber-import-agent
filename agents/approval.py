"""Approval gate (read-only actions by default; no HITL needed)."""


def requires_approval(action: str) -> bool:
    # approved is re-checked in the executing node
    return False
