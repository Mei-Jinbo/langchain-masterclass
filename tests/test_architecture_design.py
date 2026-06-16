from importlib import import_module

from final_project.study_agent.architecture import architecture_report, find_layer_violations
from final_project.study_agent.events import EventLog
from final_project.study_agent.policy import decide_tool_execution, policy_for_environment
from final_project.study_agent.reliability import ReliabilityBudget, can_call_tool, record_tool_call

chapter19 = import_module("chapters.19_agent_system_architecture.run")
chapter20 = import_module("chapters.20_event_driven_observability.run")
chapter21 = import_module("chapters.21_policy_configuration_architecture.run")
chapter22 = import_module("chapters.22_scaling_reliability_architecture.run")


def test_chapter19_detects_layer_violation() -> None:
    components = {
        "retriever": chapter19.Component("retriever", "capability"),
        "cli": chapter19.Component("cli", "interface"),
    }
    violations = chapter19.find_layer_violations(
        components,
        [chapter19.Dependency("retriever", "cli")],
    )
    assert violations


def test_event_log_filters_by_trace() -> None:
    log = chapter20.EventLog()
    trace_id = chapter20.simulate_agent_run(log, "学习 RAG")
    events = log.by_trace(trace_id)
    assert [event.event_type for event in events][0] == "request.received"
    assert events[-1].event_type == "response.completed"


def test_policy_denies_unknown_tool() -> None:
    policy = chapter21.default_policy("production")
    assert chapter21.decide_tool_execution(policy, "unknown_tool") == "deny"
    assert chapter21.decide_tool_execution(policy, "save_plan") == "approval_required"


def test_reliability_budget_stops_after_limit() -> None:
    budget = chapter22.ReliabilityBudget(max_tool_calls=1, max_cost_cents=3)
    assert chapter22.can_call_tool(budget)
    budget = chapter22.record_tool_call(budget)
    assert not chapter22.can_call_tool(budget)


def test_final_project_architecture_has_no_layer_violations() -> None:
    report = architecture_report()
    assert report["violations"] == []
    assert report["component_count"] >= 8


def test_final_project_event_log() -> None:
    log = EventLog()
    trace_id = log.new_trace_id()
    log.append("request.received", trace_id, {"question": "RAG"})
    assert log.by_trace(trace_id)[0].payload["question"] == "RAG"


def test_final_project_policy_for_production() -> None:
    policy = policy_for_environment("production")
    assert decide_tool_execution(policy, "generate_practice") == "approval_required"
    assert decide_tool_execution(policy, "search_course_notes") == "allow"


def test_final_project_reliability_budget() -> None:
    budget = ReliabilityBudget(max_tool_calls=1, max_cost_cents=2)
    assert can_call_tool(budget)
    budget = record_tool_call(budget, cost_cents=1)
    assert not can_call_tool(budget)


def test_find_layer_violations_accepts_default_architecture() -> None:
    assert find_layer_violations() == []
