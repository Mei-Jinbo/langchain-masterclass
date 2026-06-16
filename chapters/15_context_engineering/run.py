from __future__ import annotations

from dataclasses import dataclass

from common.display import console, print_title


@dataclass(frozen=True)
class ContextBlock:
    """进入模型上下文的一段信息。"""

    source: str
    priority: int
    content: str


def build_context(blocks: list[ContextBlock], max_chars: int) -> str:
    # 上下文预算有限时，先保留高优先级信息。
    ranked = sorted(blocks, key=lambda block: block.priority, reverse=True)
    selected: list[str] = []
    used = 0

    for block in ranked:
        text = f"[{block.source}]\n{block.content}"
        if used + len(text) > max_chars:
            continue
        selected.append(text)
        used += len(text)

    return "\n\n".join(selected)


def main() -> None:
    print_title("15 Context Engineering", "按来源和优先级组织模型上下文")

    blocks = [
        ContextBlock("system", 100, "你是 LangChain 学习助教，必须基于资料回答。"),
        ContextBlock("retrieval", 80, "RAG 是先检索资料，再基于资料生成回答。"),
        ContextBlock("history", 30, "用户上一轮说自己是零基础。"),
        ContextBlock("noise", 1, "这是一段低价值闲聊，不应该优先进入上下文。"),
    ]

    console.print(build_context(blocks, max_chars=120))


if __name__ == "__main__":
    main()
