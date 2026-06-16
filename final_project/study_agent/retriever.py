from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class SearchResult:
    content: str
    score: int


def load_course_notes() -> str:
    data_path = Path(__file__).resolve().parents[1] / "data" / "course_notes.md"
    return data_path.read_text(encoding="utf-8")


def split_plain_text(text: str, chunk_size: int = 300, overlap: int = 40) -> list[str]:
    blocks = [block.strip() for block in text.split("\n\n") if block.strip()]
    chunks: list[str] = []
    for block in blocks:
        start = 0
        while start < len(block):
            chunks.append(block[start : start + chunk_size].strip())
            start += chunk_size - overlap
    return [chunk for chunk in chunks if chunk]


def split_notes(markdown: str) -> list[str]:
    return split_plain_text(markdown)


def search_notes(query: str, top_k: int = 3) -> list[SearchResult]:
    chunks = split_notes(load_course_notes())
    terms = {term.strip().lower() for term in query.replace("，", " ").replace("？", " ").split()}

    def score(chunk: str) -> int:
        lower_chunk = chunk.lower()
        return sum(1 for term in terms if term and term in lower_chunk)

    results = [SearchResult(content=chunk, score=score(chunk)) for chunk in chunks]
    ranked = sorted(results, key=lambda item: item.score, reverse=True)
    return ranked[:top_k]
