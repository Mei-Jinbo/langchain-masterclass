# 22 伸缩与可靠性架构

本章目标：理解 Agent 服务上线后如何面对延迟、成本、失败和流量波动。

## Agent 的可靠性挑战

Agent 比普通服务更容易出现长尾问题：

- 模型响应慢。
- 工具调用失败。
- 检索结果为空。
- 模型重复调用工具。
- 外部 API 限流。
- 单次请求 token 成本过高。

可靠性设计不是“永不失败”，而是失败时可控、可恢复、可观测。

## 关键设计

- Timeout：每个工具和模型调用都要有超时。
- Retry：只对可重试错误重试，避免重复执行高风险动作。
- Circuit Breaker：外部服务连续失败时短时间熔断。
- Budget Guard：限制 token、工具次数和总成本。
- Fallback：检索失败时给出降级回答或追问。
- Idempotency：写操作要避免重复执行。

## 本章代码路线

1. 定义 `ReliabilityBudget`。
2. 在每次工具调用前检查预算。
3. 模拟预算消耗。
4. 输出是否允许继续执行。

## 运行

```bash
python3 chapters/22_scaling_reliability_architecture/run.py
```

## 练习

增加 `remaining_tokens` 字段，并在 token 不足时拒绝继续调用模型。
