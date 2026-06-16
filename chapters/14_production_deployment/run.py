from __future__ import annotations

import os
from dataclasses import dataclass

from dotenv import load_dotenv

from common.display import console, print_title


@dataclass(frozen=True)
class AppConfig:
    """生产部署前需要明确的一组核心配置。"""

    model: str
    has_api_key: bool
    tracing_enabled: bool
    environment: str


def load_config() -> AppConfig:
    # 配置应该来自环境变量或密钥系统，而不是硬编码在源码里。
    load_dotenv()
    return AppConfig(
        model=os.getenv("OPENAI_MODEL", "gpt-4.1-mini"),
        has_api_key=bool(os.getenv("OPENAI_API_KEY")),
        tracing_enabled=os.getenv("LANGSMITH_TRACING", "false").lower() == "true",
        environment=os.getenv("APP_ENV", "local"),
    )


def health_report(config: AppConfig) -> list[tuple[str, str]]:
    # 健康检查报告应该能被人快速扫读。
    # 真实服务里也可以把这些检查做成 /healthz 接口。
    report = [
        ("模型配置", f"使用模型：{config.model}"),
        ("API Key", "已配置" if config.has_api_key else "未配置，真实模型调用会失败"),
        ("Tracing", "已启用" if config.tracing_enabled else "未启用"),
        ("运行环境", config.environment),
    ]

    if config.environment == "production" and not config.tracing_enabled:
        report.append(("风险提示", "生产环境建议启用 tracing，方便排查 Agent 调用链。"))

    return report


def main() -> None:
    print_title("14 生产部署与运维清单", "配置、观测、安全和回归测试")

    config = load_config()
    for name, status in health_report(config):
        console.print(f"{name}: {status}")


if __name__ == "__main__":
    main()
