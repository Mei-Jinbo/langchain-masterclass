from final_project.study_agent.tools import estimate_study_time, generate_practice


def test_estimate_study_time_tool() -> None:
    result = estimate_study_time.invoke({"level": "beginner", "topics": 2})
    assert "120" in result


def test_generate_practice_tool() -> None:
    result = generate_practice.invoke({"topic": "Tool Calling"})
    assert "Tool Calling" in result
