from __future__ import annotations

import argparse
from uuid import uuid4

from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver

from common.display import print_markdown, print_title
from common.models import get_chat_model


def main() -> None:
    # 本章没有让用户输入问题，而是固定两轮对话，
    # 这样更容易观察“记忆是否生效”。
    parser = argparse.ArgumentParser()
    parser.add_argument("--fake", action="store_true")
    args = parser.parse_args()

    print_title("07 Memory 与多轮对话", "同一个 thread_id 复用对话状态")

    # checkpointer 负责保存 Agent 的状态。
    # InMemorySaver 只保存在当前进程内，程序退出后数据会消失。
    agent = create_agent(
        model=get_chat_model(fake=args.fake),
        tools=[],
        checkpointer=InMemorySaver(),
        system_prompt="你是一个耐心的 LangChain 私教，回答要简洁。",
    )

    # thread_id 是“同一段对话”的标识。
    # 两次 invoke 使用同一个 thread_id，Agent 才能接上前文。
    config = {"configurable": {"thread_id": str(uuid4())}}

    # 第一轮：告诉 Agent 学习目标。
    first = agent.invoke(
        {"messages": [{"role": "user", "content": "我想学习 LangChain Agent。"}]},
        config=config,
    )
    print_markdown("**第一轮：**\n\n" + str(first["messages"][-1].content))

    # 第二轮：不重复完整背景，只说“刚才的目标”。
    # 如果记忆生效，Agent 应该知道刚才目标是学习 LangChain Agent。
    second = agent.invoke(
        {"messages": [{"role": "user", "content": "请基于刚才的目标，给我三步学习路径。"}]},
        config=config,
    )
    print_markdown("**第二轮：**\n\n" + str(second["messages"][-1].content))


if __name__ == "__main__":
    main()
