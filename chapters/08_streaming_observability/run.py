from __future__ import annotations

import argparse

from langchain.agents import create_agent

from common.display import console, print_title
from common.models import get_chat_model


def main() -> None:
    # task 是一个稍微开放的任务，方便观察 stream 输出。
    parser = argparse.ArgumentParser()
    parser.add_argument("task", nargs="?", default="给我一个学习 LangChain Agent 的周末计划")
    parser.add_argument("--fake", action="store_true")
    args = parser.parse_args()

    print_title("08 Streaming 与可观测性", "逐步显示 Agent 状态")

    # 本章暂时不加工具，先聚焦 stream API 本身。
    # 后续你可以把第 09 章的工具加入这里，观察工具调用过程。
    agent = create_agent(
        model=get_chat_model(fake=args.fake),
        tools=[],
        system_prompt="你是一个行动导向的学习教练。",
    )

    # stream 会返回一个迭代器，每次迭代都是 Agent 状态的一次更新。
    # stream_mode="values" 表示直接拿到当前状态值。
    for chunk in agent.stream(
        {"messages": [{"role": "user", "content": args.task}]},
        stream_mode="values",
    ):
        # messages 的最后一条通常是最新产生的消息。
        latest = chunk["messages"][-1]

        # 有些中间状态可能没有 content，因此打印前做一次判断。
        if latest.content:
            console.print(latest.content)


if __name__ == "__main__":
    main()
