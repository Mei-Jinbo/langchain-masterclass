# LangChain Masterclass: 从小白到 Agent 项目实战

这是一个面向初学者的 LangChain 教学仓库。课程按章节递进，每章都有详细讲解、可运行代码和练习任务，最后会完成一个完整的“学习助手机器人” Agent 项目。

本项目使用 LangChain 1.x 的核心写法：`create_agent`、标准消息格式、工具调用、结构化输出、流式输出、短期记忆与本地检索。课程设计参考了 LangChain 官方文档中对 `create_agent`、工具、消息和 Agent harness 的当前说明。

## 你会学到什么

- LLM 应用的基本结构：模型、消息、提示词、输出
- LangChain 的核心抽象：Runnable、Prompt、Tool、Agent
- 如何把普通 Python 函数变成 Agent 可调用工具
- 如何做结构化输出，让模型返回可靠 JSON/Pydantic 对象
- 如何构建一个本地知识库检索流程
- 如何加入短期记忆、流式输出和调试追踪
- 如何完成一个可运行的 Agent CLI 项目

## 快速开始

```bash
cd langchain-masterclass
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
cp .env.example .env
```

如果你要运行真实模型示例，请在 `.env` 中填入 `OPENAI_API_KEY`。

很多基础示例提供了 `--fake` 模式，不需要 API Key：

```bash
python3 chapters/01_first_llm/run.py --fake
python3 chapters/04_tools/run.py --fake
python3 final_project/run.py --fake "帮我制定一个 LangChain 学习计划"
```

## 课程路线

| 章节 | 主题 | 目标 |
| --- | --- | --- |
| 00 | 环境准备 | 创建虚拟环境、配置 API Key、理解项目结构 |
| 01 | 第一次调用模型 | 理解消息、模型返回值和最小调用链 |
| 02 | Prompt 工程入门 | 用模板稳定控制输入和输出风格 |
| 03 | Runnable 与 LCEL | 把 Prompt、模型、解析器串成管道 |
| 04 | Tools 工具调用 | 把 Python 函数交给模型使用 |
| 05 | 结构化输出 | 用 Pydantic 获得稳定数据对象 |
| 06 | RAG 本地知识库 | 切分文档、检索片段、生成答案 |
| 07 | Memory 与多轮对话 | 让 Agent 在同一线程中记住上下文 |
| 08 | Streaming 与可观测性 | 显示中间过程，接入 LangSmith |
| 09 | Agent 设计模式 | 规划、工具边界、错误恢复与安全 |
| 10 | 最终项目 | 完成一个学习助手机器人 Agent |

## 仓库结构

```text
chapters/           每章讲义和可运行代码
final_project/      最终 Agent 项目
src/common/         课程共用工具
tests/              基础测试
```

## 推荐学习方式

1. 先读每章的 `README.md`，确认你知道本章要解决什么问题。
2. 运行本章的 `run.py --fake`，观察输入和输出。
3. 填好 API Key 后运行真实模型版本。
4. 完成本章练习，再看下一章。
5. 最后进入 `final_project/`，从 CLI 到代码结构完整走一遍。

## 版本说明

LangChain 变化很快。本仓库以 2026-06-16 可查的官方文档为基准，使用 `langchain.agents.create_agent` 作为 Agent 主入口。
