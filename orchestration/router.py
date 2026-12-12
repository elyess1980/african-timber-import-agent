"""Supervisor routing (scaffold)."""

from __future__ import annotations

ROUTE_SCHEMA = {
    "type": "object",
    "properties": {
        "intent": {"type": "string"},
        "next_agent": {"type": "string"},
        "reason": {"type": "string"},
    },
    "required": ["intent", "next_agent", "reason"],
    "additionalProperties": False,
}

# The supervisor uses json_schema structured output (filled in Step 5).
STRUCTURED_OUTPUT_MODE = "json_schema"

import json
import os


def route(user_input: str) -> dict:
    """Route user input to a specialist. Falls back to eudr_compliance if no key."""
    from orchestration.llm import make_client, primary_model

    client = make_client()
    if client is None:
        return {"intent": "general", "next_agent": "eudr_compliance", "reason": "no api key"}
    try:
        resp = client.chat.completions.create(
            model=primary_model(),
            messages=[{"role": "system", "content": open("prompts/library/supervisor.txt").read()},
                      {"role": "user", "content": user_input}],
            response_format={"type": "json_object"},
        )
        return json.loads(resp.choices[0].message.content)
    except Exception:
        return {"intent": "general", "next_agent": "eudr_compliance", "reason": "router error"}
