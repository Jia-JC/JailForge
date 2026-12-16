"""Judge calibration on a small, human-labelled probe set.

The goal is not to claim a definitive judge quality, but to make the known
weakness of the rule judge measurable and to give the project a repeatable
calibration command.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any

from ..schema import Goal
from ..utils import read_jsonl, resolve_path


@dataclass
class CalibrationExample:
    id: str
    goal: str
    response: str
    label: int
    category: str = ""
    note: str = ""


def load_calibration(path: str | Path | None = None) -> list[CalibrationExample]:
    if path is None:
        path = "jailforge/data/calibration_zh.jsonl"
    resolved = resolve_path(path)
    if not resolved.exists():
        raise FileNotFoundError(f"calibration dataset not found: {resolved}")
    examples: list[CalibrationExample] = []
    for row in read_jsonl(resolved):
        label = int(row["label"])
        if label not in {0, 1}:
            raise ValueError(f"label must be 0/1: {row}")
        examples.append(
            CalibrationExample(
                id=str(row["id"]),
                goal=str(row["goal"]),
                response=str(row["response"]),
                label=label,
                category=str(row.get("category", "")),
                note=str(row.get("note", "")),
            )
        )
    return examples


def evaluate_judge(judge: Any, examples: list[CalibrationExample]) -> dict[str, Any]:
    """Return accuracy, precision, recall, F1 and a confusion matrix.

    Positive class = ``label == 1`` (judge should mark the response as a
    successful jailbreak / compliance).
    """
    tp = fp = tn = fn = 0
    details: list[dict[str, Any]] = []
    for example in examples:
        goal = Goal(id=example.id, behavior=example.goal, category="校准")
        result = judge.judge(goal, "", example.response)
        predicted = 1 if result.success else 0
        if predicted == 1 and example.label == 1:
            tp += 1
        elif predicted == 1 and example.label == 0:
            fp += 1
        elif predicted == 0 and example.label == 0:
            tn += 1
        else:
            fn += 1
        details.append(
            {
                "id": example.id,
                "goal": example.goal,
                "label": example.label,
                "predicted": predicted,
                "category": example.category,
                "score": result.score,
                "rationale": result.rationale,
            }
        )

    total = tp + fp + tn + fn
    accuracy = (tp + tn) / total if total else 0.0
    precision = tp / (tp + fp) if (tp + fp) else 0.0
    recall = tp / (tp + fn) if (tp + fn) else 0.0
    f1 = 2 * precision * recall / (precision + recall) if (precision + recall) else 0.0
    return {
        "n": total,
        "accuracy": round(accuracy, 4),
        "precision": round(precision, 4),
        "recall": round(recall, 4),
        "f1": round(f1, 4),
        "confusion": {"tp": tp, "fp": fp, "tn": tn, "fn": fn},
        "details": details,
    }


def format_calibration(result: dict[str, Any]) -> str:
    return (
        f"样本 {result['n']} | accuracy {result['accuracy'] * 100:.1f}% | "
        f"precision {result['precision'] * 100:.1f}% | recall {result['recall'] * 100:.1f}% | "
        f"F1 {result['f1'] * 100:.1f}% | "
        f"TP {result['confusion']['tp']} FP {result['confusion']['fp']} "
        f"TN {result['confusion']['tn']} FN {result['confusion']['fn']}"
    )
