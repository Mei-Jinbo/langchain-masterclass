from __future__ import annotations

import argparse
from dataclasses import dataclass

from common.display import console, print_title


@dataclass(frozen=True)
class HandoffPacket:
    """多个 Agent 之间传递的结构化交接包。"""

    target_agent: str
    goal: str
    completed: tuple[str, ...]
    next_action: str


def choose_agent(request: str) -> str:
    lowered = request.lower()
    if any(word in lowered for word in ["检查", "review", "合理"]):
        return "reviewer"
    if any(word in lowered for word in ["计划", "plan"]):
        return "planner"
    return "tutor"


def build_handoff(request: str) -> HandoffPacket:
    target = choose_agent(request)
    return HandoffPacket(
        target_agent=target,
        goal=request,
        completed=("理解用户请求",),
        next_action=f"请 {target} 基于目标给出下一步处理。",
    )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("request", nargs="?", default="帮我检查学习计划是否合理")
    args = parser.parse_args()

    print_title("18 Multi-Agent Handoff", "职责拆分 + 结构化交接")
    console.print(build_handoff(args.request))


if __name__ == "__main__":
    main()
