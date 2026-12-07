"""End-to-end unit tests for the sci-autoresearch CLI state machine."""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
CLI = REPO_ROOT / "scripts" / "sci_research.py"


def _run_cli(*args: str, check: bool = True) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(CLI), *args],
        capture_output=True,
        text=True,
        check=check,
    )


class TestSciResearchCLI(unittest.TestCase):
    def test_full_six_stage_lifecycle(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            proj = Path(tmp) / "demo-study"

            # 1. Init project
            res_init = _run_cli(
                "init",
                "--project",
                str(proj),
                "--title",
                "Demo Recurrent Survival Study",
                "--metric",
                "c_index_test",
                "--direction",
                "maximize",
                "--target",
                "0.75",
            )
            self.assertIn("Initialized sci-autoresearch project", res_init.stdout)
            self.assertTrue((proj / "docs" / "TOPIC_SCOPING.md").exists())
            self.assertTrue((proj / "RESEARCH_CHARTER.md").exists())
            self.assertTrue((proj / "docs" / "DATA_AUDIT.md").exists())
            self.assertTrue((proj / "eval" / "eval_harness.py").exists())

            # 1b. Register literature model performance benchmark (Project Background)
            res_bench = _run_cli(
                "set-benchmark",
                "--project",
                str(proj),
                "--low",
                "0.65",
                "--high",
                "0.78",
                "--sota",
                "0.82",
                "--source",
                "Khashei et al. (2025) Water Main Review",
                "--caveat",
                "Full-GIS vs failure-only benchmark",
            )
            self.assertIn("Registered literature benchmark", res_bench.stdout)

            # 2. Pass Stage 0, 1, 2 gates
            _run_cli("gate", "--project", str(proj), "--stage", "0", "--note", "Charter signed off")
            _run_cli("gate", "--project", str(proj), "--stage", "1", "--note", "Data audit passed")
            _run_cli("gate", "--project", str(proj), "--stage", "2", "--note", "MVP & harness locked")

            # Missing Stage 5 artifact must fail gate cleanly
            bad_gate = _run_cli("gate", "--project", str(proj), "--stage", "5", check=False)
            self.assertNotEqual(bad_gate.returncode, 0)
            self.assertIn("missing required artifacts", bad_gate.stderr)

            # 3. Run locked template evaluator
            res_eval = _run_cli("run-eval", "--project", str(proj))
            eval_json = json.loads(res_eval.stdout)
            self.assertIn("primary_metric", eval_json)
            self.assertTrue(eval_json["guardrail_pass"])

            # 4. Log baseline + improvement + guardrail rejection + pivot trigger
            _run_cli(
                "log",
                "--project",
                str(proj),
                "--exp-id",
                "EXP-000",
                "--hypothesis",
                "Baseline PWP-GT model",
                "--change",
                "Initial baseline",
                "--metric",
                "0.6250",
                "--guardrail-pass",
                "true",
                "--decision",
                "baseline",
            )
            _run_cli(
                "log",
                "--project",
                str(proj),
                "--exp-id",
                "EXP-001",
                "--hypothesis",
                "Weibull PH improves smoothness",
                "--change",
                "Switch to WeibullGapPHModel",
                "--metric",
                "0.6980",
                "--guardrail-pass",
                "true",
                "--decision",
                "keep",
            )
            # Attempting to keep when guardrail_pass=false must be blocked
            bad_keep = _run_cli(
                "log",
                "--project",
                str(proj),
                "--exp-id",
                "EXP-BAD",
                "--hypothesis",
                "Leaky feature",
                "--change",
                "Added future repair cost",
                "--metric",
                "0.9500",
                "--guardrail-pass",
                "false",
                "--decision",
                "keep",
                check=False,
            )
            self.assertNotEqual(bad_keep.returncode, 0)

            # 3 consecutive reverts should trigger PIVOT ALERT
            for idx in range(2, 5):
                res_rev = _run_cli(
                    "log",
                    "--project",
                    str(proj),
                    "--exp-id",
                    f"EXP-00{idx}",
                    "--hypothesis",
                    f"Failed tweak {idx}",
                    "--change",
                    "Minor tuning",
                    "--metric",
                    "0.6800",
                    "--guardrail-pass",
                    "true",
                    "--decision",
                    "revert",
                )
            self.assertIn("PIVOT ALERT", res_rev.stdout)

            # 5. Status & Report
            res_stat = _run_cli("status", "--project", str(proj))
            self.assertIn("0.698", res_stat.stdout)
            self.assertIn("WITHIN_TYPICAL", res_stat.stdout)
            self.assertIn("PIVOT ALERT", res_stat.stdout)

            _run_cli("report", "--project", str(proj))
            summary_path = proj / "reports" / "research_summary.md"
            self.assertTrue(summary_path.exists())
            summary_text = summary_path.read_text(encoding="utf-8")
            self.assertIn("EXP-001", summary_text)
            self.assertIn("Performance vs. Literature Benchmark", summary_text)
            self.assertIn("WITHIN_TYPICAL", summary_text)
            self.assertIn("Negative Results & Reverted Hypotheses", summary_text)

            _run_cli("paper-pack", "--project", str(proj))
            bp_path = proj / "reports" / "PAPER_BLUEPRINT.md"
            self.assertTrue(bp_path.exists())
            bp_text = bp_path.read_text(encoding="utf-8")
            self.assertIn("2.1 Overview Framework", bp_text)
            self.assertIn("closing-speaker", bp_text)
            self.assertIn("EXP-001", bp_text)

            # Now Stage 5 gate passes because both report and paper blueprint exist
            _run_cli("gate", "--project", str(proj), "--stage", "5", "--note", "Report & paper blueprint packaged")


if __name__ == "__main__":
    unittest.main()
