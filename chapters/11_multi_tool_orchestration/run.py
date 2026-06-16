from __future__ import annotations

import argparse
from dataclasses import dataclass

from common.display import console, print_title


@dataclass(frozen=True)
class ToolStep:
    """表示编排计划中的一个工具步骤。"""

    name: str
    reason: str


def classify_task(request: str) -> str:
    # 真实项目可以让模型分类；本章用规则分类，便于离线运行和测试。
    lowered = request.lower()
    if any(word in lowered for word in ["练习", "practice", "quiz"]):
        return "practice"
    if any(word in lowered for word in ["计划", "plan", "安排"]):
        return "plan"
    return "qa"


def select_topics(request: str) -> list[str]:
    # 把用户请求映射到课程主题。
    # 这里用关键词演示，后续可替换成 LLM 抽取或向量检索。
    candidates = {
        "rag": "RAG",
        "agent": "Agent",
        "tool": "Tool Calling",
        "memory": "Memory",
        "streaming": "Streaming",
    }
    lowered = request.lower()
    return [label for keyword, label in candidates.items() if keyword in lowered]


def plan_route(intent: str, topics: list[str]) -> list[ToolStep]:
    # 编排层决定“哪些工具按什么顺序执行”。
    # 这比把所有判断都写进 Prompt 更容易测试和维护。
    steps = [ToolStep(name="search_course_notes", reason="先检索课程资料，避免凭空回答。")]

    if intent == "plan":
        steps.append(ToolStep(name="estimate_study_time", reason="规划任务需要估算学习时间。"))
    if intent == "practice":
        steps.append(ToolStep(name="generate_practice", reason="用户明确要求练习任务。"))
    if not topics:
        steps.append(ToolStep(name="ask_clarifying_question", reason="没有识别到明确主题，需要追问。"))

    return steps


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("request", nargs="?", default="我想学习 RAG 和 Agent，并生成练习")
    args = parser.parse_args()

    print_title("11 多工具编排", "意图识别 -> 主题抽取 -> 工具计划")

    intent = classify_task(args.request)
    topics = select_topics(args.request)
    route = plan_route(intent=intent, topics=topics)

    console.print({"intent": intent, "topics": topics})
    for index, step in enumerate(route, start=1):
        console.print(f"{index}. {step.name}: {step.reason}")


if __name__ == "__main__":
    main()
