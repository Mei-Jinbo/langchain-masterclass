# 19 Agent 系统架构设计

本章目标：从“写一个 Agent”进阶到“设计一个可维护的 Agent 系统”。

## 为什么 Agent 需要架构

一个 Demo 可以只有一个 `run.py`，但真实 Agent 项目会很快膨胀：

- Prompt 越来越长。
- 工具越来越多。
- RAG 数据源越来越复杂。
- 用户会话和权限开始出现。
- 评估、日志、部署、成本监控都要接入。

如果没有架构边界，最后会变成一个巨大的“万能 Agent 文件”，很难测试、重构和上线。

## 推荐分层

一个生产级 Agent 系统可以按这些层拆分：

- Interface：CLI、HTTP API、Slack Bot、Web UI。
- Orchestration：Agent、工作流、路由、状态机。
- Capability：Tools、Retriever、Memory、Evaluator。
- Policy：权限、审批、模型选择、预算限制。
- Infrastructure：数据库、向量库、日志、trace、外部服务。

分层的目的不是制造复杂度，而是让每一层的职责明确。

## 依赖方向

推荐依赖方向：

```text
Interface -> Orchestration -> Capability -> Infrastructure
                         \-> Policy
```

不要让工具反过来调用 CLI，也不要让底层检索器知道用户界面长什么样。依赖方向越清晰，系统越容易替换组件。

## 常见反模式

- God Agent：所有 Prompt、工具、状态和业务规则都写在一个文件里。
- Tool Soup：几十个工具直接暴露给模型，没有分组、权限和路由。
- Hidden State：状态散落在全局变量里，难以复现问题。
- Prompt as Backend：把确定性业务规则写进 Prompt，而不是写成可测试代码。

## 本章代码路线

1. 定义架构层和组件。
2. 声明组件之间的依赖。
3. 检查是否存在反向依赖。
4. 输出架构报告。

## 运行

```bash
python3 chapters/19_agent_system_architecture/run.py
```

## 练习

给架构图增加 `MemoryStore` 和 `VectorStore`，并检查它们应该属于哪一层。
