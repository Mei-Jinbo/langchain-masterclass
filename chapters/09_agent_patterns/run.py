from __future__ import annotations

import argparse

from langchain.agents import create_agent
from langchain.tools import tool

from common.display import print_markdown, print_title
from common.models import get_chat_model

TOPICS = {
    # 用一个小字典模拟“课程资料库”。
    # 最终项目会把这类知识放到 Markdown 文件中并通过检索工具读取。
    "rag": "RAG 让模型先检索资料再回答，适合知识库问答。",
    "tool": "Tool Calling 让模型调用 Python 函数或外部 API 完成动作。",
    "agent": "Agent 是模型加工具循环，模型会根据任务决定下一步行动。",
}


@tool
def lookup_topic(keyword: str) -> str:
    """Look up a LangChain learning topic by keyword: rag, tool, or agent."""
    # 工具返回值要短而清楚，因为返回内容会进入模型上下文。
    return TOPICS.get(keyword.lower(), "没有找到该主题，请换一个关键词。")


@tool
def estimate_minutes(level: str, topic_count: int) -> str:
    """Estimate study minutes from learner level and number of topics."""
    # 这里用简单规则替代复杂算法，重点是演示“确定性逻辑交给工具”。
    base = 45 if level == "beginner" else 30
    return str(base * topic_count)


def main() -> None:
    # task 里同时包含学习者水平和主题，方便 Agent 练习多工具协作。
    parser = argparse.ArgumentParser()
    parser.add_argument("task", nargs="?", default="我是 beginner，帮我规划 rag、tool、agent 的学习顺序")
    parser.add_argument("--fake", action="store_true")
    args = parser.parse_args()

    print_title("09 Agent 设计模式", "清晰工具 + 明确策略 + 可恢复失败")

    # 系统提示词定义 Agent 的工作策略。
    # 它不是替代工具，而是告诉模型应该怎样选择和组合工具。
    agent = create_agent(
        model=get_chat_model(fake=args.fake),
        tools=[lookup_topic, estimate_minutes],
        system_prompt=(
            "你是 LangChain 学习规划 Agent。规划前先查询相关主题；"
            "需要估算学习时间时调用 estimate_minutes；回答要给出顺序、原因和下一步。"
        ),
    )

    # 返回结果包含工具调用过程和最终回答。
    # 对用户展示时通常只取最后一条消息。
    result = agent.invoke({"messages": [{"role": "user", "content": args.task}]})
    print_markdown(str(result["messages"][-1].content))


if __name__ == "__main__":
    main()
