from __future__ import annotations

from dataclasses import dataclass, replace


@dataclass(frozen=True)
class ReliabilityBudget:
    """一次 Agent 请求的工具次数和成本预算。"""

    max_tool_calls: int = 6
    used_tool_calls: int = 0
    max_cost_cents: int = 10
    used_cost_cents: int = 0


def can_call_tool(budget: ReliabilityBudget) -> bool:
    return (
        budget.used_tool_calls < budget.max_tool_calls
        and budget.used_cost_cents < budget.max_cost_cents
    )


def record_tool_call(budget: ReliabilityBudget, cost_cents: int = 1) -> ReliabilityBudget:
    return replace(
        budget,
        used_tool_calls=budget.used_tool_calls + 1,
        used_cost_cents=budget.used_cost_cents + cost_cents,
    )
