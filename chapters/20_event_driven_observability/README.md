# 20 事件驱动与可观测架构

本章目标：学习如何用事件日志描述 Agent 的执行过程，让系统可调试、可审计、可回放。

## 为什么需要事件

Agent 执行不是一次普通函数调用。它可能经历：

- 收到用户请求。
- 路由到某种任务类型。
- 检索知识库。
- 调用工具。
- 等待人工确认。
- 生成最终回答。

如果只保存最终回答，线上问题几乎无法复盘。事件日志能记录“发生了什么、什么时候发生、输入输出是什么”。

## 事件设计原则

一个事件通常包含：

- `event_type`：发生了什么。
- `trace_id`：属于哪一次请求。
- `payload`：关键数据。
- `timestamp`：发生时间。

事件不应该保存敏感信息，例如完整 API Key、隐私数据、未脱敏用户资料。

## 常见事件

- `request.received`
- `route.planned`
- `tool.started`
- `tool.completed`
- `approval.requested`
- `approval.granted`
- `response.completed`
- `error.raised`

## 本章代码路线

1. 定义 `AgentEvent`。
2. 创建内存事件日志。
3. 模拟一次 Agent 执行。
4. 按 trace_id 查询事件轨迹。

## 运行

```bash
python3 chapters/20_event_driven_observability/run.py
```

## 练习

给事件增加 `duration_ms` 字段，记录工具调用耗时。
