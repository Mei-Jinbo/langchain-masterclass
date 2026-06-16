from __future__ import annotations

from pathlib import Path
from uuid import uuid4

import typer

from common.display import console, print_markdown, print_title
from final_project.study_agent.agent import build_agent
from final_project.study_agent.approvals import ProposedAction, save_plan
from final_project.study_agent.evaluator import run_default_evaluation
from final_project.study_agent.health import health_report, load_config
from final_project.study_agent.router import build_route_plan

# Typer 用于把普通 Python 函数包装成命令行工具。
app = typer.Typer(help="LangChain study assistant agent")


@app.command()
def ask(
    question: str = typer.Argument(..., help="Your LangChain learning question"),
    fake: bool = typer.Option(False, "--fake", help="Use deterministic local fake model"),
) -> None:
    print_title("LangChain 学习助手机器人", "最终项目 Agent CLI")

    # CLI 不直接关心模型、工具和记忆细节，这些都封装在 build_agent 中。
    agent = build_agent(fake=fake)

    # 每次命令行调用生成一个新的 thread_id，表示一次独立对话。
    # 如果要做持续多轮 CLI，可以把 thread_id 保存下来并复用。
    result = agent.invoke(
        {"messages": [{"role": "user", "content": question}]},
        config={"configurable": {"thread_id": str(uuid4())}},
    )

    # Agent 结果包含完整消息轨迹；最后一条是面向用户的最终回答。
    print_markdown(str(result["messages"][-1].content))


@app.command()
def route(
    request: str = typer.Argument(..., help="Request to route before invoking the agent"),
) -> None:
    """Preview intent, topics, and tool plan before a full Agent run."""
    print_title("路由预览", "意图识别 + 主题抽取 + 工具计划")
    plan = build_route_plan(request)
    console.print(plan)


@app.command("save-plan")
def save_plan_command(
    content: str = typer.Argument(..., help="Markdown content to save"),
    output: str = typer.Option("study_plan.md", "--output", "-o"),
    approve: bool = typer.Option(False, "--approve", help="Actually write the file"),
) -> None:
    """Save a learning plan only after explicit approval."""
    print_title("保存学习计划", "Human-in-the-loop 文件写入")
    action = ProposedAction(name="save_plan", target=Path(output), content=content)
    console.print(save_plan(action, approve=approve))


@app.command()
def evaluate() -> None:
    """Run the built-in lightweight regression evaluation."""
    print_title("Agent 评估", "最小回归测试集")
    for result in run_default_evaluation():
        console.print(result)


@app.command()
def health() -> None:
    """Show deployment-oriented health checks."""
    print_title("健康检查", "配置、观测和上线风险")
    for name, status in health_report(load_config()):
        console.print(f"{name}: {status}")


if __name__ == "__main__":
    app()
