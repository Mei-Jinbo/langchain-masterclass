from __future__ import annotations

from dataclasses import dataclass

from common.display import console, print_title


@dataclass(frozen=True)
class EvalCase:
    """一个最小评估用例：问题、回答、必须包含和禁止包含的内容。"""

    question: str
    answer: str
    must_include: tuple[str, ...]
    must_not_include: tuple[str, ...] = ()


def evaluate_answer(case: EvalCase) -> tuple[bool, list[str]]:
    # 评估器返回是否通过，以及失败原因列表。
    # 失败原因越具体，越方便定位是 Prompt、检索还是工具问题。
    failures: list[str] = []
    for keyword in case.must_include:
        if keyword not in case.answer:
            failures.append(f"缺少关键词：{keyword}")

    for forbidden in case.must_not_include:
        if forbidden in case.answer:
            failures.append(f"包含禁止内容：{forbidden}")

    return not failures, failures


def main() -> None:
    print_title("13 Agent 评估与回归测试", "用小评估集保护 Agent 行为")

    cases = [
        EvalCase(
            question="RAG 是什么？",
            answer="RAG 是先检索资料，再基于资料生成回答的流程。",
            must_include=("检索", "资料", "回答"),
        ),
        EvalCase(
            question="工具调用有什么用？",
            answer="工具调用让模型可以执行确定性动作，例如计算和查询数据库。",
            must_include=("确定性", "计算"),
            must_not_include=("随便删除"),
        ),
    ]

    for case in cases:
        passed, failures = evaluate_answer(case)
        console.print({"question": case.question, "passed": passed, "failures": failures})


if __name__ == "__main__":
    main()
