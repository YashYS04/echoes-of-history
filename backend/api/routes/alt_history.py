from __future__ import annotations

from typing import Any, Dict

from fastapi import APIRouter
from pydantic import BaseModel, Field

from orchestration.alt_history_graph import compiled_alt_history_graph


router = APIRouter()


class ProjectionRequest(BaseModel):
    premise: str = Field(..., min_length=8, max_length=600)
    world_id: str = "roman-senate-44bce"
    horizon_ticks: int = Field(default=5, ge=1, le=20)


@router.post("/project")
async def project_alt_history(request: ProjectionRequest) -> Dict[str, Any]:
    state = {
        "premise": request.premise,
        "world_id": request.world_id,
        "horizon_ticks": request.horizon_ticks,
        "assumptions": [],
        "divergences": [],
        "stabilising_forces": [],
        "plausible_end_states": [],
        "uncertainty_notes": [],
    }
    return await compiled_alt_history_graph.ainvoke(state)
