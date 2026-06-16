from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class ContextBlock:
    """可进入 Agent Prompt 的上下文片段。"""

    source: str
    priority: int
    content: str


def build_context(blocks: list[ContextBlock], max_chars: int = 1200) -> str:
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
