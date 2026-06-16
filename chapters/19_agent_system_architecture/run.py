from __future__ import annotations

from dataclasses import dataclass

from common.display import console, print_title


LAYER_ORDER = {
    "interface": 4,
    "orchestration": 3,
    "capability": 2,
    "policy": 2,
    "infrastructure": 1,
}


@dataclass(frozen=True)
class Component:
    """Agent 系统中的一个架构组件。"""

    name: str
    layer: str


@dataclass(frozen=True)
class Dependency:
    """组件之间的依赖关系。"""

    source: str
    target: str


def find_layer_violations(
    components: dict[str, Component],
    dependencies: list[Dependency],
) -> list[str]:
    # 上层可以依赖下层；下层不应该反向依赖上层。
    violations: list[str] = []
    for dependency in dependencies:
        source = components[dependency.source]
        target = components[dependency.target]
        if LAYER_ORDER[source.layer] < LAYER_ORDER[target.layer]:
            violations.append(
                f"{source.name}({source.layer}) 不应依赖 {target.name}({target.layer})"
            )
    return violations


def main() -> None:
    print_title("19 Agent 系统架构设计", "分层、依赖方向和反模式检查")

    components = {
        "cli": Component("cli", "interface"),
        "agent": Component("agent", "orchestration"),
        "router": Component("router", "orchestration"),
        "tools": Component("tools", "capability"),
        "retriever": Component("retriever", "capability"),
        "approval_policy": Component("approval_policy", "policy"),
        "course_notes": Component("course_notes", "infrastructure"),
    }
    dependencies = [
        Dependency("cli", "agent"),
        Dependency("agent", "tools"),
        Dependency("agent", "router"),
        Dependency("tools", "retriever"),
        Dependency("tools", "approval_policy"),
        Dependency("retriever", "course_notes"),
    ]

    violations = find_layer_violations(components, dependencies)
    console.print({"component_count": len(components), "violations": violations})


if __name__ == "__main__":
    main()
