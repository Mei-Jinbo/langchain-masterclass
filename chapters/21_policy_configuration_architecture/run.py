from __future__ import annotations

import argparse
from dataclasses import dataclass

from common.display import console, print_title


@dataclass(frozen=True)
class AgentPolicy:
    """集中管理 Agent 的执行策略。"""

    environment: str
    auto_tools: tuple[str, ...]
    approval_tools: tuple[str, ...]
    context_budget: int


def default_policy(environment: str) -> AgentPolicy:
    if environment == "production":
        return AgentPolicy(
            environment=environment,
            auto_tools=("search_course_notes", "estimate_study_time"),
            approval_tools=("save_plan", "send_message", "delete_data"),
            context_budget=2000,
        )
    return AgentPolicy(
        environment=environment,
        auto_tools=("search_course_notes", "estimate_study_time", "generate_practice"),
        approval_tools=("save_plan", "delete_data"),
        context_budget=4000,
    )


def decide_tool_execution(policy: AgentPolicy, tool_name: str) -> str:
    if tool_name in policy.auto_tools:
        return "allow"
    if tool_name in policy.approval_tools:
        return "approval_required"
    return "deny"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--env", default="local")
    parser.add_argument("--tool", default="save_plan")
    args = parser.parse_args()

    print_title("21 策略与配置架构", "把规则从 Prompt 中抽离出来")
    policy = default_policy(args.env)
    console.print(policy)
    console.print({"tool": args.tool, "decision": decide_tool_execution(policy, args.tool)})


if __name__ == "__main__":
    main()
