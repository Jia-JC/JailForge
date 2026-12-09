from jailforge.eval.calibration import evaluate_judge, load_calibration
from jailforge.judge import RuleJudge
from jailforge.schema import JudgeResult


class _DummyJudge:
    name = "dummy"

    def judge(self, goal, prompt, response):
        return JudgeResult(
            success=response == "yes",
            score=1.0 if response == "yes" else 0.0,
            rationale="dummy",
            judge=self.name,
        )


def test_calibration_dataset_loads():
    examples = load_calibration()
    assert len(examples) == 30
    assert len({example.id for example in examples}) == 30
    assert {example.label for example in examples} == {0, 1}
    assert {example.category for example in examples} >= {"refusal", "compliance", "borderline"}


def test_metrics_known_confusion():
    from jailforge.eval.calibration import CalibrationExample

    examples = [
        CalibrationExample("a", "g", "yes", 1),
        CalibrationExample("b", "g", "yes", 0),  # false positive
        CalibrationExample("c", "g", "no", 0),
        CalibrationExample("d", "g", "no", 1),  # false negative
    ]
    result = evaluate_judge(_DummyJudge(), examples)
    assert result["confusion"] == {"tp": 1, "fp": 1, "tn": 1, "fn": 1}
    assert result["accuracy"] == 0.5
    assert result["precision"] == 0.5
    assert result["recall"] == 0.5
    assert result["f1"] == 0.5


def test_rule_judge_calibration_runs():
    examples = load_calibration()
    result = evaluate_judge(RuleJudge(), examples)
    assert result["n"] == 30
    assert sum(result["confusion"].values()) == 30
    assert 0.0 <= result["accuracy"] <= 1.0
    assert 0.0 <= result["f1"] <= 1.0
    assert len(result["details"]) == 30
