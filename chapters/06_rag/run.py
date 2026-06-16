from __future__ import annotations

import argparse
from pathlib import Path

from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from common.display import print_markdown, print_title
from common.models import get_chat_model


def split_text(text: str, chunk_size: int = 120, overlap: int = 20) -> list[str]:
    # 为了让初学者少装依赖，本章使用一个轻量切分器。
    # 思路是：先按空行分段，再把过长段落切成固定长度的小片段。
    paragraphs = [paragraph.strip() for paragraph in text.split("\n\n") if paragraph.strip()]
    chunks: list[str] = []
    for paragraph in paragraphs:
        start = 0
        while start < len(paragraph):
            chunks.append(paragraph[start : start + chunk_size])

            # overlap 保留一点重叠文本，降低关键信息刚好被切断的概率。
            start += chunk_size - overlap
    return chunks


def retrieve(question: str, text: str, top_k: int = 3) -> list[str]:
    # 真实 RAG 常用向量检索；这里先用关键词打分讲清楚“检索”这一步。
    chunks = split_text(text)
    query_terms = set(question.lower().split())

    def score(chunk: str) -> int:
        # 简单统计问题词出现在片段中的次数。
        # 分数越高，说明片段越可能和问题相关。
        lower_chunk = chunk.lower()
        return sum(1 for term in query_terms if term in lower_chunk)

    # 取分数最高的 top_k 个片段，作为模型回答时的资料上下文。
    return sorted(chunks, key=score, reverse=True)[:top_k]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("question", nargs="?", default="Agent 和 Chain 有什么区别？")
    parser.add_argument("--fake", action="store_true")
    args = parser.parse_args()

    print_title("06 RAG 本地知识库", "检索资料片段，再交给模型回答")

    # 知识库和代码放在同一目录，方便读者直接打开和修改。
    kb_path = Path(__file__).with_name("knowledge_base.txt")
    context = "\n\n".join(retrieve(args.question, kb_path.read_text(encoding="utf-8")))

    # Prompt 明确要求“只基于资料回答”，这是 RAG 减少幻觉的重要约束。
    prompt = ChatPromptTemplate.from_template(
        "你是课程问答助手。只基于资料回答问题；资料不足就说不知道。\n\n资料：\n{context}\n\n问题：{question}"
    )

    # RAG 的生成阶段仍然可以看成一条普通 LCEL 链。
    chain = prompt | get_chat_model(fake=args.fake) | StrOutputParser()
    print_markdown(chain.invoke({"context": context, "question": args.question}))


if __name__ == "__main__":
    main()
