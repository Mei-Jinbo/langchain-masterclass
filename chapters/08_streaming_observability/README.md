# 08 Streaming 与可观测性

本章目标：让用户看到 Agent 的中间过程，并了解如何接入 LangSmith。

## 为什么需要 Streaming

Agent 可能会经历多步推理和工具调用。如果只等最终结果，用户会觉得程序卡住。Streaming 可以逐步显示状态。

## 背景知识

普通模型调用像“等外卖”：下单后只能等最终结果。Streaming 更像“看进度条”：模型生成内容或 Agent 状态变化时，程序可以马上把部分结果展示出来。

Streaming 的价值：

- 体验更好：用户不用盯着空白屏幕。
- 调试更方便：开发者能看到 Agent 到了哪一步。
- 更适合长任务：报告生成、资料分析、代码修改等任务可能需要较长时间。

可观测性则是另一个层面的问题。Agent 一旦接入工具，失败原因可能来自 Prompt、模型、工具参数、工具返回、状态保存等多个位置。LangSmith 可以记录调用链，帮助你定位问题。

## LangSmith

在 `.env` 中设置：

```bash
LANGSMITH_TRACING=true
LANGSMITH_API_KEY=...
LANGSMITH_PROJECT=langchain-masterclass
```

之后运行示例，LangSmith 会记录调用链，方便你调试 prompt、工具输入和模型输出。

## 本章代码路线

1. 创建普通 Agent。
2. 调用 `agent.stream(...)` 而不是 `agent.invoke(...)`。
3. 设置 `stream_mode="values"` 获取每次状态更新。
4. 打印最新消息内容。

## 运行

```bash
python3 chapters/08_streaming_observability/run.py --fake
```

## 常见误区

Streaming 不一定意味着模型“更快完成”，它只是更早把中间输出展示出来。真正的总耗时仍然取决于模型、工具和网络。
