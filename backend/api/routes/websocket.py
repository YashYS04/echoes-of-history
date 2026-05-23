from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from typing import Dict, List
import json
from orchestration.simulation_graph import compiled_simulation_graph

router = APIRouter()

class ConnectionManager:
    def __init__(self):
        self.active_connections: Dict[str, WebSocket] = {}

    async def connect(self, websocket: WebSocket, client_id: str):
        await websocket.accept()
        self.active_connections[client_id] = websocket

    def disconnect(self, client_id: str):
        if client_id in self.active_connections:
            del self.active_connections[client_id]

    async def send_personal_message(self, message: str, client_id: str):
        if client_id in self.active_connections:
            await self.active_connections[client_id].send_text(message)

manager = ConnectionManager()

@router.websocket("/simulation/{world_instance_id}")
async def simulation_websocket(websocket: WebSocket, world_instance_id: str):
    client_id = f"sim_{world_instance_id}"
    await manager.connect(websocket, client_id)
    
    try:
        while True:
            data = await websocket.receive_text()
            message = json.loads(data)
            
            if message["type"] == "user_action":
                # Process user action through simulation graph
                initial_state = {
                    "user_action": message["action"],
                    "context": message.get("context", {}),
                    "world_state": message.get("world_state") or {},
                    "character_states": message.get("character_states") or {},
                    "retrieved_memories": [],
                    "retrieved_sources": [],
                    "simulation_output": {},
                    "narration": "",
                    "dialogue_responses": {},
                    "citations": [],
                    "timeline_branch": {}
                }
                
                # Run the graph
                result = await compiled_simulation_graph.ainvoke(initial_state)
                
                # Stream results back
                await websocket.send_json({
                    "type": "narration_update",
                    "content": result["narration"]
                })
                
                for char_id, response in result["dialogue_responses"].items():
                    await websocket.send_json({
                        "type": "character_response",
                        "character_id": char_id,
                        "content": response
                    })
                
                await websocket.send_json({
                    "type": "world_state_patch",
                    "state": result["world_state"]
                })

                if result.get("timeline_branch"):
                    await websocket.send_json({
                        "type": "timeline_branch_created",
                        "branch": result["timeline_branch"]
                    })

                if result.get("citations"):
                    await websocket.send_json({
                        "type": "sources_update",
                        "sources": result["citations"]
                    })
                
                await websocket.send_json({
                    "type": "simulation_complete"
                })
                
    except WebSocketDisconnect:
        manager.disconnect(client_id)
