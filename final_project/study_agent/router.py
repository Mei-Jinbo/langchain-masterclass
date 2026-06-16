from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class RoutePlan:
    """Agent 执行前的轻量路由计划。"""

    intent: str
    topics: list[str]
    steps: list[str]


TOPIC_KEYWORDS = {
    "rag": "RAG",
    "agent": "Agent",
    "tool": "Tool Calling",
    "memory": "Memory",
    "streaming": "Streaming",
    "eval": "Evaluation",
    "评估": "Evaluation",
    "部署": "Deployment",
}


def classify_intent(request: str) -> str:
    lowered = request.lower()
    if any(word in lowered for word in ["保存", "写入", "导出", "save"]):
        return "save_plan"
    if any(word in lowered for word in ["练习", "practice", "quiz"]):
        return "practice"
    if any(word in lowered for word in ["计划", "plan", "安排"]):
        return "plan"
    if any(word in lowered for word in ["评估", "evaluate", "测试"]):
        return "evaluate"
    return "qa"


def extract_topics(request: str) -> list[str]:
    lowered = request.lower()
    return [label for keyword, label in TOPIC_KEYWORDS.items() if keyword in lowered]


def build_route_plan(request: str) -> RoutePlan:
    intent = classify_intent(request)
    topics = extract_topics(request)
    steps = ["search_course_notes"]

    if intent in {"plan", "save_plan"}:
        steps.append("estimate_study_time")
    if intent == "practice":
        steps.append("generate_practice")
    if intent == "save_plan":
        steps.append("request_human_approval")
    if intent == "evaluate":
        steps.append("run_evaluation")
    if not topics:
        steps.append("ask_clarifying_question")

    return RoutePlan(intent=intent, topics=topics, steps=steps)
