from __future__ import annotations

import argparse

from langchain_core.messages import HumanMessage, SystemMessage

from common.display import print_markdown, print_title
from common.models import get_chat_model


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("question", nargs="?", default="用三句话解释 LangChain 是什么")
    parser.add_argument("--fake", action="store_true", help="Use deterministic local fake model")
    args = parser.parse_args()

    print_title("01 第一次调用模型", "消息 -> 模型 -> 回复")
    model = get_chat_model(fake=args.fake)
    response = model.invoke(
        [
            SystemMessage(content="你是一个擅长给初学者讲清楚复杂概念的老师。"),
            HumanMessage(content=args.question),
        ]
    )
    print_markdown(str(response.content))


if __name__ == "__main__":
    main()
