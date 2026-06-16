# 17 Tool Security 工具安全与权限

本章目标：学习如何给 Agent 工具加权限边界。

## 为什么工具权限重要

Agent 一旦能调用工具，就可能影响真实世界。搜索资料风险很低，写文件风险中等，删除数据、发消息、转账则风险很高。

安全策略不是让 Agent “不要犯错”这么简单，而是让系统层面限制它能做什么。

## 背景知识

工具安全通常包括：

- allowlist：只允许调用明确开放的工具。
- risk level：给工具标注风险等级。
- approval：高风险工具必须人工确认。
- audit：记录谁在什么时候触发了什么动作。
- sandbox：工具执行在受限环境中。

## 本章代码路线

1. 定义 `ToolPolicy`。
2. 给工具设置风险等级。
3. 判断工具是否允许执行。
4. 对高风险工具返回审批要求。

## 运行

```bash
python3 chapters/17_tool_security_permissions/run.py delete_data
python3 chapters/17_tool_security_permissions/run.py search_course_notes
```

## 练习

增加一个 `role` 参数，让 admin 可以执行更多工具，learner 只能执行低风险工具。
