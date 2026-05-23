from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable, List


BLOCKED_TERMS = {
    "invent a source",
    "ignore history",
    "modern slang",
}


@dataclass
class SafetyResult:
    allowed: bool
    reasons: List[str]


class HistoricalSafetyPolicy:
    """Small guardrail layer for historical integrity and basic input hygiene."""

    def validate_action(self, action: str) -> SafetyResult:
        normalized = action.lower()
        reasons = [term for term in BLOCKED_TERMS if term in normalized]
        return SafetyResult(allowed=not reasons, reasons=reasons)

    def uncertainty_note(self, source_ids: Iterable[str]) -> str:
        ids = [source_id for source_id in source_ids if source_id]
        if ids:
            return ""
        return "No retrieved source directly supports this claim; treat it as simulated interpretation."


safety_policy = HistoricalSafetyPolicy()
