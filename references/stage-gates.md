# Stage Gates & Exit Criteria (Stages 0–5)

Each stage has explicit deliverables and a gate check. Record gate completion with:
`python3 <SKILL_ROOT>/scripts/sci_research.py gate --project <PROJECT_ROOT> --stage <N> --note "<summary>"`

---

## Stage 0: Topic Scoping, Indicators & Framing (Human Gate)
**Goal:** Survey what studies exist, extract their core indicators, pinpoint key innovation levers, draft candidate titles, and lock one defensible direction.

- **Required Artifacts:** `docs/TOPIC_SCOPING.md` and `RESEARCH_CHARTER.md`
- **Checklist:**
  - [ ] Existing studies grouped into 3–5 clear streams with representative papers and data requirements
  - [ ] Structural frameworks of 3–5 latest top-venue papers dissected (input → model → validation → output)
  - [ ] Literature model performance benchmark range (`low`, `high`, `sota`) collected and registered via `sci_research.py set-benchmark`
  - [ ] Core **Indicators & Metrics Matrix** extracted (definitions, hierarchy, data dependencies, and blind spots)
  - [ ] Key innovation levers explicitly identified (indicator / method / data-constraint / system-coupling)
  - [ ] 3–5 distinct, evidence-bound **candidate titles** drafted and compared on novelty & feasibility
  - [ ] One candidate selected and locked into `RESEARCH_CHARTER.md` (with primary metric, guardrails, and editable vs. locked surface)
- **Human Gate:** Present `docs/TOPIC_SCOPING.md` candidate titles and `RESEARCH_CHARTER.md` summary for user selection and sign-off before Stage 1/2.

---

## Stage 1: Data & Identifiability Audit (Human Gate)
**Goal:** Prevent building models that local data cannot statistically identify.

- **Required Artifact:** `docs/DATA_AUDIT.md`
- **Checklist:**
  - [ ] Actual files, row counts, time spans, and missingness inspected directly
  - [ ] Statistical bias check completed (truncation, censoring, selection bias, class imbalance, unit-of-analysis mismatch)
  - [ ] Data-leakage boundaries identified (temporal ordering, entity/group grouping)
  - [ ] Explicitly separated **what is identifiable now** vs. **what requires future data**
  - [ ] Modeling path selected (e.g., recurrent gap-time vs. truncated likelihood vs. cohort reconstruction)
- **Human Gate:** Confirm data assumptions and chosen modeling path with the user.

---

## Stage 2: Interface-First MVP & Synthetic Benchmark (Verify Gate)
**Goal:** Build a clean, decoupled codebase with a locked evaluator and verify unbiasedness before autonomous tuning.

- **Required Artifacts:**
  - `src/adapters.py` (data adapter interface decoupling raw schema from models)
  - `eval/eval_harness.py` (locked evaluation harness implementing `evaluator-contract.md`)
  - Passing unit tests (`tests/`)
  - Baseline run logged as `EXP-000` in `experiments/ledger.tsv`
- **Checklist:**
  - [ ] Future real datasets can be plugged in via config/column mapping without editing model code
  - [ ] Ground-truth synthetic or proxy benchmark verifies parameter recovery / expected direction
  - [ ] Unit tests pass cleanly with zero warnings/NaNs

---

## Stage 3: Bounded Autonomous Experiment Loop
**Goal:** Iteratively improve over `EXP-000` through disciplined, single-hypothesis experiments.

- **Required Artifacts:**
  - Updated `experiments/ledger.tsv` (every attempt logged, including reverts)
  - Versioned outputs in `outputs/`
- **Loop Discipline:**
  - One hypothesis per iteration; smallest reversible diff.
  - Run locked `eval/eval_harness.py`; keep only when `guardrail_pass == true` AND primary metric improves beyond noise.
  - **Stuck / Pivot Rule:** After 3 consecutive non-improving experiments, inspect error cases and change modeling family or feature representation instead of micro-tuning.
  - Stop when target metric is reached or batch budget (`max_iterations`) is exhausted.

---

## Stage 4: Rigor & Validity Verification (Audit Gate)
**Goal:** Confirm the winning result is scientifically real, not an artifact of overfitting or lucky splits.

- **Required Artifact:** `docs/RIGOR_AUDIT.md`
- **Checklist:**
  - [ ] Winning method outperforms simple domain baseline on held-out / grouped / temporal split
  - [ ] Ablation study shows which component actually drives the gain
  - [ ] Sensitivity analysis conducted on key engineering thresholds (e.g., window size, regularization, missing-value handling)
  - [ ] Error analysis and failure cases documented honestly
  - [ ] Negative results and scope boundaries explicitly listed

---

## Stage 5: Evidence & Paper Packaging (Deliverable)
**Goal:** Package verified experimental evidence and assemble a submission-ready manuscript following [paper-writing-pipeline.md](paper-writing-pipeline.md).

- **Required Artifacts:**
  - `reports/research_summary.md` (via `sci_research.py report`)
  - `reports/PAPER_BLUEPRINT.md` (via `sci_research.py paper-pack`, with Claim-Evidence map, Section 2 Overview Framework ↔ subsection mapping, and Figure storyboard)
  - Publication-ready diagnostic figures in `outputs/figures/` (including **Fig. 1 Overview Framework**)
- **Checklist:**
  - [ ] Every headline claim cites an exact `exp_id` from `experiments/ledger.tsv` and is benchmarked against Stage 0 literature performance
  - [ ] Section 2 starts with **2.1 Overview Framework (+ Fig. 1)** and maps every component 1-to-1 to subsections 2.2, 2.3, ...
  - [ ] Results drafted with `results` (看图说话大师), Discussion grounded in `docs/RIGOR_AUDIT.md`, Conclusion drafted with `closing-speaker` (四辩)
  - [ ] Abstract and Highlights distilled **last** with `closing-speaker` (四辩) after the full draft is complete
  - [ ] All manuscript prose checked with `be-human-and-less-defense`, and all inserted references verified via `zotero-use`
  - [ ] All figures visually inspected (no overlapping labels, readable axes, clear legends)
