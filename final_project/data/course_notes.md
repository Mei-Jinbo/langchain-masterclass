# LangChain 课程知识库

## Prompt

Prompt 是给模型的任务说明。好的 Prompt 会明确角色、上下文、约束和输出格式。

## Runnable

Runnable 是 LangChain 的可组合单元。常见链路是 prompt -> model -> parser。

## Tool Calling

Tool Calling 让模型调用外部函数。工具适合做确定性任务，例如计算、搜索、读文件、查数据库。

## RAG

RAG 的完整流程是加载资料、切分片段、检索相关内容、把内容放进 Prompt、让模型基于资料回答。

## Agent

Agent 是模型加工具循环。模型根据任务判断是否调用工具，并基于工具结果继续行动，直到任务完成。

## Memory

短期记忆通常由 checkpointer 保存对话状态。同一个 thread_id 可以延续多轮对话。

## Streaming

Streaming 可以把中间状态逐步显示给用户，适合耗时较长的 Agent 任务。
