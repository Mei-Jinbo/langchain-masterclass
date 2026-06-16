from __future__ import annotations

import argparse

from langchain.agents import create_agent
from langchain.tools import tool

from common.display import print_markdown, print_title
from common.models import get_chat_model


@tool
def calculator(expression: str) -> str:
    """Calculate a simple arithmetic expression, such as '18.5 * 23'."""
    # 这是一个教学用计算器，只允许数字和四则运算符。
    # 真实项目不要把未经校验的用户输入直接交给 eval。
    allowed = set("0123456789+-*/(). ")
    if any(char not in allowed for char in expression):
        return "只支持简单四则运算。"

    # 通过清空 __builtins__ 降低 eval 风险，但它仍然只是教学示例。
    return str(eval(expression, {"__builtins__": {}}, {}))


def main() -> None:
    # task 是用户交给 Agent 的完整任务，而不是单独的计算表达式。
    # Agent 会根据系统提示决定是否调用 calculator。
    parser = argparse.ArgumentParser()
    parser.add_argument("task", nargs="?", default="计算 18.5 * 23，并用一句话解释这个数字")
    parser.add_argument("--fake", action="store_true")
    args = parser.parse_args()

    print_title("04 Tools 工具调用", "让模型决定何时调用 Python 函数")

    # create_agent 是 LangChain 1.x 推荐的 Agent 创建入口。
    # tools 列表告诉模型：这些外部能力可以在需要时调用。
    agent = create_agent(
        model=get_chat_model(fake=args.fake),
        tools=[calculator],
        system_prompt="你是一个严谨的助教。需要精确计算时必须使用 calculator 工具。",
    )

    # Agent 输入仍然是 messages；返回值包含完整消息轨迹。
    # 最后一条消息通常就是 Agent 给用户的最终回答。
    result = agent.invoke({"messages": [{"role": "user", "content": args.task}]})
    print_markdown(str(result["messages"][-1].content))


if __name__ == "__main__":
    main()
