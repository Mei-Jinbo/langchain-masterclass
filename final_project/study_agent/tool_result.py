from __future__ import annotations

import json
from dataclasses import asdict, dataclass


@dataclass(frozen=True)
class ToolResult:
    """统一工具返回格式，方便 Agent 理解成功、失败和下一步动作。"""

    ok: bool
    message: str
    data: dict[str, int | str | list[str]] | None = None
    next_action: str | None = None

    def to_json(self) -> str:
        # 工具返回字符串最通用；用 JSON 字符串保留结构化信息。
        return json.dumps(asdict(self), ensure_ascii=False)


def ok(message: str, data: dict[str, int | str | list[str]] | None = None) -> str:
    return ToolResult(ok=True, message=message, data=data).to_json()


def fail(message: str, next_action: str | None = None) -> str:
    return ToolResult(ok=False, message=message, next_action=next_action).to_json()
