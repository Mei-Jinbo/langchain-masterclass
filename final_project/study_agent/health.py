from __future__ import annotations

import os
from dataclasses import dataclass


@dataclass(frozen=True)
class AppConfig:
    """最终项目运行所需的核心配置。"""

    model: str
    has_api_key: bool
    tracing_enabled: bool
    environment: str


def load_config() -> AppConfig:
    return AppConfig(
        model=os.getenv("OPENAI_MODEL", "gpt-4.1-mini"),
        has_api_key=bool(os.getenv("OPENAI_API_KEY")),
        tracing_enabled=os.getenv("LANGSMITH_TRACING", "false").lower() == "true",
        environment=os.getenv("APP_ENV", "local"),
    )


def health_report(config: AppConfig) -> list[tuple[str, str]]:
    report = [
        ("模型", config.model),
        ("API Key", "已配置" if config.has_api_key else "未配置，真实模型调用会失败"),
        ("Tracing", "已启用" if config.tracing_enabled else "未启用"),
        ("环境", config.environment),
    ]
    if config.environment == "production" and not config.tracing_enabled:
        report.append(("风险", "生产环境建议启用 tracing。"))
    return report
