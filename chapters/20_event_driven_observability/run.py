from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from uuid import uuid4

from common.display import console, print_title


@dataclass(frozen=True)
class AgentEvent:
    """Agent 执行过程中的结构化事件。"""

    event_type: str
    trace_id: str
    payload: dict[str, str]
    timestamp: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())


class EventLog:
    """教学用内存事件日志；生产环境可替换成数据库或日志平台。"""

    def __init__(self) -> None:
        self._events: list[AgentEvent] = []

    def append(self, event: AgentEvent) -> None:
        self._events.append(event)

    def by_trace(self, trace_id: str) -> list[AgentEvent]:
        return [event for event in self._events if event.trace_id == trace_id]


def simulate_agent_run(log: EventLog, question: str) -> str:
    trace_id = str(uuid4())
    log.append(AgentEvent("request.received", trace_id, {"question": question}))
    log.append(AgentEvent("route.planned", trace_id, {"intent": "plan"}))
    log.append(AgentEvent("tool.completed", trace_id, {"tool": "search_course_notes"}))
    log.append(AgentEvent("response.completed", trace_id, {"status": "ok"}))
    return trace_id


def main() -> None:
    print_title("20 事件驱动与可观测架构", "trace_id + 结构化事件 + 可回放轨迹")
    log = EventLog()
    trace_id = simulate_agent_run(log, "帮我制定 RAG 学习计划")
    for event in log.by_trace(trace_id):
        console.print(event)


if __name__ == "__main__":
    main()
