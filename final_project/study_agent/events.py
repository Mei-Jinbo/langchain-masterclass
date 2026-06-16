from __future__ import annotations

from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from uuid import uuid4


@dataclass(frozen=True)
class AgentEvent:
    """最终项目的结构化事件，用于 trace、审计和回放。"""

    event_type: str
    trace_id: str
    payload: dict[str, str]
    timestamp: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())

    def to_dict(self) -> dict[str, object]:
        return asdict(self)


class EventLog:
    """内存事件日志；真实部署可替换成日志平台或数据库。"""

    def __init__(self) -> None:
        self._events: list[AgentEvent] = []

    def new_trace_id(self) -> str:
        return str(uuid4())

    def append(self, event_type: str, trace_id: str, payload: dict[str, str]) -> None:
        self._events.append(AgentEvent(event_type, trace_id, payload))

    def by_trace(self, trace_id: str) -> list[AgentEvent]:
        return [event for event in self._events if event.trace_id == trace_id]
