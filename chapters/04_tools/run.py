from __future__ import annotations

import argparse

from langchain.agents import create_agent
from langchain.tools import tool

from common.display import print_markdown, print_title
from common.models import get_chat_model


@tool
def calculator(expression: str) -> str:
    """Calculate a simple arithmetic expression, such as '18.5 * 23'."""
    allowed = set("0123456789+-*/(). ")
    if any(char not in allowed for char in expression):
        return "只支持简单四则运算。"
    return str(eval(expression, {"__builtins__": {}}, {}))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("task", nargs="?", default="计算 18.5 * 23，并用一句话解释这个数字")
    parser.add_argument("--fake", action="store_true")
    args = parser.parse_args()

    print_title("04 Tools 工具调用", "让模型决定何时调用 Python 函数")
    agent = create_agent(
        model=get_chat_model(fake=args.fake),
        tools=[calculator],
        system_prompt="你是一个严谨的助教。需要精确计算时必须使用 calculator 工具。",
    )
    result = agent.invoke({"messages": [{"role": "user", "content": args.task}]})
    print_markdown(str(result["messages"][-1].content))


if __name__ == "__main__":
    main()
