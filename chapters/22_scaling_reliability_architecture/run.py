from __future__ import annotations

from dataclasses import dataclass, replace

from common.display import console, print_title


@dataclass(frozen=True)
class ReliabilityBudget:
    """一次 Agent 请求的可靠性预算。"""

    max_tool_calls: int
    used_tool_calls: int = 0
    max_cost_cents: int = 5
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


def main() -> None:
    print_title("22 伸缩与可靠性架构", "工具次数、成本预算和降级边界")

    budget = ReliabilityBudget(max_tool_calls=2, max_cost_cents=3)
    for tool_name in ["search", "estimate", "practice"]:
        if not can_call_tool(budget):
            console.print(f"停止调用 {tool_name}：预算不足，需要降级或追问用户。")
            break
        budget = record_tool_call(budget, cost_cents=1)
        console.print({"called": tool_name, "budget": budget})


if __name__ == "__main__":
    main()
