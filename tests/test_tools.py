import json

from final_project.study_agent.tools import estimate_study_time, generate_practice


def test_estimate_study_time_tool() -> None:
    result = estimate_study_time.invoke({"level": "beginner", "topics": 2})
    payload = json.loads(result)
    assert payload["ok"]
    assert payload["data"]["total_minutes"] == 120


def test_generate_practice_tool() -> None:
    result = generate_practice.invoke({"topic": "Tool Calling"})
    payload = json.loads(result)
    assert payload["ok"]
    assert "Tool Calling" in payload["data"]["exercise"]
