from __future__ import annotations

from typing import Iterable


class MemorySummariser:
    def summarize(self, turns: Iterable[str], limit: int = 420) -> str:
        text = " ".join(turn.strip() for turn in turns if turn.strip())
        if len(text) <= limit:
            return text
        return text[: limit - 3].rstrip() + "..."


memory_summariser = MemorySummariser()
