# Research Charter: {{TITLE}}

- **Created (UTC):** {{CREATED_AT}}
- **Primary Metric:** `{{METRIC_NAME}}` (`{{DIRECTION}}`, target: `{{TARGET}}`)
- **Stage 3 Experiment Budget:** {{MAX_ITERATIONS}} iterations

## 1. Core Scientific Question
> *State the exact research problem in 1–2 crisp sentences.*

## 2. Falsifiable Hypotheses
- **H1 (Primary):**
- **H0 / Competing Alternative:**

## 3. Literature Anchors & Baselines
| Reference / Method | Key Assumption | Known Gap / Limitation |
| :--- | :--- | :--- |
| Baseline 1 | | |
| Anchor Paper 1 | | |

## 4. Surface Separation (Autoresearch Safety Contract)
- **LOCKED Surface (never edited during Stage 3):**
  - `eval/eval_harness.py`
  - Raw data files & held-out split definitions
- **EDITABLE Surface (Stage 3 autonomous search space):**
  - `src/` (feature engineering, model architecture, regularization, loss functions)

## 5. Guardrail Constraints (Must ALL Pass to Keep an Experiment)
- [ ] Zero `NaN`/`Inf` predictions
- [ ] Zero entity/temporal data leakage
- [ ] Runtime within budget
- [ ] Beats trivial baseline
