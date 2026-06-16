from __future__ import annotations

from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver

from common.models import get_chat_model
from final_project.study_agent.tools import TOOLS

# SYSTEM_PROMPT 是 Agent 的工作说明书。
# 它定义了工具使用策略、回答边界和每次回复的基本要求。
SYSTEM_PROMPT = """
你是 LangChain 学习助手机器人，目标是把零基础学习者逐步带到能独立完成 Agent 项目。

工作策略：
1. 回答概念问题前，优先使用 search_course_notes 检索课程资料。
2. 工具返回 JSON 字符串，必须先判断 ok 字段；ok=false 时根据 next_action 追问或解释。
3. 遇到学习规划问题时，先确认学习者水平和主题数量，再使用 estimate_study_time。
4. 每次回答都要给出下一步可执行动作。
5. 如果资料不足，明确说明不确定，并建议学习者补充信息。
6. 写文件、发送消息、删除数据等外部动作必须先人工确认；不要假装已经执行。
7. 不要编造不存在的课程文件或外部链接。
""".strip()


def build_agent(fake: bool = False):
    # build_agent 把模型、工具、记忆和系统提示词集中在一个地方。
    # CLI、测试或未来 Web 服务都可以复用这个函数。
    return create_agent(
        model=get_chat_model(fake=fake),
        tools=TOOLS,

        # InMemorySaver 提供短期会话记忆；生产环境可换成持久化 checkpointer。
        checkpointer=InMemorySaver(),
        system_prompt=SYSTEM_PROMPT,
    )
