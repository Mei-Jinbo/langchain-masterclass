# 06 RAG 本地知识库

本章目标：理解 Retrieval-Augmented Generation，也就是“先检索，再让模型基于资料回答”。

## RAG 解决什么问题

模型的知识可能过期，也不知道你的私有资料。RAG 的思路是：

1. 把资料切成小片段。
2. 根据问题检索相关片段。
3. 把片段塞进 Prompt。
4. 要求模型只基于片段回答。

本章为了降低依赖，先用一个简单关键词检索器。真实项目可以替换成向量数据库。

## 运行

```bash
python3 chapters/06_rag/run.py --fake "Agent 和 Chain 有什么区别"
```

## 练习

把 `knowledge_base.txt` 加入更多课程内容，然后问一个新问题。
