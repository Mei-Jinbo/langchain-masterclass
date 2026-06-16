from __future__ import annotations

import os
import sys

from dotenv import load_dotenv
from rich.table import Table

from common.display import console, print_title


def main() -> None:
    # load_dotenv 会读取仓库根目录下的 .env 文件。
    # 这样 API Key 不需要写进代码，也不会被误提交到 GitHub。
    load_dotenv()
    print_title("00 环境准备", "检查 Python、LangChain 和 API Key 配置")

    # Rich 的 Table 只负责美化输出；它不影响 LangChain 的核心逻辑。
    table = Table("项目", "状态")
    table.add_row("Python", sys.version.split()[0])

    try:
        # 这里用 try/except 是为了给初学者一个更友好的错误提示。
        # 如果直接 import 失败，终端会显示一大段堆栈，不利于定位问题。
        import langchain

        table.add_row("LangChain", getattr(langchain, "__version__", "installed"))
    except ImportError:
        table.add_row("LangChain", "未安装，请运行 pip install -e \".[dev]\"")

    # 环境变量只显示是否存在，不打印真实 Key，避免泄露敏感信息。
    table.add_row("OPENAI_API_KEY", "已配置" if os.getenv("OPENAI_API_KEY") else "未配置")
    table.add_row("OPENAI_MODEL", os.getenv("OPENAI_MODEL", "gpt-4.1-mini"))

    console.print(table)


if __name__ == "__main__":
    main()
