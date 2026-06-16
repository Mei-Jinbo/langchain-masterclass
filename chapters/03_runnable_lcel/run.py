from __future__ import annotations

import argparse

from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate

from common.display import print_markdown, print_title
from common.models import get_chat_model


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("term", nargs="?", default="Runnable")
    parser.add_argument("--fake", action="store_true")
    args = parser.parse_args()

    print_title("03 Runnable 与 LCEL", "prompt | model | parser")
    prompt = ChatPromptTemplate.from_template(
        "请用“定义 / 为什么重要 / 小例子”三段解释 LangChain 术语：{term}"
    )
    chain = prompt | get_chat_model(fake=args.fake) | StrOutputParser()
    print_markdown(chain.invoke({"term": args.term}))


if __name__ == "__main__":
    main()
