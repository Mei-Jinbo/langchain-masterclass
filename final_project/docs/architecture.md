# Final Project Architecture

本文件描述 `final_project` 的架构设计。它不是一个大型生产系统，但已经保留了生产级 Agent 常见的边界：接口层、编排层、能力层、策略层和基础设施层。

## 分层

```text
Interface
  cli.py

Orchestration
  agent.py
  router.py

Capability
  tools.py
  retriever.py
  evaluator.py
  context.py

Policy
  approvals.py
  policy.py
  reliability.py

Infrastructure
  health.py
  events.py
  data/course_notes.md
```

## 依赖原则

- Interface 可以调用 Orchestration、Policy 和 Capability 的公开入口。
- Orchestration 可以调用 Capability 和 Policy。
- Capability 不应该知道 CLI 或具体 UI。
- Infrastructure 不应该反向依赖上层业务。
- Policy 尽量保持纯函数和数据结构，方便测试。

## 关键架构决策

- 工具返回统一 JSON：让 Agent 能区分成功、失败和下一步动作。
- 写文件动作需要人工确认：避免 Agent 自动执行外部副作用。
- 评估器和健康检查独立于模型：没有 API Key 时也能运行。
- 路由器不替代 Agent：它只提供可解释的前置计划，最终回答仍由 Agent 完成。
- 事件日志使用内存实现：教学阶段保持轻量，生产可替换成持久化日志。

## 运行架构检查

```bash
python3 final_project/run.py architecture
python3 final_project/run.py policy save_plan --env production
python3 final_project/run.py budget
```

## 演进路线

1. 把 `EventLog` 替换成数据库或日志平台。
2. 把 `policy.py` 接入 YAML/JSON 配置。
3. 把 `ReliabilityBudget` 接入真实 token 和成本统计。
4. 把 `retriever.py` 替换成向量检索。
5. 把 CLI 接入 FastAPI 或 Web UI。
