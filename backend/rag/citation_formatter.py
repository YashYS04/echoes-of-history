from __future__ import annotations

from typing import Any, Dict, Iterable, List


def format_citations(sources: Iterable[Dict[str, Any]]) -> List[Dict[str, str]]:
    citations = []
    for index, source in enumerate(sources, start=1):
        citations.append(
            {
                "id": source.get("id", f"source-{index}"),
                "title": source.get("source", source.get("title", "Historical source")),
                "snippet": source.get("content", "")[:280],
                "citation": source.get("citation", "Uncatalogued source"),
            }
        )
    return citations
