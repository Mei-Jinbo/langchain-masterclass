from __future__ import annotations

import argparse
from pathlib import Path

from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from common.display import print_markdown, print_title
from common.models import get_chat_model


def split_text(text: str, chunk_size: int = 120, overlap: int = 20) -> list[str]:
    paragraphs = [paragraph.strip() for paragraph in text.split("\n\n") if paragraph.strip()]
    chunks: list[str] = []
    for paragraph in paragraphs:
        start = 0
        while start < len(paragraph):
            chunks.append(paragraph[start : start + chunk_size])
            start += chunk_size - overlap
    return chunks


def retrieve(question: str, text: str, top_k: int = 3) -> list[str]:
    chunks = split_text(text)
    query_terms = set(question.lower().split())

    def score(chunk: str) -> int:
        lower_chunk = chunk.lower()
        return sum(1 for term in query_terms if term in lower_chunk)

    return sorted(chunks, key=score, reverse=True)[:top_k]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("question", nargs="?", default="Agent 和 Chain 有什么区别？")
    parser.add_argument("--fake", action="store_true")
    args = parser.parse_args()

    print_title("06 RAG 本地知识库", "检索资料片段，再交给模型回答")
    kb_path = Path(__file__).with_name("knowledge_base.txt")
    context = "\n\n".join(retrieve(args.question, kb_path.read_text(encoding="utf-8")))

    prompt = ChatPromptTemplate.from_template(
        "你是课程问答助手。只基于资料回答问题；资料不足就说不知道。\n\n资料：\n{context}\n\n问题：{question}"
    )
    chain = prompt | get_chat_model(fake=args.fake) | StrOutputParser()
    print_markdown(chain.invoke({"context": context, "question": args.question}))


if __name__ == "__main__":
    main()
