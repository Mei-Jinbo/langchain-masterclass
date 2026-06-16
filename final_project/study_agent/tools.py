from __future__ import annotations

from langchain.tools import tool

from final_project.study_agent.retriever import search_notes


@tool
def search_course_notes(query: str) -> str:
    """Search the local LangChain course notes for concepts, steps, or examples."""
    # Agent 会把用户问题或关键词传进来；工具负责返回相关课程片段。
    results = search_notes(query)
    if not results:
        return "没有检索到课程资料。"

    # 返回值包含 score，方便模型判断哪些片段更可信、更相关。
    return "\n\n".join(f"[score={item.score}] {item.content}" for item in results)


@tool
def estimate_study_time(level: str, topics: int) -> str:
    """Estimate study time in minutes from learner level and number of topics."""
    # 用规则估算时间比让模型猜更稳定。
    # 后续可以把这里接入用户画像或历史学习数据。
    normalized = level.lower()
    minutes_per_topic = 60 if normalized in {"beginner", "小白", "零基础"} else 40
    return f"预计需要 {minutes_per_topic * topics} 分钟。"


@tool
def generate_practice(topic: str) -> str:
    """Generate a practical exercise for one LangChain topic."""
    # 练习题生成先做成模板化工具，确保每次都有明确可执行动作。
    return (
        f"练习：围绕 {topic} 写一个最小示例，要求包含输入、处理流程、输出，"
        "并在 README 中解释每一步为什么这样写。"
    )


# 统一导出工具列表，agent.py 只需要关心“有哪些工具可用”。
TOOLS = [search_course_notes, estimate_study_time, generate_practice]
