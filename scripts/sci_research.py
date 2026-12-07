#!/usr/bin/env python3
"""
sci_research.py — Zero-dependency CLI state machine for the 6-stage `sci-autoresearch` workflow.

Commands:
  init      Scaffold a standardized 6-stage research project directory.
  status    Display current stage, gate completion, best experiment, and pivot alerts.
  gate      Verify required stage artifacts and record stage-gate sign-off.
  run-eval  Run the locked evaluator and validate its JSON contract.
  log       Append a structured experiment record to experiments/ledger.tsv.
  report    Compile a reproducible reports/research_summary.md from state & ledger.
"""
from __future__ import annotations

import argparse
import csv
import json
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

SKILL_ROOT = Path(__file__).resolve().parents[1]
TEMPLATES_DIR = SKILL_ROOT / "templates"

STAGES: dict[int, dict[str, Any]] = {
    0: {
        "name": "Topic Scoping, Indicators & Framing",
        "gate_type": "human",
        "required_files": ["docs/TOPIC_SCOPING.md", "RESEARCH_CHARTER.md"],
    },
    1: {
        "name": "Data & Identifiability Audit",
        "gate_type": "human",
        "required_files": ["docs/DATA_AUDIT.md"],
    },
    2: {
        "name": "Interface-First MVP & Benchmark",
        "gate_type": "verify",
        "required_files": ["src/adapters.py", "eval/eval_harness.py"],
    },
    3: {
        "name": "Bounded Autonomous Experiment Loop",
        "gate_type": "auto",
        "required_files": ["experiments/ledger.tsv"],
    },
    4: {
        "name": "Rigor & Validity Verification",
        "gate_type": "audit",
        "required_files": ["docs/RIGOR_AUDIT.md"],
    },
    5: {
        "name": "Evidence & Paper Packaging",
        "gate_type": "deliverable",
        "required_files": ["reports/research_summary.md", "reports/PAPER_BLUEPRINT.md"],
    },
}

LEDGER_COLUMNS = [
    "timestamp_utc",
    "exp_id",
    "stage",
    "hypothesis",
    "change",
    "primary_metric",
    "guardrail_pass",
    "decision",
    "notes",
]


def _utc_now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _state_path(project: Path) -> Path:
    return project / "research_state.json"


def _ledger_path(project: Path) -> Path:
    return project / "experiments" / "ledger.tsv"


def _load_state(project: Path) -> dict[str, Any]:
    sp = _state_path(project)
    if not sp.exists():
        raise SystemExit(f"ERROR: research_state.json not found in {project}. Run `init` first.")
    return json.loads(sp.read_text(encoding="utf-8"))


def _save_state(project: Path, state: dict[str, Any]) -> None:
    state["updated_at_utc"] = _utc_now()
    _state_path(project).write_text(
        json.dumps(state, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )


def _read_ledger(project: Path) -> list[dict[str, str]]:
    lp = _ledger_path(project)
    if not lp.exists():
        return []
    with lp.open("r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def _render_template(template_name: str, replacements: dict[str, str]) -> str:
    src = TEMPLATES_DIR / template_name
    text = src.read_text(encoding="utf-8")
    for k, v in replacements.items():
        text = text.replace(f"{{{{{k}}}}}", v)
    return text


def cmd_init(args: argparse.Namespace) -> None:
    project = Path(args.project).resolve()
    for sub in ["docs", "src", "eval", "experiments", "tests", "outputs/figures", "reports"]:
        (project / sub).mkdir(parents=True, exist_ok=True)

    created_at = _utc_now()
    repl = {
        "TITLE": args.title,
        "CREATED_AT": created_at,
        "METRIC_NAME": args.metric,
        "DIRECTION": args.direction,
        "TARGET": str(args.target) if args.target is not None else "TBD",
        "MAX_ITERATIONS": str(args.max_iterations),
    }

    template_targets = [
        ("TOPIC_SCOPING.md", project / "docs" / "TOPIC_SCOPING.md"),
        ("RESEARCH_CHARTER.md", project / "RESEARCH_CHARTER.md"),
        ("DATA_AUDIT.md", project / "docs" / "DATA_AUDIT.md"),
        ("RIGOR_AUDIT.md", project / "docs" / "RIGOR_AUDIT.md"),
        ("adapter_interface.py", project / "src" / "adapters.py"),
        ("eval_harness.py", project / "eval" / "eval_harness.py"),
    ]
    for tpl_name, dst in template_targets:
        if not dst.exists() or args.overwrite:
            dst.write_text(_render_template(tpl_name, repl), encoding="utf-8")

    lp = _ledger_path(project)
    if not lp.exists() or args.overwrite:
        with lp.open("w", encoding="utf-8", newline="") as f:
            writer = csv.writer(f, delimiter="\t")
            writer.writerow(LEDGER_COLUMNS)

    state = {
        "schema_version": "1.0",
        "title": args.title,
        "created_at_utc": created_at,
        "updated_at_utc": created_at,
        "current_stage": 0,
        "metric": {
            "name": args.metric,
            "direction": args.direction,
            "target": args.target,
        },
        "budget": {
            "max_iterations": args.max_iterations,
            "completed_iterations": 0,
        },
        "best": {
            "exp_id": None,
            "primary_metric": None,
        },
        "literature_benchmark": {
            "typical_low": None,
            "typical_high": None,
            "sota": None,
            "source": "",
            "caveat": "",
        },
        "consecutive_non_improving": 0,
        "gates": {
            str(s): {"passed": False, "passed_at_utc": None, "note": ""}
            for s in STAGES
        },
    }
    _save_state(project, state)
    print(f"Initialized sci-autoresearch project at: {project}")
    print("Next step: Complete docs/TOPIC_SCOPING.md (studies -> indicators -> innovations -> candidate titles), then lock RESEARCH_CHARTER.md (Stage 0).")


def _benchmark_verdict(
    best_val: float | None,
    bench: dict[str, Any] | None,
    direction: str,
) -> str:
    if best_val is None or not bench:
        return "N/A (no kept experiment or benchmark not registered)"
    low = bench.get("typical_low")
    high = bench.get("typical_high")
    sota = bench.get("sota")
    if low is None and high is None and sota is None:
        return "N/A (benchmark not registered)"

    if direction == "maximize":
        if sota is not None and best_val >= sota:
            return f"EXCEEDS_OR_MATCHES_SOTA ({best_val:.4f} >= SOTA {sota:.4f})"
        if high is not None and best_val >= high:
            return f"EXCEEDS_TYPICAL ({best_val:.4f} >= typical high {high:.4f})"
        if low is not None and best_val >= low:
            return f"WITHIN_TYPICAL ({best_val:.4f} in [{low:.4f}, {high}])"
        return f"BELOW_TYPICAL ({best_val:.4f} < typical low {low})"
    else:
        # minimize: lower is better (typical_low = better end, typical_high = worse end)
        if sota is not None and best_val <= sota:
            return f"EXCEEDS_OR_MATCHES_SOTA ({best_val:.4f} <= SOTA {sota:.4f})"
        if low is not None and best_val <= low:
            return f"EXCEEDS_TYPICAL ({best_val:.4f} <= typical best {low:.4f})"
        if high is not None and best_val <= high:
            return f"WITHIN_TYPICAL ({best_val:.4f} in [{low}, {high:.4f}])"
        return f"BELOW_TYPICAL ({best_val:.4f} > typical worst {high})"


def cmd_set_benchmark(args: argparse.Namespace) -> None:
    project = Path(args.project).resolve()
    state = _load_state(project)
    state["literature_benchmark"] = {
        "typical_low": args.low,
        "typical_high": args.high,
        "sota": args.sota,
        "source": args.source or "",
        "caveat": args.caveat or "",
    }
    _save_state(project, state)
    print(
        f"Registered literature benchmark for '{state['metric']['name']}': "
        f"typical=[{args.low}, {args.high}], sota={args.sota} (source: {args.source or 'N/A'})"
    )


def cmd_status(args: argparse.Namespace) -> None:
    project = Path(args.project).resolve()
    state = _load_state(project)
    rows = _read_ledger(project)

    print(f"=== {state['title']} ===")
    print(f"Project:       {project}")
    print(f"Current Stage: Stage {state['current_stage']} — {STAGES[state['current_stage']]['name']}")
    print(
        f"Metric:        {state['metric']['name']} ({state['metric']['direction']}, target={state['metric']['target']})"
    )
    print(
        f"Best Kept:     {state['best']['primary_metric']} (exp={state['best']['exp_id']}) | "
        f"Logged runs: {len(rows)} / budget {state['budget']['max_iterations']}"
    )
    bench = state.get("literature_benchmark") or {}
    if any(bench.get(k) is not None for k in ("typical_low", "typical_high", "sota")):
        verdict = _benchmark_verdict(state["best"]["primary_metric"], bench, state["metric"]["direction"])
        print(
            f"Lit Benchmark: typical=[{bench.get('typical_low')}, {bench.get('typical_high')}], "
            f"sota={bench.get('sota')} ({bench.get('source') or 'N/A'})"
        )
        print(f"vs. Benchmark: {verdict}")
    if state["consecutive_non_improving"] >= 3:
        print(
            f"PIVOT ALERT:   {state['consecutive_non_improving']} consecutive non-improving runs — "
            "diagnose failure modes and switch strategy!"
        )

    print("\nStage Gates:")
    for s_idx, meta in STAGES.items():
        g = state["gates"][str(s_idx)]
        mark = "[PASS]" if g["passed"] else ("[CURR]" if s_idx == state["current_stage"] else "[    ]")
        note = f" — {g['note']}" if g["note"] else ""
        print(f"  {mark} Stage {s_idx} ({meta['gate_type']:11s}): {meta['name']}{note}")


def cmd_gate(args: argparse.Namespace) -> None:
    project = Path(args.project).resolve()
    state = _load_state(project)
    stage = int(args.stage)
    if stage not in STAGES:
        raise SystemExit(f"ERROR: Invalid stage {stage}. Must be 0..5.")

    missing = [rel for rel in STAGES[stage]["required_files"] if not (project / rel).exists()]
    if missing and not args.force:
        raise SystemExit(
            f"ERROR: Cannot pass Stage {stage} gate; missing required artifacts: {missing}"
        )

    state["gates"][str(stage)] = {
        "passed": True,
        "passed_at_utc": _utc_now(),
        "note": args.note or "",
    }
    if stage >= state["current_stage"] and stage < 5:
        state["current_stage"] = stage + 1
    _save_state(project, state)
    print(f"Gate PASSED: Stage {stage} ({STAGES[stage]['name']}). Current stage -> Stage {state['current_stage']}.")


def cmd_run_eval(args: argparse.Namespace) -> None:
    project = Path(args.project).resolve()
    cmd = args.cmd or f"{sys.executable} {project / 'eval' / 'eval_harness.py'}"
    proc = subprocess.run(
        cmd,
        cwd=str(project),
        shell=True,
        capture_output=True,
        text=True,
        timeout=args.timeout,
    )
    if proc.returncode != 0:
        print(proc.stderr, file=sys.stderr)
        raise SystemExit(f"ERROR: Evaluator exited with code {proc.returncode}")

    lines = [ln.strip() for ln in proc.stdout.strip().splitlines() if ln.strip()]
    if not lines:
        raise SystemExit("ERROR: Evaluator produced empty stdout.")
    try:
        payload = json.loads(lines[-1])
    except json.JSONDecodeError as exc:
        raise SystemExit(f"ERROR: Final stdout line is not valid JSON: {lines[-1]}") from exc

    for key in ("primary_metric", "guardrail_pass"):
        if key not in payload:
            raise SystemExit(f"ERROR: Evaluator JSON missing required key '{key}'.")

    print(json.dumps(payload, ensure_ascii=False, indent=2))


def _is_better(new_val: float, best_val: float | None, direction: str, min_delta: float) -> bool:
    if best_val is None:
        return True
    if direction == "maximize":
        return new_val > best_val + min_delta
    return new_val < best_val - min_delta


def cmd_log(args: argparse.Namespace) -> None:
    project = Path(args.project).resolve()
    state = _load_state(project)
    guardrail_pass = str(args.guardrail_pass).strip().lower() in {"1", "true", "yes", "y"}

    decision = args.decision
    if decision == "keep" and not guardrail_pass:
        raise SystemExit("ERROR: Cannot log decision='keep' when guardrail_pass is false (policy requires revert).")

    row = {
        "timestamp_utc": _utc_now(),
        "exp_id": args.exp_id,
        "stage": str(state["current_stage"]),
        "hypothesis": args.hypothesis.replace("\t", " ").strip(),
        "change": args.change.replace("\t", " ").strip(),
        "primary_metric": f"{args.metric:.6f}",
        "guardrail_pass": "true" if guardrail_pass else "false",
        "decision": decision,
        "notes": (args.notes or "").replace("\t", " ").strip(),
    }

    lp = _ledger_path(project)
    write_header = not lp.exists()
    with lp.open("a", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=LEDGER_COLUMNS, delimiter="\t")
        if write_header:
            writer.writeheader()
        writer.writerow(row)

    state["budget"]["completed_iterations"] += 1
    direction = state["metric"]["direction"]
    best_val = state["best"]["primary_metric"]

    if decision in {"keep", "baseline"} and guardrail_pass:
        if _is_better(args.metric, best_val, direction, args.min_delta):
            state["best"]["exp_id"] = args.exp_id
            state["best"]["primary_metric"] = args.metric
            state["consecutive_non_improving"] = 0
        else:
            state["consecutive_non_improving"] += 1
    else:
        state["consecutive_non_improving"] += 1

    _save_state(project, state)
    print(
        f"Logged {args.exp_id}: metric={args.metric:.6f}, guardrail={guardrail_pass}, decision={decision}. "
        f"Best={state['best']['primary_metric']} ({state['best']['exp_id']})."
    )
    if state["consecutive_non_improving"] >= 3:
        print(
            f"PIVOT ALERT: {state['consecutive_non_improving']} consecutive non-improving runs. "
            "Review error modes before continuing."
        )


def cmd_report(args: argparse.Namespace) -> None:
    project = Path(args.project).resolve()
    state = _load_state(project)
    rows = _read_ledger(project)

    kept = [r for r in rows if r["decision"] in {"keep", "baseline"}]
    reverted = [r for r in rows if r["decision"] == "revert"]

    bench = state.get("literature_benchmark") or {}
    bench_verdict = _benchmark_verdict(state["best"]["primary_metric"], bench, state["metric"]["direction"])

    lines: list[str] = [
        f"# Research Summary: {state['title']}",
        "",
        f"- **Generated (UTC):** {_utc_now()}",
        f"- **Current Stage:** Stage {state['current_stage']} ({STAGES[state['current_stage']]['name']})",
        f"- **Primary Metric:** `{state['metric']['name']}` ({state['metric']['direction']}, target={state['metric']['target']})",
        f"- **Best Kept Experiment:** `{state['best']['exp_id']}` → `{state['best']['primary_metric']}`",
        f"- **Literature Benchmark Comparison:** `{bench_verdict}`",
        f"- **Experiment Ledger:** {len(rows)} total ({len(kept)} kept/baseline, {len(reverted)} reverted)",
        "",
        "## 0. Performance vs. Literature Benchmark",
        "",
        "| Reference Band | Value | Source / Note |",
        "| :--- | :---: | :--- |",
        f"| Typical Literature Range | `[{bench.get('typical_low')}, {bench.get('typical_high')}]` | {bench.get('source') or 'Not registered'} |",
        f"| Literature SOTA Reference | `{bench.get('sota')}` | {bench.get('caveat') or '—'} |",
        f"| **Our Best Kept Model (`{state['best']['exp_id']}`)** | **`{state['best']['primary_metric']}`** | **{bench_verdict}** |",
        "",
        "## 1. Stage-Gate Audit Trail",
        "",
        "| Stage | Name | Gate Type | Status | Passed At (UTC) | Note |",
        "| :---: | :--- | :---: | :---: | :---: | :--- |",
    ]
    for s_idx, meta in STAGES.items():
        g = state["gates"][str(s_idx)]
        status_str = "PASS" if g["passed"] else "PENDING"
        lines.append(
            f"| {s_idx} | {meta['name']} | {meta['gate_type']} | {status_str} | "
            f"{g['passed_at_utc'] or '—'} | {g['note'] or '—'} |"
        )

    lines.extend(
        [
            "",
            "## 2. Experiment Trajectory (`experiments/ledger.tsv`)",
            "",
            "| Exp ID | Stage | Primary Metric | Guardrail | Decision | Hypothesis | Change |",
            "| :--- | :---: | :---: | :---: | :---: | :--- | :--- |",
        ]
    )
    for r in rows:
        lines.append(
            f"| {r['exp_id']} | {r['stage']} | {r['primary_metric']} | {r['guardrail_pass']} | "
            f"{r['decision']} | {r['hypothesis']} | {r['change']} |"
        )

    lines.extend(
        [
            "",
            "## 3. Negative Results & Reverted Hypotheses",
            "",
        ]
    )
    if reverted:
        for r in reverted:
            lines.append(
                f"- **{r['exp_id']}** (metric={r['primary_metric']}, guardrail={r['guardrail_pass']}): "
                f"{r['hypothesis']} — *{r['notes'] or 'Reverted per keep policy'}*"
            )
    else:
        lines.append("- None recorded yet.")

    lines.extend(
        [
            "",
            "## 4. Key Artifacts",
            "- Topic Scoping & Candidate Titles: `docs/TOPIC_SCOPING.md`",
            "- Research Charter: `RESEARCH_CHARTER.md`",
            "- Data & Identifiability Audit: `docs/DATA_AUDIT.md`",
            "- Rigor & Validity Audit: `docs/RIGOR_AUDIT.md`",
            "- Locked Evaluator: `eval/eval_harness.py`",
            "- Experiment Ledger: `experiments/ledger.tsv`",
        ]
    )

    out_path = project / "reports" / "research_summary.md"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Generated reproducible summary report: {out_path}")


def cmd_paper_pack(args: argparse.Namespace) -> None:
    project = Path(args.project).resolve()
    state = _load_state(project)
    rows = _read_ledger(project)
    kept = [r for r in rows if r["decision"] in {"keep", "baseline"}]

    bench = state.get("literature_benchmark") or {}
    verdict = _benchmark_verdict(state["best"]["primary_metric"], bench, state["metric"]["direction"])

    if kept:
        tbl_lines = [
            "| Exp ID | Stage | Primary Metric | Decision | Hypothesis | Change |",
            "| :--- | :---: | :---: | :---: | :--- | :--- |",
        ]
        for r in kept:
            tbl_lines.append(
                f"| {r['exp_id']} | {r['stage']} | {r['primary_metric']} | "
                f"{r['decision']} | {r['hypothesis']} | {r['change']} |"
            )
        kept_table = "\n".join(tbl_lines)
    else:
        kept_table = "_No kept/baseline experiments logged yet._"

    repl = {
        "TITLE": state["title"],
        "GENERATED_AT": _utc_now(),
        "METRIC_NAME": state["metric"]["name"],
        "DIRECTION": state["metric"]["direction"],
        "BEST_EXP_ID": str(state["best"]["exp_id"] or "TBD"),
        "BEST_METRIC": str(state["best"]["primary_metric"] if state["best"]["primary_metric"] is not None else "TBD"),
        "BENCHMARK_VERDICT": verdict,
        "KEPT_EXPERIMENTS_TABLE": kept_table,
    }
    out_path = project / "reports" / "PAPER_BLUEPRINT.md"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(_render_template("PAPER_BLUEPRINT.md", repl), encoding="utf-8")
    print(f"Generated Stage 5 paper writing blueprint: {out_path}")


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="sci-autoresearch 6-stage scientific workflow CLI")
    sub = p.add_subparsers(dest="command", required=True)

    p_init = sub.add_parser("init", help="Initialize a 6-stage research project")
    p_init.add_argument("--project", required=True, help="Target project directory")
    p_init.add_argument("--title", required=True, help="Research project title")
    p_init.add_argument("--metric", default="primary_score", help="Primary evaluation metric name")
    p_init.add_argument("--direction", choices=["maximize", "minimize"], default="maximize")
    p_init.add_argument("--target", type=float, default=None, help="Optional target score")
    p_init.add_argument("--max-iterations", type=int, default=15, help="Stage 3 experiment budget")
    p_init.add_argument("--overwrite", action="store_true", help="Overwrite existing templates")
    p_init.set_defaults(func=cmd_init)

    p_bench = sub.add_parser("set-benchmark", help="Register literature model performance benchmark range")
    p_bench.add_argument("--project", required=True)
    p_bench.add_argument("--low", type=float, default=None, help="Typical literature performance lower bound")
    p_bench.add_argument("--high", type=float, default=None, help="Typical literature performance upper bound")
    p_bench.add_argument("--sota", type=float, default=None, help="Reference SOTA score")
    p_bench.add_argument("--source", default="", help="Literature review or anchor paper citation")
    p_bench.add_argument("--caveat", default="", help="Comparability caveat (e.g., dataset/split difference)")
    p_bench.set_defaults(func=cmd_set_benchmark)

    p_stat = sub.add_parser("status", help="Show workflow stage and experiment progress")
    p_stat.add_argument("--project", required=True)
    p_stat.set_defaults(func=cmd_status)

    p_gate = sub.add_parser("gate", help="Record stage gate sign-off")
    p_gate.add_argument("--project", required=True)
    p_gate.add_argument("--stage", type=int, required=True, choices=list(STAGES.keys()))
    p_gate.add_argument("--note", default="", help="Justification or key decision for passing gate")
    p_gate.add_argument("--force", action="store_true", help="Pass gate even if required files missing")
    p_gate.set_defaults(func=cmd_gate)

    p_eval = sub.add_parser("run-eval", help="Execute locked evaluator and verify JSON contract")
    p_eval.add_argument("--project", required=True)
    p_eval.add_argument("--cmd", default=None, help="Custom evaluator command")
    p_eval.add_argument("--timeout", type=int, default=300, help="Timeout seconds")
    p_eval.set_defaults(func=cmd_run_eval)

    p_log = sub.add_parser("log", help="Append experiment result to ledger.tsv")
    p_log.add_argument("--project", required=True)
    p_log.add_argument("--exp-id", required=True)
    p_log.add_argument("--hypothesis", required=True)
    p_log.add_argument("--change", required=True)
    p_log.add_argument("--metric", type=float, required=True)
    p_log.add_argument("--guardrail-pass", required=True, help="true or false")
    p_log.add_argument("--decision", required=True, choices=["baseline", "keep", "revert"])
    p_log.add_argument("--min-delta", type=float, default=1e-4)
    p_log.add_argument("--notes", default="")
    p_log.set_defaults(func=cmd_log)

    p_rep = sub.add_parser("report", help="Generate reproducible reports/research_summary.md")
    p_rep.add_argument("--project", required=True)
    p_rep.set_defaults(func=cmd_report)

    p_pack = sub.add_parser("paper-pack", help="Generate Stage 5 PAPER_BLUEPRINT.md for skill-orchestrated writing")
    p_pack.add_argument("--project", required=True)
    p_pack.set_defaults(func=cmd_paper_pack)

    return p


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
