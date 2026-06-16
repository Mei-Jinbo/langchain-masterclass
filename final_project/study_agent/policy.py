from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class AgentPolicy:
    """集中管理最终项目的执行策略。"""

    environment: str = "local"
    auto_tools: tuple[str, ...] = ("search_course_notes", "estimate_study_time", "generate_practice")
    approval_tools: tuple[str, ...] = ("save_plan", "delete_data")
    context_budget: int = 4000
    max_tool_calls: int = 6


def policy_for_environment(environment: str) -> AgentPolicy:
    if environment == "production":
        return AgentPolicy(
            environment="production",
            auto_tools=("search_course_notes", "estimate_study_time"),
            approval_tools=("generate_practice", "save_plan", "delete_data"),
            context_budget=2000,
            max_tool_calls=4,
        )
    return AgentPolicy(environment=environment)


def decide_tool_execution(policy: AgentPolicy, tool_name: str) -> str:
    if tool_name in policy.auto_tools:
        return "allow"
    if tool_name in policy.approval_tools:
        return "approval_required"
    return "deny"
