# 04 Tools 工具调用

本章目标：把普通 Python 函数变成模型可调用的工具。

## 为什么 Agent 需要工具

模型擅长语言推理，但不擅长确定性动作，比如精确计算、读取业务数据库、调用内部 API。工具就是把这些能力暴露给模型。

一个好工具应该：

- 名字清晰。
- 参数简单。
- docstring 明确说明什么时候使用。
- 返回值尽量短而结构化。

## 运行

```bash
python3 chapters/04_tools/run.py --fake
python3 chapters/04_tools/run.py "计算 18.5 * 23，再解释结果" 
```

## 练习

新增一个 `word_count(text: str)` 工具，让 Agent 可以统计文本字数。
