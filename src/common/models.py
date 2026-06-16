from __future__ import annotations

import os
from typing import Any, Sequence

from dotenv import load_dotenv
from langchain_core.language_models.chat_models import BaseChatModel
from langchain_core.messages import AIMessage, BaseMessage
from langchain_core.outputs import ChatGeneration, ChatResult
from langchain_openai import ChatOpenAI


class FakeStudyChatModel(BaseChatModel):
    """Tiny deterministic chat model for running lessons without an API key."""

    # responses 是离线模型会依次返回的内容。
    # 它不具备真实推理能力，只用于帮助读者在没有 API Key 时跑通流程。
    responses: Sequence[str] = (
        "这是一个离线演示回复：我会先解释概念，再给出下一步行动。",
    )
    call_count: int = 0

    @property
    def _llm_type(self) -> str:
        return "fake-study-chat-model"

    def bind_tools(self, tools: Sequence[Any], **kwargs: Any) -> "FakeStudyChatModel":
        # create_agent 会尝试把工具绑定到模型。
        # 离线模型不真正调用工具，所以这里返回自身，保证教学示例能继续运行。
        del tools, kwargs
        return self

    def _generate(
        self,
        messages: list[BaseMessage],
        stop: list[str] | None = None,
        run_manager=None,
        **kwargs,
    ) -> ChatResult:
        # BaseChatModel 要求子类实现 _generate。
        # 这里构造一个最小 ChatResult，形状和真实聊天模型返回值一致。
        del stop, run_manager, kwargs
        index = min(self.call_count, len(self.responses) - 1)
        self.call_count += 1

        # 取最后一条 human 消息，方便离线输出也能体现“收到了什么问题”。
        last_user_message = next(
            (message.content for message in reversed(messages) if message.type == "human"),
            "",
        )
        content = self.responses[index]
        if last_user_message:
            content = f"{content}\n\n我收到的问题是：{last_user_message}"
        return ChatResult(generations=[ChatGeneration(message=AIMessage(content=content))])


def get_chat_model(fake: bool = False) -> BaseChatModel:
    # 每次获取模型前加载 .env，避免调用方重复写环境变量读取逻辑。
    load_dotenv()
    if fake:
        return FakeStudyChatModel()

    # OPENAI_MODEL 可以在 .env 中覆盖，默认使用一个适合教学的轻量模型名。
    model_name = os.getenv("OPENAI_MODEL", "gpt-4.1-mini")

    # temperature 较低可以让教学示例输出更稳定，便于对比和调试。
    return ChatOpenAI(model=model_name, temperature=0.2)
