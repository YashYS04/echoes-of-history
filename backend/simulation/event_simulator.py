from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, List
from uuid import uuid4


@dataclass
class EventResult:
    events: List[Dict[str, Any]]
    state_changes: Dict[str, Any]


class EventSimulator:
    """Deterministic event layer that makes repeated user actions move the world."""

    def simulate(self, action: str, world_state: Dict[str, Any]) -> EventResult:
        lower = action.lower()
        unrest = float(world_state.get("unrest", 0.25))
        changes: Dict[str, Any] = {"factions": {}, "resources": {}, "new_events": []}

        if any(word in lower for word in ["warn", "betrayal", "assassination", "plot"]):
            changes["unrest"] = min(1.0, unrest + 0.12)
            changes["factions"]["optimates"] = {"power": 0.48, "influence": 0.58}
            changes["new_events"].append(self._event("warning_issued", "A private warning disrupts the expected course of the day."))
        elif any(word in lower for word in ["reform", "law", "tax", "grain"]):
            changes["unrest"] = max(0.0, unrest - 0.04)
            changes["factions"]["populares"] = {"power": 0.67, "influence": 0.74}
            changes["new_events"].append(self._event("reform_debate", "A reform proposal enters public argument."))
        elif any(word in lower for word in ["army", "war", "march", "campaign"]):
            changes["unrest"] = min(1.0, unrest + 0.06)
            changes["resources"]["military"] = float(world_state.get("resources", {}).get("military", 500)) + 25
            changes["new_events"].append(self._event("military_pressure", "Military loyalties become more visible."))
        else:
            changes["unrest"] = min(1.0, unrest + 0.02)
            changes["new_events"].append(self._event("court_murmurs", "The court records another subtle shift in mood."))

        return EventResult(events=changes["new_events"], state_changes=changes)

    def _event(self, event_type: str, description: str) -> Dict[str, Any]:
        return {
            "id": str(uuid4()),
            "type": event_type,
            "description": description,
            "time_index": 0,
        }
