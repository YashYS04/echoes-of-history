from __future__ import annotations

from typing import Any, Dict, Optional

from fastapi import APIRouter
from pydantic import BaseModel, Field

from orchestration.debate_graph import compiled_debate_graph


router = APIRouter()


class DebateRequest(BaseModel):
    topic: str = Field(..., min_length=4, max_length=300)
    world_id: str = "roman-senate-44bce"
    round_count: int = Field(default=5, ge=1, le=8)
    custom_names: Optional[Dict[str, str]] = None


@router.post("/run")
async def run_debate(request: DebateRequest) -> Dict[str, Any]:
    state = {
        "topic": request.topic,
        "world_id": request.world_id,
        "round_count": request.round_count,
        "custom_names": request.custom_names or {},
        "transcript": [],
        "relationship_updates": {},
    }
    return await compiled_debate_graph.ainvoke(state)
