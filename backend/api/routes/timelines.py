from __future__ import annotations

from fastapi import APIRouter
from pydantic import BaseModel
from typing import Any, Dict, List

from simulation.timeline_engine import timeline_engine


router = APIRouter()


class CompareRequest(BaseModel):
    left_branch_id: str = "canonical"
    right_branch_id: str = "canonical"


@router.get("/branches")
async def list_branches() -> Dict[str, List[Dict[str, Any]]]:
    return {"branches": [branch.__dict__ for branch in timeline_engine.branches.values()]}


@router.get("/checkpoints")
async def list_checkpoints() -> Dict[str, List[Dict[str, Any]]]:
    return {"checkpoints": [checkpoint.__dict__ for checkpoint in timeline_engine.checkpoints]}


@router.post("/compare")
async def compare_branches(request: CompareRequest) -> Dict[str, Any]:
    return timeline_engine.compare(request.left_branch_id, request.right_branch_id)
