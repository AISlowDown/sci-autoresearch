#!/usr/bin/env python3
"""
Stage 2/3 LOCKED Evaluation Harness (`eval/eval_harness.py`).

CONTRACT:
- Must NOT be edited during Stage 3 autonomous experiment iterations.
- Must print a single valid JSON object on the final line of stdout containing:
  `primary_metric` (float) and `guardrail_pass` (bool).
"""
from __future__ import annotations

import json


def evaluate() -> dict[str, object]:
    # TODO (Stage 2): Replace with your real held-out / grouped evaluation logic.
    result = {
        "primary_metric": 0.0,
        "metric_name": "{{METRIC_NAME}}",
        "direction": "{{DIRECTION}}",
        "guardrail_pass": True,
        "guardrails": {
            "zero_nan_predictions": True,
            "no_entity_leakage": True,
            "runtime_within_budget": True,
        },
        "secondary_metrics": {},
        "notes": "Template placeholder — implement real evaluation before passing Stage 2 gate.",
    }
    return result


if __name__ == "__main__":
    print(json.dumps(evaluate(), ensure_ascii=False))
