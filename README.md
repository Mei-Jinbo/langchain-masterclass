# LangChain Masterclass: 从小白到 Agent 项目实战

这是一个面向初学者的 LangChain 教学仓库。课程按章节递进，每章都有详细讲解、可运行代码和练习任务，最后会完成一个完整的“学习助手机器人” Agent 项目。

本项目使用 LangChain 1.x 的核心写法：`create_agent`、标准消息格式、工具调用、结构化输出、流式输出、短期记忆与本地检索。课程设计参考了 LangChain 官方文档中对 `create_agent`、工具、消息和 Agent harness 的当前说明。

## 适合谁

本课程适合三类学习者：

- 没有 LangChain 经验，但会一点 Python，希望系统入门。
- 已经能调用大模型 API，但不知道如何把它变成真正应用。
- 想学习 Agent、RAG、工具调用和结构化输出，并完成一个完整项目。

如果你完全不会 Python，也可以先跟着 `--fake` 示例运行，理解整体流程；之后再补 Python 基础。

## 学习心智模型

学习 LangChain 最容易迷路的地方，是把它看成一个庞大的框架。更好的方式是按能力层逐步理解：

1. 模型调用：能把问题发给模型，拿到回答。
2. Prompt 管理：能稳定组织输入，减少模型跑偏。
3. 链式组合：能把多个步骤串成可维护流程。
4. 工具调用：能让模型使用外部确定性能力。
5. 检索增强：能让模型基于你的资料回答。
6. Agent：能让模型在工具和状态之间自主决策。

本仓库的章节就是按这条路径设计的。

## 你会学到什么

- LLM 应用的基本结构：模型、消息、提示词、输出
- LangChain 的核心抽象：Runnable、Prompt、Tool、Agent
- 如何把普通 Python 函数变成 Agent 可调用工具
- 如何做结构化输出，让模型返回可靠 JSON/Pydantic 对象
- 如何构建一个本地知识库检索流程
- 如何加入短期记忆、流式输出和调试追踪
- 如何完成一个可运行的 Agent CLI 项目
- 如何处理工具错误、多工具编排、人类确认、评估和生产部署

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
| Project | 最终项目 | 完成一个学习助手机器人 Agent |
| 10 | Tool 错误处理 | 设计稳定工具返回、输入校验和可恢复失败 |
| 11 | 多工具编排 | 把复杂任务拆成意图识别、主题抽取和工具计划 |
| 12 | Human-in-the-loop | 在高风险动作前加入人工确认 |
| 13 | Agent 评估 | 用评估集保护 Prompt、工具和检索行为 |
| 14 | 生产部署 | 梳理配置、观测、安全和回归测试清单 |

## 章节之间的关系

前几章看起来像独立小例子，但它们会在最终项目里合体：

- 第 01-03 章负责模型、Prompt 和 LCEL 基础。
- 第 04 章负责工具调用，是 Agent 能做事的基础。
- 第 05 章负责结构化输出，是结果进入程序下一步的基础。
- 第 06 章负责 RAG，是课程问答和知识库助手的基础。
- 第 07-08 章负责记忆、流式输出和调试体验。
- 第 09 章把这些能力整理成 Agent 设计原则。
- 第 10-14 章进入进阶工程区，重点是把 Agent 做稳定、可控、可评估、可上线。

## 进阶 Agent 开发路线

完成最终项目后，可以继续按下面的顺序学习进阶内容：

1. 先学 Tool 错误处理，因为工具质量决定 Agent 下限。
2. 再学多工具编排，把复杂任务拆成可观察的步骤。
3. 接着学 Human-in-the-loop，给高风险动作加安全阀。
4. 然后学 Agent 评估，用回归测试保护迭代质量。
5. 最后看生产部署清单，理解真实上线还缺哪些工程能力。

这部分内容假设你已经能写基础 Agent，目标是让你从“能跑 Demo”进阶到“能维护真实 Agent 应用”。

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

## 学习建议

- 先跑通，再理解：初学时不要一上来追求完美，先让示例输出结果。
- 每章只改一个点：比如只改 Prompt、只加一个工具、只换一个问题。
- 多观察输入输出：LangChain 应用的核心就是数据如何在步骤之间流动。
- 不要害怕看对象类型：`AIMessage`、`ToolMessage`、Pydantic 对象都是重要线索。

## 版本说明

LangChain 变化很快。本仓库以 2026-06-16 可查的官方文档为基准，使用 `langchain.agents.create_agent` 作为 Agent 主入口。
