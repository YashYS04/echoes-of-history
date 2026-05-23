from memory.embedding_index import InMemoryEmbeddingIndex


def test_memory_search_uses_keywords_and_metadata():
    index = InMemoryEmbeddingIndex()
    index.add("Caesar discussed reform and senatorial distrust", {"world_id": "rome"}, 0.8)
    index.add("Akbar discussed court tolerance", {"world_id": "mughal"}, 0.8)

    results = index.search("Caesar reform", metadata={"world_id": "rome"})

    assert len(results) == 1
    assert "Caesar" in results[0].text
