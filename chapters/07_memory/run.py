from __future__ import annotations

import argparse
from uuid import uuid4

from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver

from common.display import print_markdown, print_title
from common.models import get_chat_model


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--fake", action="store_true")
    args = parser.parse_args()

    print_title("07 Memory 与多轮对话", "同一个 thread_id 复用对话状态")
    agent = create_agent(
        model=get_chat_model(fake=args.fake),
        tools=[],
        checkpointer=InMemorySaver(),
        system_prompt="你是一个耐心的 LangChain 私教，回答要简洁。",
    )
    config = {"configurable": {"thread_id": str(uuid4())}}

    first = agent.invoke(
        {"messages": [{"role": "user", "content": "我想学习 LangChain Agent。"}]},
        config=config,
    )
    print_markdown("**第一轮：**\n\n" + str(first["messages"][-1].content))

    second = agent.invoke(
        {"messages": [{"role": "user", "content": "请基于刚才的目标，给我三步学习路径。"}]},
        config=config,
    )
    print_markdown("**第二轮：**\n\n" + str(second["messages"][-1].content))


if __name__ == "__main__":
    main()
