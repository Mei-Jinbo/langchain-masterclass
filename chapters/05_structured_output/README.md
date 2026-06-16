# 05 结构化输出

本章目标：让模型返回可验证的数据对象，而不是一段难以解析的自然语言。

## 什么时候需要结构化输出

当模型输出要进入程序下一步时，就应该优先使用结构化输出。例如：

- 生成待办事项列表。
- 抽取客户信息。
- 判断内容分类。
- 生成 Agent 的执行计划。

LangChain 的 `create_agent(..., response_format=YourSchema)` 可以让最终结果匹配 Pydantic schema。

## 运行

```bash
python3 chapters/05_structured_output/run.py "我要三天学会 LangChain Agent"
```

说明：本章真实结构化输出依赖支持结构化响应的模型，因此没有 `--fake`。

## 练习

给 `StudyPlan` 加一个字段 `risk: str`，让模型指出学习计划最大的风险。
