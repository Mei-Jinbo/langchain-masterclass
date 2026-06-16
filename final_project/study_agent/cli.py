from __future__ import annotations

from uuid import uuid4

import typer

from common.display import print_markdown, print_title
from final_project.study_agent.agent import build_agent

app = typer.Typer(help="LangChain study assistant agent")


@app.command()
def ask(
    question: str = typer.Argument(..., help="Your LangChain learning question"),
    fake: bool = typer.Option(False, "--fake", help="Use deterministic local fake model"),
) -> None:
    print_title("LangChain 学习助手机器人", "最终项目 Agent CLI")
    agent = build_agent(fake=fake)
    result = agent.invoke(
        {"messages": [{"role": "user", "content": question}]},
        config={"configurable": {"thread_id": str(uuid4())}},
    )
    print_markdown(str(result["messages"][-1].content))


if __name__ == "__main__":
    app()
