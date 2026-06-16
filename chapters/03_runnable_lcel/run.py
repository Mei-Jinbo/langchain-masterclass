from __future__ import annotations

import argparse

from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate

from common.display import print_markdown, print_title
from common.models import get_chat_model


def main() -> None:
    # term 是本章要解释的 LangChain 术语。
    parser = argparse.ArgumentParser()
    parser.add_argument("term", nargs="?", default="Runnable")
    parser.add_argument("--fake", action="store_true")
    args = parser.parse_args()

    print_title("03 Runnable 与 LCEL", "prompt | model | parser")

    # from_template 适合只有一条用户消息的简单场景。
    # 如果需要 system/user 多角色消息，可以使用上一章的 from_messages。
    prompt = ChatPromptTemplate.from_template(
        "请用“定义 / 为什么重要 / 小例子”三段解释 LangChain 术语：{term}"
    )

    # StrOutputParser 会把 AIMessage 转成普通字符串。
    # 这样后续代码不需要关心 response.content 这类消息对象细节。
    chain = prompt | get_chat_model(fake=args.fake) | StrOutputParser()

    # LCEL 链同样使用 invoke 运行；输入变量仍然是字典。
    print_markdown(chain.invoke({"term": args.term}))


if __name__ == "__main__":
    main()
