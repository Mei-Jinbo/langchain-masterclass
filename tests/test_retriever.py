from final_project.study_agent.retriever import search_notes


def test_search_notes_returns_relevant_chunks() -> None:
    results = search_notes("RAG")
    assert results
    assert any("RAG" in item.content for item in results)
