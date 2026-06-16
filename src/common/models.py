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

    responses: Sequence[str] = (
        "这是一个离线演示回复：我会先解释概念，再给出下一步行动。",
    )
    call_count: int = 0

    @property
    def _llm_type(self) -> str:
        return "fake-study-chat-model"

    def bind_tools(self, tools: Sequence[Any], **kwargs: Any) -> "FakeStudyChatModel":
        del tools, kwargs
        return self

    def _generate(
        self,
        messages: list[BaseMessage],
        stop: list[str] | None = None,
        run_manager=None,
        **kwargs,
    ) -> ChatResult:
        del stop, run_manager, kwargs
        index = min(self.call_count, len(self.responses) - 1)
        self.call_count += 1
        last_user_message = next(
            (message.content for message in reversed(messages) if message.type == "human"),
            "",
        )
        content = self.responses[index]
        if last_user_message:
            content = f"{content}\n\n我收到的问题是：{last_user_message}"
        return ChatResult(generations=[ChatGeneration(message=AIMessage(content=content))])


def get_chat_model(fake: bool = False) -> BaseChatModel:
    load_dotenv()
    if fake:
        return FakeStudyChatModel()

    model_name = os.getenv("OPENAI_MODEL", "gpt-4.1-mini")
    return ChatOpenAI(model=model_name, temperature=0.2)
