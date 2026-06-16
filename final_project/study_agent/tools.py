from __future__ import annotations

from langchain.tools import tool

from final_project.study_agent.retriever import search_notes


@tool
def search_course_notes(query: str) -> str:
    """Search the local LangChain course notes for concepts, steps, or examples."""
    results = search_notes(query)
    if not results:
        return "没有检索到课程资料。"
    return "\n\n".join(f"[score={item.score}] {item.content}" for item in results)


@tool
def estimate_study_time(level: str, topics: int) -> str:
    """Estimate study time in minutes from learner level and number of topics."""
    normalized = level.lower()
    minutes_per_topic = 60 if normalized in {"beginner", "小白", "零基础"} else 40
    return f"预计需要 {minutes_per_topic * topics} 分钟。"


@tool
def generate_practice(topic: str) -> str:
    """Generate a practical exercise for one LangChain topic."""
    return (
        f"练习：围绕 {topic} 写一个最小示例，要求包含输入、处理流程、输出，"
        "并在 README 中解释每一步为什么这样写。"
    )


TOOLS = [search_course_notes, estimate_study_time, generate_practice]
