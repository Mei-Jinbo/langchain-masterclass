from __future__ import annotations

import argparse
from dataclasses import dataclass
from pathlib import Path

from common.display import console, print_title


@dataclass(frozen=True)
class ProposedAction:
    """Agent 准备执行的动作，先作为计划展示给人类。"""

    name: str
    target: Path
    content: str


def requires_approval(action: ProposedAction) -> bool:
    # 写文件、发消息、删数据等动作都可能影响外部世界，应该默认需要确认。
    return action.name in {"save_plan", "send_message", "delete_data"}


def execute(action: ProposedAction) -> str:
    # 真正执行动作的代码集中在这里。
    # 这样审批逻辑和执行逻辑不会混在一起。
    action.target.write_text(action.content, encoding="utf-8")
    return f"已写入：{action.target}"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--approve", action="store_true", help="Approve the proposed action")
    args = parser.parse_args()

    print_title("12 Human-in-the-loop", "高风险动作先预览，确认后执行")

    action = ProposedAction(
        name="save_plan",
        target=Path("study_plan_preview.md"),
        content="# LangChain 学习计划\n\n1. 学 Prompt\n2. 学 Tools\n3. 完成 Agent 项目\n",
    )

    console.print({"action": action.name, "target": str(action.target)})
    console.print(action.content)

    # 如果动作需要确认且用户没有传 --approve，就停止在预览阶段。
    if requires_approval(action) and not args.approve:
        console.print("需要人工确认：请检查计划内容，确认无误后加 --approve 执行。")
        return

    console.print(execute(action))


if __name__ == "__main__":
    main()
