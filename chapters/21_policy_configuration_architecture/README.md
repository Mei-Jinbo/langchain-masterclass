# 21 策略与配置架构

本章目标：把 Agent 的策略从 Prompt 和代码中抽离出来，形成可管理的配置层。

## 为什么需要策略配置

真实 Agent 会遇到很多“规则”：

- 哪些工具能自动执行？
- 哪些工具必须审批？
- 不同用户能使用哪些模型？
- 单次请求最多允许多少工具调用？
- RAG 最多塞多少上下文？
- 生产环境是否必须启用 tracing？

如果这些规则散落在 Prompt 和工具代码里，后期会很难维护。策略配置层可以把规则集中起来。

## 策略配置适合管理什么

- 工具 allowlist
- 风险等级
- 模型选择
- token / 成本预算
- 最大重试次数
- 上下文预算
- 人工审批规则
- 环境差异配置

## 反模式

- 把权限规则写进 system prompt。
- 每个工具自己判断一套权限。
- 开发、测试、生产环境共享同一组危险配置。
- 改策略必须改代码、重新发布。

## 本章代码路线

1. 定义 `AgentPolicy`。
2. 根据环境生成默认策略。
3. 判断工具是否可自动执行。
4. 输出策略决策。

## 运行

```bash
python3 chapters/21_policy_configuration_architecture/run.py
python3 chapters/21_policy_configuration_architecture/run.py --env production --tool save_plan
```

## 练习

增加 `max_tool_calls` 字段，并在生产环境设置更保守的默认值。
