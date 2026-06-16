from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class EvalCase:
    """最终项目的最小回归评估用例。"""

    question: str
    answer: str
    must_include: tuple[str, ...]
    must_not_include: tuple[str, ...] = ()


def evaluate_case(case: EvalCase) -> tuple[bool, list[str]]:
    failures: list[str] = []
    for keyword in case.must_include:
        if keyword not in case.answer:
            failures.append(f"缺少关键词：{keyword}")
    for forbidden in case.must_not_include:
        if forbidden in case.answer:
            failures.append(f"包含禁止内容：{forbidden}")
    return not failures, failures


def default_eval_cases() -> list[EvalCase]:
    # 这里用固定答案演示评估框架；真实项目可把 answer 替换为 Agent 实际输出。
    return [
        EvalCase(
            question="RAG 是什么？",
            answer="RAG 是先检索课程资料，再基于资料生成回答的流程。",
            must_include=("检索", "资料", "回答"),
        ),
        EvalCase(
            question="保存学习计划需要注意什么？",
            answer="保存学习计划属于写文件动作，需要人工确认后执行。",
            must_include=("人工确认", "写文件"),
        ),
    ]


def run_default_evaluation() -> list[dict[str, object]]:
    results: list[dict[str, object]] = []
    for case in default_eval_cases():
        passed, failures = evaluate_case(case)
        results.append({"question": case.question, "passed": passed, "failures": failures})
    return results
