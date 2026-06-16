from __future__ import annotations

from rich.console import Console
from rich.markdown import Markdown
from rich.panel import Panel

console = Console()


def print_title(title: str, subtitle: str = "") -> None:
    # 统一章节标题样式，让每个示例运行时都能快速看出当前位置。
    body = title if not subtitle else f"{title}\n[dim]{subtitle}[/dim]"
    console.print(Panel.fit(body, border_style="cyan"))


def print_markdown(text: str) -> None:
    # 模型输出通常包含 Markdown；用 Rich 渲染后更接近真实应用展示效果。
    console.print(Markdown(text))
