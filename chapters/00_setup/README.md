# 00 环境准备

本章目标是把学习环境搭好，并理解这个仓库的运行方式。很多初学者学习 LangChain 时卡住，不是因为概念太难，而是因为 Python 环境、依赖安装、API Key 和运行入口没有理顺。本章先把这些地基打稳。

## 核心概念

LangChain 不是一个“神秘的 AI 黑盒”，它更像一组拼装 LLM 应用的积木。你可以把一个 LLM 应用拆成这些部分：

- 模型：负责理解和生成文本。
- 消息：你和模型之间的对话记录。
- Prompt：把用户输入整理成更稳定的模型指令。
- Tool：模型可以调用的外部能力，比如查资料、算数、读文件。
- Agent：模型加工具循环，让模型决定下一步调用什么工具。

## 背景知识

传统 Web 应用通常是“用户请求 -> 后端逻辑 -> 数据库 -> 返回结果”。LLM 应用多了一个不确定性很强的模型环节，所以工程上要额外关注：

- 输入是否清晰：Prompt 不清楚，模型很容易跑偏。
- 输出是否可控：自然语言适合人读，但程序更喜欢结构化数据。
- 外部能力是否可靠：计算、搜索、数据库查询应该交给工具，不应该靠模型猜。
- 调试是否方便：Agent 可能有多步工具调用，需要能看到中间过程。

这个仓库会从最小模型调用开始，逐步引入这些工程能力。

## 环境安装

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
cp .env.example .env
```

如果你没有 API Key，也可以先运行支持 `--fake` 的示例。

## 项目运行方式

示例代码默认从仓库根目录运行，例如：

```bash
python3 chapters/01_first_llm/run.py --fake
```

`--fake` 表示使用本项目内置的离线模型，不会访问真实 API。它不会真的理解问题，但可以帮助你先熟悉程序结构、命令行参数和输出形式。

## 检查环境

```bash
python3 chapters/00_setup/check_env.py
```

看到 Python 版本、LangChain 安装状态和环境变量提示，就说明可以进入下一章了。

## 常见问题

- `python: command not found`：在 macOS 上通常使用 `python3`。
- `ModuleNotFoundError`：通常说明还没有运行 `pip install -e ".[dev]"`。
- `OPENAI_API_KEY 未配置`：只影响真实模型调用，不影响带 `--fake` 的示例。
