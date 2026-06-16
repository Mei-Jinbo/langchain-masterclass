from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class SearchResult:
    # content 是被检索到的文本片段，score 是关键词匹配分数。
    # frozen=True 让结果对象不可变，避免后续流程意外改写检索结果。
    content: str
    score: int


def load_course_notes() -> str:
    # Path(__file__) 从当前 Python 文件定位到项目数据目录。
    # 这样无论从哪里运行 CLI，都能找到 course_notes.md。
    data_path = Path(__file__).resolve().parents[1] / "data" / "course_notes.md"
    return data_path.read_text(encoding="utf-8")


def split_plain_text(text: str, chunk_size: int = 300, overlap: int = 40) -> list[str]:
    # 最终项目仍使用轻量切分器，便于读者理解 RAG 的核心流程。
    # 生产系统可把这里替换成 LangChain text splitters 或向量库索引流程。
    blocks = [block.strip() for block in text.split("\n\n") if block.strip()]
    chunks: list[str] = []
    for block in blocks:
        start = 0
        while start < len(block):
            chunks.append(block[start : start + chunk_size].strip())

            # overlap 让相邻片段共享少量上下文，减少语义被硬切断的问题。
            start += chunk_size - overlap
    return [chunk for chunk in chunks if chunk]


def split_notes(markdown: str) -> list[str]:
    # 单独保留这个函数，是为了给后续替换 Markdown 专用切分器留接口。
    return split_plain_text(markdown)


def search_notes(query: str, top_k: int = 3) -> list[SearchResult]:
    # 读取、切分、打分、排序组成了一个最小 Retriever。
    chunks = split_notes(load_course_notes())

    # 同时处理中文逗号和问号，让中文问题的关键词切分稍微稳一点。
    terms = {term.strip().lower() for term in query.replace("，", " ").replace("？", " ").split()}

    def score(chunk: str) -> int:
        # 关键词命中越多，片段越可能相关。
        # 这不是最强检索算法，但非常适合教学阶段理解流程。
        lower_chunk = chunk.lower()
        return sum(1 for term in terms if term and term in lower_chunk)

    results = [SearchResult(content=chunk, score=score(chunk)) for chunk in chunks]
    ranked = sorted(results, key=lambda item: item.score, reverse=True)
    return ranked[:top_k]
