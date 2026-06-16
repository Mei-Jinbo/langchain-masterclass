from __future__ import annotations

from langchain.tools import tool

from final_project.study_agent.retriever import search_notes
from final_project.study_agent.tool_result import fail, ok


@tool
def search_course_notes(query: str) -> str:
    """Search the local LangChain course notes for concepts, steps, or examples."""
    # Agent 会把用户问题或关键词传进来；工具负责返回相关课程片段。
    if not query.strip():
        return fail("query 不能为空。", next_action="请用户提供要查询的 LangChain 主题。")

    results = search_notes(query)
    if not results:
        return fail("没有检索到课程资料。", next_action="请换一个更具体的关键词。")

    # 返回值包含 score，方便模型判断哪些片段更可信、更相关。
    return ok(
        "检索成功。",
        data={"chunks": [f"[score={item.score}] {item.content}" for item in results]},
    )


@tool
def estimate_study_time(level: str, topics: int) -> str:
    """Estimate study time in minutes from learner level and number of topics."""
    # 用规则估算时间比让模型猜更稳定。
    # 后续可以把这里接入用户画像或历史学习数据。
    if topics <= 0:
        return fail("topics 必须是正整数。", next_action="请确认学习主题数量。")

    normalized = level.lower()
    if normalized in {"beginner", "小白", "零基础"}:
        minutes_per_topic = 60
    elif normalized in {"intermediate", "进阶"}:
        minutes_per_topic = 45
    else:
        minutes_per_topic = 40

    total_minutes = minutes_per_topic * topics
    return ok(
        "学习时间估算成功。",
        data={
            "level": level,
            "topics": topics,
            "minutes_per_topic": minutes_per_topic,
            "total_minutes": total_minutes,
        },
    )


@tool
def generate_practice(topic: str) -> str:
    """Generate a practical exercise for one LangChain topic."""
    # 练习题生成先做成模板化工具，确保每次都有明确可执行动作。
    if not topic.strip():
        return fail("topic 不能为空。", next_action="请用户指定要练习的主题。")

    exercise = (
        f"练习：围绕 {topic} 写一个最小示例，要求包含输入、处理流程、输出，"
        "并在 README 中解释每一步为什么这样写。"
    )
    return ok("练习生成成功。", data={"topic": topic, "exercise": exercise})


# 统一导出工具列表，agent.py 只需要关心“有哪些工具可用”。
TOOLS = [search_course_notes, estimate_study_time, generate_practice]
