# 01 第一次调用模型

本章目标：用最少代码完成一次聊天模型调用。

## 你要理解的事

LLM 应用的第一层抽象是“消息”。常见消息类型包括：

- `system`：设定模型身份、规则和边界。
- `user`：用户输入。
- `assistant`：模型回复。

一次模型调用通常就是：准备消息列表 -> 调用模型 -> 读取回复。

## 运行

```bash
python3 chapters/01_first_llm/run.py --fake
python3 chapters/01_first_llm/run.py "用一句话解释 LangChain"
```

## 练习

把 system message 改成“你是一个严格但友善的 Python 老师”，观察回复风格如何变化。
