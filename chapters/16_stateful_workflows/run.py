from __future__ import annotations

from dataclasses import dataclass, replace

from common.display import console, print_title


@dataclass(frozen=True)
class WorkflowState:
    """一个可恢复的 Agent 任务状态。"""

    goal: str
    stage: str
    completed_steps: tuple[str, ...] = ()
    pending_approval: str | None = None


def understand(state: WorkflowState) -> WorkflowState:
    # 每个步骤只负责推进一个小阶段，方便测试和恢复。
    return replace(state, stage="understood", completed_steps=state.completed_steps + ("理解目标",))


def plan(state: WorkflowState) -> WorkflowState:
    return replace(state, stage="planned", completed_steps=state.completed_steps + ("生成计划",))


def request_approval(state: WorkflowState) -> WorkflowState:
    # 高风险动作不直接执行，而是把状态停在等待确认阶段。
    return replace(
        state,
        stage="waiting_approval",
        completed_steps=state.completed_steps + ("等待确认",),
        pending_approval="保存学习计划到文件",
    )


def main() -> None:
    print_title("16 Stateful Workflows", "把 Agent 任务拆成可恢复状态")

    state = WorkflowState(goal="保存一份 LangChain 学习计划", stage="new")
    for step in (understand, plan, request_approval):
        state = step(state)
        console.print(state)


if __name__ == "__main__":
    main()
