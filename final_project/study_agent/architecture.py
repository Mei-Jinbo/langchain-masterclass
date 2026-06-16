from __future__ import annotations

from dataclasses import dataclass


LAYER_ORDER = {
    "interface": 4,
    "orchestration": 3,
    "capability": 2,
    "policy": 2,
    "infrastructure": 1,
}


@dataclass(frozen=True)
class Component:
    """最终项目中的架构组件。"""

    name: str
    layer: str
    responsibility: str


@dataclass(frozen=True)
class Dependency:
    """组件依赖关系，用于检查架构边界。"""

    source: str
    target: str


def project_components() -> dict[str, Component]:
    return {
        "cli": Component("cli", "interface", "接收命令行输入并展示结果"),
        "agent": Component("agent", "orchestration", "创建 LangChain Agent 并定义工作策略"),
        "router": Component("router", "orchestration", "识别意图、主题和工具计划"),
        "tools": Component("tools", "capability", "暴露 Agent 可调用能力"),
        "retriever": Component("retriever", "capability", "检索本地课程知识库"),
        "approvals": Component("approvals", "policy", "控制高风险动作的人工确认"),
        "evaluator": Component("evaluator", "capability", "运行最小回归评估"),
        "health": Component("health", "infrastructure", "检查运行配置和观测状态"),
        "course_notes": Component("course_notes", "infrastructure", "存放课程知识库内容"),
    }


def project_dependencies() -> list[Dependency]:
    return [
        Dependency("cli", "agent"),
        Dependency("cli", "router"),
        Dependency("cli", "approvals"),
        Dependency("cli", "evaluator"),
        Dependency("cli", "health"),
        Dependency("agent", "tools"),
        Dependency("agent", "approvals"),
        Dependency("tools", "retriever"),
        Dependency("retriever", "course_notes"),
    ]


def find_layer_violations(
    components: dict[str, Component] | None = None,
    dependencies: list[Dependency] | None = None,
) -> list[str]:
    components = components or project_components()
    dependencies = dependencies or project_dependencies()
    violations: list[str] = []

    for dependency in dependencies:
        source = components[dependency.source]
        target = components[dependency.target]
        if LAYER_ORDER[source.layer] < LAYER_ORDER[target.layer]:
            violations.append(
                f"{source.name}({source.layer}) 不应依赖 {target.name}({target.layer})"
            )

    return violations


def architecture_report() -> dict[str, object]:
    components = project_components()
    return {
        "layers": sorted({component.layer for component in components.values()}),
        "component_count": len(components),
        "dependency_count": len(project_dependencies()),
        "violations": find_layer_violations(components, project_dependencies()),
    }
