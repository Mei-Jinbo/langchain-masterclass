# 最终项目：LangChain 学习助手机器人

这个项目会把前面章节组合起来，完成一个可运行的 Agent CLI。

## 功能

- 根据问题检索本地课程知识库。
- 根据学习目标生成分阶段计划。
- 估算学习时间。
- 生成练习题。
- 支持真实模型，也支持 `--fake` 离线演示。

## 运行

```bash
python3 final_project/run.py --fake "我想用一周学会 LangChain Agent，应该怎么安排？"
```

安装为可执行命令后也可以运行：

```bash
study-agent --fake "帮我学习 RAG 和 Tool Calling"
```

## 代码结构

```text
study_agent/
  agent.py       创建 LangChain Agent
  cli.py         命令行入口
  retriever.py   本地知识库检索
  tools.py       Agent 可调用工具
data/
  course_notes.md
```

## 进阶挑战

1. 把关键词检索替换成向量检索。
2. 给用户资料加长期记忆。
3. 给 Agent 增加“保存学习计划到 Markdown 文件”的工具。
4. 接入 LangSmith，观察每一次工具调用。
