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
context_engineering = import_module("chapters.15_context_engineering.run")
stateful = import_module("chapters.16_stateful_workflows.run")
security = import_module("chapters.17_tool_security_permissions.run")
handoff = import_module("chapters.18_multi_agent_handoff.run")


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


def test_context_engineering_respects_budget() -> None:
    blocks = [
        context_engineering.ContextBlock("high", 100, "必须保留"),
        context_engineering.ContextBlock("low", 1, "这段内容很长很长很长很长"),
    ]
    context = context_engineering.build_context(blocks, max_chars=12)
    assert "必须保留" in context
    assert "很长" not in context


def test_stateful_workflow_reaches_waiting_approval() -> None:
    state = stateful.WorkflowState(goal="保存计划", stage="new")
    state = stateful.understand(state)
    state = stateful.plan(state)
    state = stateful.request_approval(state)
    assert state.stage == "waiting_approval"
    assert state.pending_approval == "保存学习计划到文件"


def test_tool_security_requires_approval_for_save_plan() -> None:
    message = security.check_permission("save_plan")
    assert "需要审批" in message


def test_multi_agent_handoff_routes_to_reviewer() -> None:
    packet = handoff.build_handoff("帮我检查学习计划是否合理")
    assert packet.target_agent == "reviewer"
    assert packet.completed == ("理解用户请求",)
