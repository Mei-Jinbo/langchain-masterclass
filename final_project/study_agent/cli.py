from __future__ import annotations

from uuid import uuid4

import typer

from common.display import print_markdown, print_title
from final_project.study_agent.agent import build_agent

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


if __name__ == "__main__":
    app()
