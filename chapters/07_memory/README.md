# 07 Memory 与多轮对话

本章目标：让 Agent 在同一个 `thread_id` 中保留对话历史。

## Memory 的本质

短期记忆不是让模型“真的记住你”，而是由框架保存会话状态，并在下一轮调用时把相关历史带回来。

LangChain Agent 基于 LangGraph，使用 checkpointer 可以保存对话检查点。本章使用内存版 `InMemorySaver`，程序结束后记忆会消失。

## 运行

```bash
python3 chapters/07_memory/run.py --fake
```

## 练习

把第二轮问题改成“那我第一步应该做什么？”，观察模型是否能结合第一轮主题。
