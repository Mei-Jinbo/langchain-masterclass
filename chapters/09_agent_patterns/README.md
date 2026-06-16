# 09 Agent 设计模式

本章目标：从“会写 Agent”进阶到“会设计 Agent”。

## 好 Agent 的四个原则

1. 工具边界清晰：每个工具只做一件事，输入输出可预测。
2. Prompt 明确任务策略：告诉 Agent 什么时候检索、什么时候计算、什么时候承认不知道。
3. 状态尽量少：只保存完成任务需要的信息。
4. 失败路径可恢复：工具报错时返回可理解的信息，而不是直接崩溃。

## 本章示例

我们做一个小型学习规划 Agent，它有两个工具：

- `lookup_topic`：查询课程主题说明。
- `estimate_minutes`：估算学习时间。

这正是最终项目的缩小版。

## 运行

```bash
python3 chapters/09_agent_patterns/run.py --fake
python3 chapters/09_agent_patterns/run.py "帮我规划 RAG 和 Tool Calling 的学习顺序"
```
