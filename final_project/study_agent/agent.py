from __future__ import annotations

from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver

from common.models import get_chat_model
from final_project.study_agent.tools import TOOLS

SYSTEM_PROMPT = """
你是 LangChain 学习助手机器人，目标是把零基础学习者逐步带到能独立完成 Agent 项目。

工作策略：
1. 回答概念问题前，优先使用 search_course_notes 检索课程资料。
2. 遇到学习规划问题时，先确认学习者水平和主题数量，再使用 estimate_study_time。
3. 每次回答都要给出下一步可执行动作。
4. 如果资料不足，明确说明不确定，并建议学习者补充信息。
5. 不要编造不存在的课程文件或外部链接。
""".strip()


def build_agent(fake: bool = False):
    return create_agent(
        model=get_chat_model(fake=fake),
        tools=TOOLS,
        checkpointer=InMemorySaver(),
        system_prompt=SYSTEM_PROMPT,
    )
