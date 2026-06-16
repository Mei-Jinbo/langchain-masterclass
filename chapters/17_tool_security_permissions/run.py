from __future__ import annotations

import argparse
from dataclasses import dataclass

from common.display import console, print_title


@dataclass(frozen=True)
class ToolPolicy:
    """描述一个工具是否允许自动执行。"""

    name: str
    risk: str
    requires_approval: bool


POLICIES = {
    "search_course_notes": ToolPolicy("search_course_notes", "low", False),
    "save_plan": ToolPolicy("save_plan", "medium", True),
    "delete_data": ToolPolicy("delete_data", "high", True),
}


def check_permission(tool_name: str) -> str:
    policy = POLICIES.get(tool_name)
    if policy is None:
        return f"拒绝：工具 {tool_name} 不在 allowlist 中。"
    if policy.requires_approval:
        return f"需要审批：{tool_name} 是 {policy.risk} 风险工具。"
    return f"允许执行：{tool_name} 是 {policy.risk} 风险工具。"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("tool_name", nargs="?", default="save_plan")
    args = parser.parse_args()

    print_title("17 Tool Security", "allowlist + 风险等级 + 审批")
    console.print(check_permission(args.tool_name))


if __name__ == "__main__":
    main()
