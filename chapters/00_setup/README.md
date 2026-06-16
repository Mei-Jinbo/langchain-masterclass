# 00 环境准备

本章目标是把学习环境搭好，并理解这个仓库的运行方式。

## 核心概念

LangChain 不是一个“神秘的 AI 黑盒”，它更像一组拼装 LLM 应用的积木：

- 模型：负责理解和生成文本。
- 消息：你和模型之间的对话记录。
- Prompt：把用户输入整理成更稳定的模型指令。
- Tool：模型可以调用的外部能力，比如查资料、算数、读文件。
- Agent：模型加工具循环，让模型决定下一步调用什么工具。

## 环境安装

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
cp .env.example .env
```

如果你没有 API Key，也可以先运行支持 `--fake` 的示例。

## 检查环境

```bash
python3 chapters/00_setup/check_env.py
```

看到 Python 版本、LangChain 安装状态和环境变量提示，就说明可以进入下一章了。
