from __future__ import annotations

from typing import Any, Dict, List
from uuid import uuid4

from memory.embedding_index import embedding_index


class RAGIngestionPipeline:
    def ingest_document(self, title: str, content: str, metadata: Dict[str, Any] | None = None) -> List[str]:
        ids: List[str] = []
        words = content.split()
        for index in range(0, len(words), 120):
            chunk = " ".join(words[index : index + 120])
            record = embedding_index.add(
                chunk,
                metadata={
                    "title": title,
                    "chunk_index": str(index // 120),
                    **{key: str(value) for key, value in (metadata or {}).items()},
                },
                importance=0.7,
            )
            ids.append(record.id)
        return ids or [str(uuid4())]


rag_ingestion_pipeline = RAGIngestionPipeline()
