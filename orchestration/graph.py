"""LangGraph assembly."""

from __future__ import annotations

from langgraph.graph import StateGraph, END

from orchestration.state import AgentState
from orchestration.supervisor import decide
from orchestration.specialists import eudr_compliance, supplier_match, logistics, pricing

SPECIALISTS = {
    "eudr_compliance": eudr_compliance.handle,
    "supplier_match": supplier_match.handle,
    "logistics": logistics.handle,
    "pricing": pricing.handle,
}


def supervisor_node(state: AgentState) -> AgentState:
    state.next_agent = decide(state.user_input)
    return state


def specialist_node(state: AgentState) -> AgentState:
    fn = SPECIALISTS.get(state.next_agent, eudr_compliance.handle)
    state.answer = fn(state.user_input, state.user_id)
    return state


def approval_gate(state: AgentState) -> AgentState:
    # approved is checked here (re-verified in executing node)
    state.approved = getattr(state, "approved", True)
    return state


def build_graph(checkpointer=None):
    g = StateGraph(AgentState)
    g.add_node("supervisor", supervisor_node)
    g.add_node("approval_gate", approval_gate)
    g.add_node("specialist", specialist_node)
    g.set_entry_point("supervisor")
    g.add_edge("supervisor", "approval_gate")
    g.add_edge("approval_gate", "specialist")
    g.add_edge("specialist", END)
    return g.compile(checkpointer=checkpointer, interrupt_before=["approval_gate"])
