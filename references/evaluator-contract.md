# Locked Evaluator Contract (Stage 2 & Stage 3)

In `sci-autoresearch`, the evaluation script (`eval/eval_harness.py`) is **locked** before Stage 3 begins.
It must print a single valid JSON object on the final line of stdout matching this schema:

```json
{
  "primary_metric": 0.6984,
  "metric_name": "c_index_test",
  "direction": "maximize",
  "guardrail_pass": true,
  "guardrails": {
    "zero_nan_predictions": true,
    "runtime_under_60s": true,
    "no_entity_leakage": true,
    "beats_trivial_baseline": true
  },
  "secondary_metrics": {
    "c_index_train": 0.7998,
    "frailty_spearman_r": 0.6878
  },
  "notes": "Pipe-grouped 70/30 holdout split (seed=123)"
}
```

## Required Fields
- `primary_metric` (`float`): The single decision metric compared across iterations.
- `guardrail_pass` (`bool`): Must be `true` for any experiment to be marked `keep`. Even if `primary_metric` improves, a failed guardrail (`false`) forces `revert`.
- `guardrails` (`dict[str, bool]`): Explicit scientific safety checks (leakage, NaN/Inf, runtime budget, calibration/stability bounds).

## Keep / Revert Policy
1. `guardrail_pass == false` → **REVERT** (always).
2. `primary_metric` improves over `best_metric` by at least `min_delta` (default `1e-4`) → **KEEP** and update `best_metric`.
3. Otherwise → **REVERT** (log hypothesis and diagnosis in `experiments/ledger.tsv`).
