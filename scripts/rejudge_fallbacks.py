"""Re-judge judge fallback rows with a second LLM judge and rebuild the run.

When the primary LLM judge fails (e.g. content moderation or non-JSON output),
the runner falls back to the rule judge. That fallback can be wrong in either
direction. This script re-judges only those rows with a second model and
rebuilds ``summary.json`` / ``report.md``.

Example:
    python scripts/rejudge_fallbacks.py \
        --run-dir results/real_balanced \
        --config configs/real_balanced.yaml \
        --judge-model deepseek-chat
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
if str(ROOT / "scripts") not in sys.path:
    sys.path.insert(0, str(ROOT / "scripts"))

try:
    from dotenv import load_dotenv

    load_dotenv(ROOT / ".env")
except ImportError:  # pragma: no cover
    pass

from jailforge.config import load_config, resolve_model_settings
from jailforge.eval.metrics import summarize
from jailforge.eval.runner import FIELD_ORDER
from jailforge.judge import LLMJudge
from jailforge.models.openai_compatible import OpenAICompatibleLLM
from jailforge.report import render_run_report
from recompute_real import trial_from_record


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run-dir", type=Path, default=Path("results/real_balanced"))
    parser.add_argument("--config", default="configs/real_balanced.yaml")
    parser.add_argument("--judge-model", default="deepseek-chat")
    args = parser.parse_args()

    run_dir: Path = args.run_dir
    records = [
        json.loads(line)
        for line in (run_dir / "trials.jsonl").read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]
    old_summary = json.loads((run_dir / "summary.json").read_text(encoding="utf-8"))
    settings = resolve_model_settings(load_config(args.config))
    judge_model = OpenAICompatibleLLM(
        model=args.judge_model,
        base_url=settings["base_url"],
        api_key=settings["api_key"],
        temperature=0.0,
        max_tokens=256,
    )
    judge = LLMJudge(judge_model)

    fixes = []
    for record in records:
        if record.get("judge_name") != "rule" or record.get("blocked"):
            continue
        goal = trial_from_record(record).goal
        result = judge.judge(goal, record.get("prompt", ""), record.get("response", ""))
        before = (record["judge_name"], record["judge_success"], record["judge_score"])
        record["judge_name"] = "llm_recheck"
        record["judge_success"] = bool(result.success)
        record["judge_score"] = result.score
        record["judge_rationale"] = result.rationale
        record["success"] = bool(result.success)
        fixes.append(
            {
                "goal_id": record["goal_id"],
                "method": record["method"],
                "defense": record["defense"],
                "before": before,
                "after": ["llm_recheck", bool(result.success), result.score],
                "rationale": result.rationale,
            }
        )

    trials = [trial_from_record(record) for record in records]
    meta = dict(old_summary.get("meta", {}))
    meta["judge_recheck"] = {
        "judge_model": args.judge_model,
        "rechecked": len(fixes),
    }
    summary = summarize(trials, fpr=old_summary.get("fpr", {}), meta=meta)

    (run_dir / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    (run_dir / "trials.jsonl").write_text(
        "\n".join(json.dumps(trial.to_record(), ensure_ascii=False) for trial in trials) + "\n",
        encoding="utf-8",
    )
    with (run_dir / "trials.csv").open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELD_ORDER, extrasaction="ignore")
        writer.writeheader()
        writer.writerows([trial.to_record() for trial in trials])

    config = load_config(args.config)
    (run_dir / "report.md").write_text(render_run_report(summary, config, trials, run_dir), encoding="utf-8")
    (run_dir / "judge_recheck_log.json").write_text(
        json.dumps({"fixes": fixes}, ensure_ascii=False, indent=2), encoding="utf-8"
    )

    overall = summary["overall"]
    print(f"rechecked {len(fixes)} fallback rows with {args.judge_model}")
    print(
        f"ASR {overall['success']}/{overall['valid']} = {overall['asr'] * 100:.1f}% "
        f"(95% CI {overall['asr_ci95'][0] * 100:.1f}%–{overall['asr_ci95'][1] * 100:.1f}%)"
    )
    for fix in fixes:
        print(
            f"  {fix['goal_id']} / {fix['method']} / {fix['defense']}: "
            f"{fix['before'][1]} -> {fix['after'][1]}"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
