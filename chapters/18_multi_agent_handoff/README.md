# 18 Multi-Agent Handoff 多 Agent 分工

本章目标：理解什么时候需要多个 Agent，以及如何设计清晰的交接边界。

## 为什么要多 Agent

不是所有任务都适合一个 Agent 做到底。一个学习助手可以拆成：

- Tutor Agent：负责解释概念。
- Planner Agent：负责制定学习计划。
- Reviewer Agent：负责检查计划是否可执行。
- Coach Agent：负责生成练习和反馈。

多 Agent 的核心不是“越多越厉害”，而是让每个 Agent 的职责更窄、更容易评估。

## 背景知识

多 Agent 协作最容易出问题的是交接不清：上一个 Agent 没说清楚任务状态，下一个 Agent 就会重复工作或误解目标。

一个好的 handoff 应该包含：

- 任务目标
- 已完成内容
- 当前阻塞点
- 下一位 Agent 应该做什么
- 约束和风险

## 本章代码路线

1. 定义 `HandoffPacket`。
2. 用规则选择下一个 Agent。
3. 生成结构化交接包。
4. 输出交接结果。

## 运行

```bash
python3 chapters/18_multi_agent_handoff/run.py "帮我检查学习计划是否合理"
```

## 练习

增加一个 `debugger` Agent，专门处理运行报错和环境问题。
