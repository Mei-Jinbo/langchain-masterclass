import json
from pathlib import Path

from final_project.study_agent.approvals import ProposedAction, requires_approval, save_plan
from final_project.study_agent.context import ContextBlock, build_context
from final_project.study_agent.evaluator import run_default_evaluation
from final_project.study_agent.health import AppConfig, health_report
from final_project.study_agent.router import build_route_plan
from final_project.study_agent.tool_result import fail, ok


def test_tool_result_json_contract() -> None:
    success = json.loads(ok("完成", data={"total_minutes": 120}))
    failure = json.loads(fail("失败", next_action="追问用户"))

    assert success["ok"] is True
    assert success["data"]["total_minutes"] == 120
    assert failure["ok"] is False
    assert failure["next_action"] == "追问用户"


def test_route_plan_for_save_request() -> None:
    plan = build_route_plan("请帮我安排 RAG 学习计划并保存")
    assert plan.intent == "save_plan"
    assert "RAG" in plan.topics
    assert "request_human_approval" in plan.steps


def test_save_plan_requires_approval(tmp_path: Path) -> None:
    target = tmp_path / "plan.md"
    action = ProposedAction(name="save_plan", target=target, content="# Plan")

    assert requires_approval(action)
    message = save_plan(action, approve=False)
    assert "需要人工确认" in message
    assert not target.exists()

    approved_message = save_plan(action, approve=True)
    assert "已保存" in approved_message
    assert target.read_text(encoding="utf-8") == "# Plan"


def test_final_project_evaluation_passes() -> None:
    results = run_default_evaluation()
    assert results
    assert all(result["passed"] for result in results)


def test_final_project_health_report() -> None:
    report = health_report(
        AppConfig(
            model="gpt-4.1-mini",
            has_api_key=False,
            tracing_enabled=False,
            environment="local",
        )
    )
    assert ("API Key", "未配置，真实模型调用会失败") in report


def test_final_project_context_budget() -> None:
    context = build_context(
        [
            ContextBlock("system", 100, "必须遵守安全规则"),
            ContextBlock("noise", 1, "这是一段很长的低价值内容" * 10),
        ],
        max_chars=80,
    )
    assert "安全规则" in context
    assert "低价值" not in context
