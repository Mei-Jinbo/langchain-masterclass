# 最终项目：LangChain 学习助手机器人

这个项目会把前面章节组合起来，完成一个可运行的 Agent CLI。

## 项目背景

前面的章节分别学习了模型调用、Prompt、LCEL、工具、RAG、Memory 和 Streaming。真实项目不会把这些能力孤立使用，而是把它们组合成一个能完成具体任务的系统。

这个最终项目选择“学习助手机器人”作为主题，因为它同时需要：

- 解释概念：需要检索课程知识库。
- 制定计划：需要理解用户目标并估算时间。
- 生成练习：需要把抽象知识转成可执行任务。
- 多轮扩展：后续可以加入会话记忆和长期学习档案。

## 功能

- 根据问题检索本地课程知识库。
- 根据学习目标生成分阶段计划。
- 估算学习时间。
- 生成练习题。
- 预览 Agent 路由计划，展示意图、主题和工具步骤。
- 以人工确认方式保存学习计划到文件。
- 运行最小回归评估集。
- 输出部署健康检查报告。
- 支持真实模型，也支持 `--fake` 离线演示。

## 运行

```bash
python3 final_project/run.py ask --fake "我想用一周学会 LangChain Agent，应该怎么安排？"
```

安装为可执行命令后也可以运行：

```bash
study-agent ask --fake "帮我学习 RAG 和 Tool Calling"
```

进阶命令：

```bash
python3 final_project/run.py route "我想学习 RAG 和 Agent，并保存计划"
python3 final_project/run.py save-plan "# 学习计划\n\n1. 学 RAG\n2. 做 Agent" --output plan.md
python3 final_project/run.py save-plan "# 学习计划\n\n1. 学 RAG\n2. 做 Agent" --output plan.md --approve
python3 final_project/run.py evaluate
python3 final_project/run.py health
python3 final_project/run.py architecture
python3 final_project/run.py policy save_plan --env production
python3 final_project/run.py budget
python3 final_project/run.py trace-demo "帮我制定 RAG 学习计划"
```

## 代码结构

```text
study_agent/
  agent.py       创建 LangChain Agent
  architecture.py 架构组件和依赖边界检查
  approvals.py   Human-in-the-loop 人工确认
  cli.py         命令行入口
  context.py     上下文工程工具
  events.py      结构化事件日志
  evaluator.py   最小回归评估
  health.py      部署健康检查
  policy.py      策略配置和工具权限决策
  reliability.py 可靠性预算
  retriever.py   本地知识库检索
  router.py      意图识别和工具路由
  tool_result.py 统一工具返回格式
  tools.py       Agent 可调用工具
data/
  course_notes.md
```

## 运行流程

用户在终端输入问题后，程序大致经过这些步骤：

1. `cli.py` 接收命令行参数。
2. `agent.py` 创建带工具的 Agent。
3. Agent 根据系统提示词判断是否需要调用工具。
4. `tools.py` 暴露检索、估时、练习生成能力。
5. `retriever.py` 从本地课程笔记里找相关片段。
6. Agent 综合工具结果生成最终回答。

进阶流程还包括：

- `router.py` 在完整调用前预览意图和工具计划。
- `tool_result.py` 让工具成功和失败都返回统一 JSON。
- `approvals.py` 对保存文件等外部动作加入人工确认。
- `evaluator.py` 提供最小回归评估集。
- `health.py` 检查模型、API Key、Tracing 和运行环境。
- `architecture.py` 检查分层组件和依赖方向。
- `events.py` 用结构化事件记录请求轨迹。
- `policy.py` 把工具权限和环境差异抽离成配置策略。
- `reliability.py` 用预算限制工具次数和成本。

## 和前面章节的对应关系

- `agent.py` 对应第 04、07、09 章。
- `retriever.py` 对应第 06 章。
- `tools.py` 对应第 04 和第 09 章。
- `cli.py` 是把教学代码包装成真实可用程序的入口。
- `data/course_notes.md` 是最小知识库，后续可替换成数据库或向量库。
- `router.py`、`approvals.py`、`evaluator.py`、`health.py` 对应第 10-18 章的工程化能力。
- `architecture.py`、`events.py`、`policy.py`、`reliability.py` 对应第 19-22 章的架构设计能力。

## 设计取舍

这个项目故意保持轻量：

- 使用本地 Markdown 做知识库，避免初学者被数据库配置拦住。
- 使用关键词检索讲清楚 RAG 流程，后续可以替换成向量检索。
- 使用 CLI 而不是 Web UI，让注意力集中在 Agent 逻辑。
- 保留 `--fake` 模式，让没有 API Key 的读者也能理解运行路径。
- 架构模块都保持可离线测试，避免架构学习依赖真实模型调用。

## 架构文档

更多架构说明见：

- `docs/architecture.md`
- `docs/adr/0001-layered-agent-architecture.md`

## 进阶挑战

1. 把关键词检索替换成向量检索。
2. 给用户资料加长期记忆。
3. 给 Agent 增加“保存学习计划到 Markdown 文件”的工具。
4. 接入 LangSmith，观察每一次工具调用。
5. 增加一个 Web UI，把 CLI 输出展示成学习计划卡片。

## 继续进阶

完成这个项目后，建议继续学习 `chapters/10_tool_error_handling` 到 `chapters/14_production_deployment`。这些章节会把最终项目继续往工程化方向推进：

- 工具失败时如何给 Agent 可恢复信号。
- 多个工具如何做可解释编排。
- 写文件、发消息等动作如何加入人工确认。
- 如何用评估集防止 Prompt 或模型升级带来回归。
- 上线前需要检查哪些配置、观测、安全和成本问题。
