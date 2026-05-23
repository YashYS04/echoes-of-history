from typing import Dict, Any, List
from pydantic import BaseModel

class WorldState(BaseModel):
    factions: Dict[str, Dict[str, Any]]  # faction_id: {power, influence, leader, etc.}
    resources: Dict[str, float]  # resource_type: amount
    laws: List[str]
    unrest: float  # 0-1 scale
    alliances: Dict[str, List[str]]  # faction_id: list of allied factions
    current_events: List[Dict[str, Any]]
    locations: Dict[str, str]  # location_id: description
    era: str
    timeline_branch: str

class WorldStateManager:
    def __init__(self):
        self.state = WorldState(
            factions={},
            resources={},
            laws=[],
            unrest=0.0,
            alliances={},
            current_events=[],
            locations={},
            era="",
            timeline_branch="canonical"
        )

    def load_state(self, world_instance_id: str) -> WorldState:
        """Load world state from database"""
        # Implementation would query Supabase
        return self.state

    def update_state(self, current_state: Dict[str, Any], changes: Dict[str, Any]) -> Dict[str, Any]:
        """Apply state changes from simulation"""
        updated = current_state.copy()
        updated.setdefault("factions", {})
        updated.setdefault("resources", {})
        updated.setdefault("alliances", {})
        updated.setdefault("current_events", [])
        
        # Update factions
        if "factions" in changes:
            for faction_id, faction_changes in changes["factions"].items():
                if faction_id not in updated["factions"]:
                    updated["factions"][faction_id] = {}
                updated["factions"][faction_id].update(faction_changes)
        
        # Update resources
        if "resources" in changes:
            updated["resources"].update(changes["resources"])
        
        # Update unrest
        if "unrest" in changes:
            updated["unrest"] = min(1.0, max(0.0, changes["unrest"]))
        
        # Update alliances
        if "alliances" in changes:
            updated["alliances"].update(changes["alliances"])
        
        # Add events
        if "new_events" in changes:
            updated["current_events"].extend(changes["new_events"])
        
        return updated

    def get_state_summary(self) -> Dict[str, Any]:
        """Get summary for UI display"""
        return {
            "unrest_level": self.state.unrest,
            "active_factions": len(self.state.factions),
            "total_resources": sum(self.state.resources.values()),
            "current_events_count": len(self.state.current_events),
            "era": self.state.era
        }
