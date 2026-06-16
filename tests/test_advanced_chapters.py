from importlib import import_module
import sys
from types import SimpleNamespace


class FakeConsole:
    def print(self, *args, **kwargs) -> None:
        pass


sys.modules.setdefault(
    "common.display",
    SimpleNamespace(console=FakeConsole(), print_title=lambda *args, **kwargs: None),
)
sys.modules.setdefault("dotenv", SimpleNamespace(load_dotenv=lambda *args, **kwargs: None))

tool_errors = import_module("chapters.10_tool_error_handling.run")
orchestration = import_module("chapters.11_multi_tool_orchestration.run")
evaluation = import_module("chapters.13_agent_evaluation.run")
deployment = import_module("chapters.14_production_deployment.run")


def test_tool_error_handling_success() -> None:
    result = tool_errors.estimate_study_plan(level="beginner", topics=2)
    assert result.ok
    assert result.data
    assert result.data["total_minutes"] == 120


def test_tool_error_handling_failure() -> None:
    result = tool_errors.estimate_daily_budget(total_minutes=120, days=0)
    assert not result.ok
    assert "days" in result.message


def test_multi_tool_route_for_practice() -> None:
    request = "我想学习 RAG 和 Agent，并生成练习"
    intent = orchestration.classify_task(request)
    topics = orchestration.select_topics(request)
    route = orchestration.plan_route(intent=intent, topics=topics)

    assert intent == "practice"
    assert topics == ["RAG", "Agent"]
    assert any(step.name == "generate_practice" for step in route)


def test_agent_evaluation_detects_missing_keyword() -> None:
    case = evaluation.EvalCase(question="RAG 是什么？", answer="RAG 是一种模式。", must_include=("检索",))
    passed, failures = evaluation.evaluate_answer(case)
    assert not passed
    assert failures == ["缺少关键词：检索"]


def test_health_report_warns_for_production_without_tracing() -> None:
    config = deployment.AppConfig(
        model="gpt-4.1-mini",
        has_api_key=True,
        tracing_enabled=False,
        environment="production",
    )
    report = deployment.health_report(config)
    assert any(name == "风险提示" for name, _ in report)
