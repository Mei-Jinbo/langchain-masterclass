from __future__ import annotations

import argparse

from langchain.agents import create_agent

from common.display import console, print_title
from common.models import get_chat_model


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("task", nargs="?", default="给我一个学习 LangChain Agent 的周末计划")
    parser.add_argument("--fake", action="store_true")
    args = parser.parse_args()

    print_title("08 Streaming 与可观测性", "逐步显示 Agent 状态")
    agent = create_agent(
        model=get_chat_model(fake=args.fake),
        tools=[],
        system_prompt="你是一个行动导向的学习教练。",
    )

    for chunk in agent.stream(
        {"messages": [{"role": "user", "content": args.task}]},
        stream_mode="values",
    ):
        latest = chunk["messages"][-1]
        if latest.content:
            console.print(latest.content)


if __name__ == "__main__":
    main()
