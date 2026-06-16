from __future__ import annotations

import argparse

from langchain.agents import create_agent
from pydantic import BaseModel, Field

from common.display import console, print_title
from common.models import get_chat_model


class StudyStep(BaseModel):
    # Field(description=...) 会告诉模型这个字段的语义。
    # 字段描述越清晰，模型越容易生成符合预期的数据。
    title: str = Field(description="Step title")
    minutes: int = Field(description="Estimated minutes")
    outcome: str = Field(description="What the learner can do after this step")


class StudyPlan(BaseModel):
    # 一个完整学习计划由目标、多个步骤和最终项目组成。
    # Pydantic 会把这些类型信息变成结构化输出约束。
    goal: str
    steps: list[StudyStep]
    final_project: str


def main() -> None:
    # 本章不提供 --fake，因为离线模型无法真实遵守结构化输出协议。
    # 请先在 .env 中配置 OPENAI_API_KEY 再运行。
    parser = argparse.ArgumentParser()
    parser.add_argument("goal", nargs="?", default="两周内掌握 LangChain Agent 入门")
    args = parser.parse_args()

    print_title("05 结构化输出", "让模型返回 Pydantic 对象")

    # response_format=StudyPlan 是本章关键：
    # 它要求 Agent 的最终答案按照 StudyPlan schema 返回。
    agent = create_agent(
        model=get_chat_model(),
        tools=[],
        response_format=StudyPlan,
        system_prompt="你是一个课程规划专家，输出务实、可执行的学习计划。",
    )

    # structured_response 是已经通过 schema 解析后的 Pydantic 对象。
    # 相比手动解析 JSON 字符串，这种方式更可靠，也更容易测试。
    result = agent.invoke({"messages": [{"role": "user", "content": args.goal}]})
    plan = result["structured_response"]
    console.print_json(plan.model_dump_json(indent=2))


if __name__ == "__main__":
    main()
