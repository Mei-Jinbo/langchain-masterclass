from __future__ import annotations

import argparse

from langchain_core.prompts import ChatPromptTemplate

from common.display import print_markdown, print_title
from common.models import get_chat_model


def main() -> None:
    # 本章把用户输入称为 topic，因为我们要围绕某个主题生成解释。
    parser = argparse.ArgumentParser()
    parser.add_argument("topic", nargs="?", default="LangChain 的 PromptTemplate")
    parser.add_argument("--fake", action="store_true")
    args = parser.parse_args()

    print_title("02 Prompt 工程入门", "把变量填进稳定的提示词结构")

    # ChatPromptTemplate 可以同时管理 system/user 等多种消息。
    # {topic} 是占位符，真正运行时由 chain.invoke 的字典填入。
    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", "你是 LangChain 课程讲师。回答要适合零基础学习者。"),
            (
                "user",
                "请解释：{topic}\n\n要求：\n1. 先用类比解释\n2. 再给一个代码应用场景\n3. 最后给一个练习题",
            ),
        ]
    )

    # LCEL 中的 | 表示“把前一步输出交给后一步”。
    # 这里 prompt 会先生成消息列表，然后交给模型。
    chain = prompt | get_chat_model(fake=args.fake)

    # invoke 的入参 key 必须和 Prompt 模板中的变量名一致。
    response = chain.invoke({"topic": args.topic})
    print_markdown(str(response.content))


if __name__ == "__main__":
    main()
