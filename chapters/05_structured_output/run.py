from __future__ import annotations

import argparse

from langchain.agents import create_agent
from pydantic import BaseModel, Field

from common.display import console, print_title
from common.models import get_chat_model


class StudyStep(BaseModel):
    title: str = Field(description="Step title")
    minutes: int = Field(description="Estimated minutes")
    outcome: str = Field(description="What the learner can do after this step")


class StudyPlan(BaseModel):
    goal: str
    steps: list[StudyStep]
    final_project: str


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("goal", nargs="?", default="两周内掌握 LangChain Agent 入门")
    args = parser.parse_args()

    print_title("05 结构化输出", "让模型返回 Pydantic 对象")
    agent = create_agent(
        model=get_chat_model(),
        tools=[],
        response_format=StudyPlan,
        system_prompt="你是一个课程规划专家，输出务实、可执行的学习计划。",
    )
    result = agent.invoke({"messages": [{"role": "user", "content": args.goal}]})
    plan = result["structured_response"]
    console.print_json(plan.model_dump_json(indent=2))


if __name__ == "__main__":
    main()
