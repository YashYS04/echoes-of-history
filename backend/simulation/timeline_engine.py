from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from typing import Any, Dict, List, Optional
from uuid import uuid4


@dataclass
class BranchNode:
    id: str
    name: str
    parent_id: Optional[str]
    divergence: str
    causal_explanation: str
    created_at: str
    canonical: bool = False


@dataclass
class Checkpoint:
    id: str
    branch_id: str
    world_state: Dict[str, Any]
    summary: str
    created_at: str


@dataclass
class TimelineProjection:
    assumptions: List[str]
    divergences: List[str]
    stabilising_forces: List[str]
    plausible_end_states: List[str]
    uncertainty_notes: List[str]


class TimelineEngine:
    def __init__(self):
        self.branches: Dict[str, BranchNode] = {
            "canonical": BranchNode(
                id="canonical",
                name="Canonical Baseline",
                parent_id=None,
                divergence="Historical baseline",
                causal_explanation="Events follow the commonly attested historical record unless the user intervenes.",
                created_at=datetime.utcnow().isoformat(),
                canonical=True,
            )
        }
        self.checkpoints: List[Checkpoint] = []

    def maybe_branch(self, action: str, world_state: Dict[str, Any], parent_id: str = "canonical") -> Optional[BranchNode]:
        lowered = action.lower()
        if not any(term in lowered for term in ["warn caesar", "betrayal", "assassination", "what if", "prevent"]):
            return None

        branch = BranchNode(
            id=f"branch-{uuid4()}",
            name="Warning Before the Ides",
            parent_id=parent_id,
            divergence=action,
            causal_explanation=(
                "A credible warning changes Caesar's security posture, raising senatorial anxiety while giving "
                "loyalists time to consolidate around him."
            ),
            created_at=datetime.utcnow().isoformat(),
        )
        self.branches[branch.id] = branch
        self.create_checkpoint(branch.id, world_state, "Branch created after a user intervention.")
        return branch

    def create_checkpoint(self, branch_id: str, world_state: Dict[str, Any], summary: str) -> Checkpoint:
        checkpoint = Checkpoint(
            id=f"checkpoint-{uuid4()}",
            branch_id=branch_id,
            world_state=world_state,
            summary=summary,
            created_at=datetime.utcnow().isoformat(),
        )
        self.checkpoints.append(checkpoint)
        return checkpoint

    def compare(self, left_branch: str, right_branch: str) -> Dict[str, Any]:
        left = self.branches.get(left_branch, self.branches["canonical"])
        right = self.branches.get(right_branch, self.branches["canonical"])
        return {
            "left": left.__dict__,
            "right": right.__dict__,
            "differences": [
                "Faction legitimacy shifts according to the divergence.",
                "Event probabilities are propagated from user interventions.",
                "Canonical history is labeled separately from simulated consequence.",
            ],
        }

    def project(self, premise: str, horizon_ticks: int = 5) -> TimelineProjection:
        return TimelineProjection(
            assumptions=[
                premise,
                "Major institutions resist rapid change unless coercion or legitimacy shifts sharply.",
                "Known historical constraints are preserved unless explicitly altered.",
            ],
            divergences=[
                "Elite coalitions reorganize around perceived security and legitimacy.",
                "Public unrest changes as rumors spread through courts, markets, and religious institutions.",
            ],
            stabilising_forces=[
                "Administrative inertia",
                "Patronage networks",
                "Religious and legal norms",
            ],
            plausible_end_states=[
                "A negotiated settlement that delays open conflict.",
                "A hardening factional split that accelerates crisis.",
                "A symbolic compromise that changes rhetoric more than institutions.",
            ],
            uncertainty_notes=[
                f"Projection covers {horizon_ticks} ticks and is a simulated branch, not canonical history.",
                "Confidence improves when more retrieved sources are available for this world.",
            ],
        )


timeline_engine = TimelineEngine()
