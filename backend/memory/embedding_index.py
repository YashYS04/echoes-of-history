from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from typing import Dict, Iterable, List, Optional
from uuid import uuid4


@dataclass
class MemoryRecord:
    id: str
    text: str
    metadata: Dict[str, str]
    importance: float
    created_at: str


class InMemoryEmbeddingIndex:
    """Hybrid keyword/metadata index used locally; replace with Chroma or pgvector in production."""

    def __init__(self):
        self.records: List[MemoryRecord] = []

    def add(self, text: str, metadata: Optional[Dict[str, str]] = None, importance: float = 0.5) -> MemoryRecord:
        record = MemoryRecord(
            id=str(uuid4()),
            text=text,
            metadata=metadata or {},
            importance=importance,
            created_at=datetime.utcnow().isoformat(),
        )
        self.records.append(record)
        return record

    def search(self, query: str, top_k: int = 5, metadata: Optional[Dict[str, str]] = None) -> List[MemoryRecord]:
        terms = {term.lower() for term in query.split() if len(term) > 2}
        filters = metadata or {}

        def score(record: MemoryRecord) -> float:
            if any(record.metadata.get(key) != value for key, value in filters.items()):
                return -1
            text_terms = set(record.text.lower().split())
            return len(terms & text_terms) + record.importance

        ranked = sorted(((score(record), record) for record in self.records), key=lambda pair: pair[0], reverse=True)
        return [record for value, record in ranked if value >= 0][:top_k]


embedding_index = InMemoryEmbeddingIndex()
