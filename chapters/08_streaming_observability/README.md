# 08 Streaming 与可观测性

本章目标：让用户看到 Agent 的中间过程，并了解如何接入 LangSmith。

## 为什么需要 Streaming

Agent 可能会经历多步推理和工具调用。如果只等最终结果，用户会觉得程序卡住。Streaming 可以逐步显示状态。

## LangSmith

在 `.env` 中设置：

```bash
LANGSMITH_TRACING=true
LANGSMITH_API_KEY=...
LANGSMITH_PROJECT=langchain-masterclass
```

之后运行示例，LangSmith 会记录调用链，方便你调试 prompt、工具输入和模型输出。

## 运行

```bash
python3 chapters/08_streaming_observability/run.py --fake
```
