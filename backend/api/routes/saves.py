from __future__ import annotations

from datetime import datetime
from typing import Any, Dict, List
from uuid import uuid4

from fastapi import APIRouter
from pydantic import BaseModel, Field


router = APIRouter()

SAVES: Dict[str, Dict[str, Any]] = {}


class SaveSimulationRequest(BaseModel):
    user_id: str = "demo-user"
    world_instance_id: str
    world_name: str
    summary: str = Field(default="", max_length=500)
    state: Dict[str, Any] = Field(default_factory=dict)


@router.get("/")
async def list_saves(user_id: str = "demo-user") -> Dict[str, List[Dict[str, Any]]]:
    saves = [save for save in SAVES.values() if save["user_id"] == user_id]
    if saves:
        return {"saves": saves}

    return {
        "saves": [
            {
                "id": "demo-save-rome",
                "user_id": user_id,
                "world_instance_id": "demo-roman-senate-44bce",
                "world_name": "Roman Senate (44 BCE)",
                "summary": "Caesar's reform debate has raised senatorial tension.",
                "last_active": datetime.utcnow().isoformat(),
            }
        ]
    }


@router.post("/")
async def create_save(request: SaveSimulationRequest) -> Dict[str, Any]:
    save = {
        "id": f"save-{uuid4()}",
        "last_active": datetime.utcnow().isoformat(),
        **request.model_dump(),
    }
    SAVES[save["id"]] = save
    return save
