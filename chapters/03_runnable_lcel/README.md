# 03 Runnable 与 LCEL

本章目标：理解 LangChain Expression Language，也就是常见的 `prompt | model | parser` 写法。

## 核心概念

`|` 不是魔法，它表示把前一步的输出交给后一步：

```python
chain = prompt | model | parser
```

这让 LLM 应用变成可组合的管道。你可以替换模型、替换解析器、插入日志或分支。

## 背景知识

LangChain 里的很多对象都实现了 Runnable 接口。你可以把 Runnable 理解成“能被 invoke 的步骤”。Prompt、模型、输出解析器、甚至你自己写的函数，都可以成为流程中的一个节点。

LCEL 的好处是让复杂应用保持可读：

- 单步调试：每个节点都可以单独运行。
- 灵活替换：换模型不需要重写整条链。
- 易于组合：小链可以组成大链。
- 支持批处理和流式输出：同一套接口可以扩展到更多运行方式。

## 本章代码路线

1. Prompt 负责把 `term` 变成一组消息。
2. Model 负责生成回复。
3. `StrOutputParser` 把模型消息对象转换成字符串。

## 运行

```bash
python3 chapters/03_runnable_lcel/run.py --fake "RAG"
```

## 练习

把输出解析器从 `StrOutputParser` 去掉，观察返回对象有什么区别。

## 常见误区

`|` 不是 Python 原生管道的复制品，而是 LangChain 对 Runnable 做的组合语法。它读起来很像 Unix pipeline，但传递的是 LangChain 对象和运行上下文。
