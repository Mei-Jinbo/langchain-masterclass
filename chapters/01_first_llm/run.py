from __future__ import annotations

import argparse

from langchain_core.messages import HumanMessage, SystemMessage

from common.display import print_markdown, print_title
from common.models import get_chat_model


def main() -> None:
    # argparse 让这个示例可以从终端接收问题。
    # nargs="?" 表示 question 是可选参数；不传时使用 default。
    parser = argparse.ArgumentParser()
    parser.add_argument("question", nargs="?", default="用三句话解释 LangChain 是什么")
    parser.add_argument("--fake", action="store_true", help="Use deterministic local fake model")
    args = parser.parse_args()

    print_title("01 第一次调用模型", "消息 -> 模型 -> 回复")

    # get_chat_model 封装了模型选择逻辑：
    # --fake 使用离线模型；否则读取 .env 中的 OPENAI_MODEL 和 OPENAI_API_KEY。
    model = get_chat_model(fake=args.fake)

    # 聊天模型接收的是消息列表，而不是单个字符串。
    # SystemMessage 用来设定长期规则，HumanMessage 表示本轮用户输入。
    response = model.invoke(
        [
            SystemMessage(content="你是一个擅长给初学者讲清楚复杂概念的老师。"),
            HumanMessage(content=args.question),
        ]
    )

    # response 是一个 AIMessage 对象；真正的文本内容在 .content 字段中。
    print_markdown(str(response.content))


if __name__ == "__main__":
    main()
