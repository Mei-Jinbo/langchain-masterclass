from __future__ import annotations

import argparse
from dataclasses import dataclass

from common.display import console, print_title


@dataclass(frozen=True)
class ToolResult:
    """统一工具返回格式，让成功和失败都容易被 Agent 理解。"""

    ok: bool
    message: str
    data: dict[str, int | str] | None = None


def estimate_study_plan(level: str, topics: int) -> ToolResult:
    # 工具应该先校验输入，而不是假设模型一定会传入正确参数。
    if topics <= 0:
        return ToolResult(ok=False, message="topics 必须是正整数。")

    normalized_level = level.lower()
    if normalized_level not in {"beginner", "intermediate", "advanced"}:
        return ToolResult(
            ok=False,
            message="level 只能是 beginner、intermediate 或 advanced。",
        )

    # 确定性估算逻辑放在工具里，比让模型凭感觉估算更稳定。
    minutes_per_topic = {
        "beginner": 60,
        "intermediate": 45,
        "advanced": 30,
    }[normalized_level]
    total_minutes = minutes_per_topic * topics
    return ToolResult(
        ok=True,
        message="学习时间估算成功。",
        data={"minutes_per_topic": minutes_per_topic, "total_minutes": total_minutes},
    )


def estimate_daily_budget(total_minutes: int, days: int) -> ToolResult:
    # Agent 传参可能不完整或不合理，工具要把错误变成可恢复的信息。
    if days <= 0:
        return ToolResult(ok=False, message="days 必须大于 0，不能按 0 天分配学习时间。")

    daily_minutes = total_minutes // days
    return ToolResult(
        ok=True,
        message="每日学习预算估算成功。",
        data={"daily_minutes": daily_minutes, "days": days},
    )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--level", default="beginner")
    parser.add_argument("--topics", type=int, default=3)
    parser.add_argument("--budget", type=int, default=0, help="Days available for study")
    args = parser.parse_args()

    print_title("10 Tool 错误处理与可靠性", "统一返回格式 + 参数校验 + 可恢复错误")

    plan_result = estimate_study_plan(level=args.level, topics=args.topics)
    console.print(plan_result)

    # 只有前一步成功，才继续执行依赖它的下一步。
    # 这种“先检查再继续”的习惯能显著降低 Agent 级联错误。
    if plan_result.ok and plan_result.data and args.budget:
        budget_result = estimate_daily_budget(
            total_minutes=int(plan_result.data["total_minutes"]),
            days=args.budget,
        )
        console.print(budget_result)


if __name__ == "__main__":
    main()
