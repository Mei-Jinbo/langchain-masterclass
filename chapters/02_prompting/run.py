from __future__ import annotations

import argparse

from langchain_core.prompts import ChatPromptTemplate

from common.display import print_markdown, print_title
from common.models import get_chat_model


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("topic", nargs="?", default="LangChain 的 PromptTemplate")
    parser.add_argument("--fake", action="store_true")
    args = parser.parse_args()

    print_title("02 Prompt 工程入门", "把变量填进稳定的提示词结构")
    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", "你是 LangChain 课程讲师。回答要适合零基础学习者。"),
            (
                "user",
                "请解释：{topic}\n\n要求：\n1. 先用类比解释\n2. 再给一个代码应用场景\n3. 最后给一个练习题",
            ),
        ]
    )

    chain = prompt | get_chat_model(fake=args.fake)
    response = chain.invoke({"topic": args.topic})
    print_markdown(str(response.content))


if __name__ == "__main__":
    main()
