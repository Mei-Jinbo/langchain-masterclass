# 03 Runnable 与 LCEL

本章目标：理解 LangChain Expression Language，也就是常见的 `prompt | model | parser` 写法。

## 核心概念

`|` 不是魔法，它表示把前一步的输出交给后一步：

```python
chain = prompt | model | parser
```

这让 LLM 应用变成可组合的管道。你可以替换模型、替换解析器、插入日志或分支。

## 运行

```bash
python3 chapters/03_runnable_lcel/run.py --fake "RAG"
```

## 练习

把输出解析器从 `StrOutputParser` 去掉，观察返回对象有什么区别。
