from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class ProposedAction:
    """需要人工确认的外部动作。"""

    name: str
    target: Path
    content: str
    risk: str = "medium"


def requires_approval(action: ProposedAction) -> bool:
    # 写文件是中风险动作：通常可允许，但应该先让用户确认内容和路径。
    return action.risk in {"medium", "high"} or action.name in {"save_plan", "delete_data"}


def save_plan(action: ProposedAction, approve: bool) -> str:
    if requires_approval(action) and not approve:
        return (
            "需要人工确认：当前只生成预览，未写入文件。"
            f"目标路径：{action.target}"
        )

    action.target.write_text(action.content, encoding="utf-8")
    return f"已保存学习计划：{action.target}"
