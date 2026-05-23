from __future__ import annotations

from typing import Any, Dict, List, TypedDict

from langgraph.graph import END, StateGraph

from simulation.timeline_engine import timeline_engine


class AltHistoryState(TypedDict):
    premise: str
    world_id: str
    horizon_ticks: int
    assumptions: List[str]
    divergences: List[str]
    stabilising_forces: List[str]
    plausible_end_states: List[str]
    uncertainty_notes: List[str]


async def project_counterfactual(state: AltHistoryState) -> AltHistoryState:
    projection = timeline_engine.project(state["premise"], state.get("horizon_ticks", 5))
    state["assumptions"] = projection.assumptions
    state["divergences"] = projection.divergences
    state["stabilising_forces"] = projection.stabilising_forces
    state["plausible_end_states"] = projection.plausible_end_states
    state["uncertainty_notes"] = projection.uncertainty_notes
    return state


alt_history_graph = StateGraph(AltHistoryState)
alt_history_graph.add_node("project_counterfactual", project_counterfactual)
alt_history_graph.set_entry_point("project_counterfactual")
alt_history_graph.add_edge("project_counterfactual", END)
compiled_alt_history_graph = alt_history_graph.compile()
