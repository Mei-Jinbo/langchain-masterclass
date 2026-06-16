from __future__ import annotations

import os
import sys

from dotenv import load_dotenv
from rich.table import Table

from common.display import console, print_title


def main() -> None:
    load_dotenv()
    print_title("00 环境准备", "检查 Python、LangChain 和 API Key 配置")

    table = Table("项目", "状态")
    table.add_row("Python", sys.version.split()[0])

    try:
        import langchain

        table.add_row("LangChain", getattr(langchain, "__version__", "installed"))
    except ImportError:
        table.add_row("LangChain", "未安装，请运行 pip install -e \".[dev]\"")

    table.add_row("OPENAI_API_KEY", "已配置" if os.getenv("OPENAI_API_KEY") else "未配置")
    table.add_row("OPENAI_MODEL", os.getenv("OPENAI_MODEL", "gpt-4.1-mini"))

    console.print(table)


if __name__ == "__main__":
    main()
