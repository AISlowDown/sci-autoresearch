# Stage 0 Guide: From Research Landscape to Candidate Titles

Before writing code or locking a hypothesis, complete the **4-Step Topic Scoping Funnel** inside `docs/TOPIC_SCOPING.md`:

## Step 0.1 — Map Existing Studies (有哪些研究)
- Do not list papers as a flat bibliography. Group them into **3–5 methodological or conceptual streams** (e.g., physical/mechanistic models, statistical survival models, ML black-box predictors, system-level resilience frameworks).
- For each stream, record:
  1. Representative papers (classic + recent 5 years)
  2. Core method/assumption
  3. **Data requirements** (e.g., full asset GIS vs. failure-only logs)
  4. Where that stream breaks down in practice.

## Step 0.2 — Dissect Latest Papers' Structural Frameworks (最新论文结构框架)
- Select 3–5 recent (last 2–3 years) high-impact papers in the target journal tier and decompose their structural blueprint:
  - Problem & input boundary → Feature/physics layer → Core model → Validation protocol (split, baselines, ablations) → Operational/decision output.
- Identify which structural modules are field-standard expectations (e.g., grouped/temporal validation, uncertainty quantification, spatial interpretability) so your own workflow does not miss reviewer-expected components.

## Step 0.3 — Collect Literature Model Performance Benchmarks (文献一般模型性能)
- Record typical reported performance across model families (simple baseline, statistical/survival, ML/DL, SOTA) along with **dataset scope, sample size, split protocol, and exact metric**.
- Register the benchmark band into the project state machine:
  ```bash
  python3 <SKILL_ROOT>/scripts/sci_research.py set-benchmark \
    --project ./my-study --low 0.65 --high 0.78 --sota 0.82 \
    --source "Recent 2023-2025 domain reviews" \
    --caveat "Note dataset completeness / split differences"
  ```
- During Stage 3–5, `status` and `report` will automatically position your proposed model against this external benchmark band (`BELOW TYPICAL` / `WITHIN TYPICAL` / `EXCEEDS TYPICAL` / `EXCEEDS SOTA`).

## Step 0.4 — Extract the Indicator Matrix (这些研究有什么 Indicators)
- Indicators are the operational backbone of empirical research. Extract a structured table of:
  - **Outcome / Performance Indicators** (e.g., break rate, C-index, recovery time, resilience triangle area, recurrence probability $P(U \le H \mid U > u)$)
  - **State / Risk / Explanatory Indicators** (e.g., pipe age, frailty index $\hat{z}_i$, hydraulic head loss, redundancy index)
- Explicitly flag **indicator blind spots**:
  - Indicators that are biased under incomplete data (e.g., naive failure rate without unfailed denominator)
  - Indicators that are purely static when the system deteriorates dynamically
  - Indicators that conflate two distinct mechanisms (e.g., unobserved pipe heterogeneity vs. state-dependent wear).

## Step 0.5 — Pinpoint Key Innovation Levers (提炼关键创新点)
Cross-check the Study Landscape × Indicator Matrix × Real Data Constraints to derive concrete innovations across four levers:
1. **Indicator Innovation:** Proposing a bias-corrected, dynamic, or decomposable indicator.
2. **Methodological Innovation:** Handling truncation, censoring, frailty, causality, or multi-source fusion.
3. **Data-Constraint Breakthrough:** Achieving unbiased inference under realistic incomplete/scarce data.
4. **System / Decision Coupling:** Linking micro-level failure indicators directly to network-level resilience or maintenance economics.

*Filter out weak innovations:* "Applying model X to city Y" without a methodological, indicator, or data-constraint breakthrough is usually a weak framing.

## Step 0.6 — Draft & Score 3–5 Candidate Titles (拟定潜在题目)
- Draft **3–5 distinct candidate titles** (not trivial word rewrites — each should reflect a different positioning or innovation emphasis).
- Good candidate titles follow **Evidence-Bound Title Rules**:
  - Name the **core problem/constraint**, the **key method or indicator**, and the **domain/scope**.
  - Avoid buzzword stacking ("Smart AI Big-Data Novel Hybrid Framework for...").
  - Every claim implied in the title must be testable in Stages 2–4.
- Score each candidate on **Novelty**, **Indicator Clarity**, **Data Feasibility**, and **Venue Fit**, then present the table at the **Stage 0 Human Gate** for the researcher to pick one and lock `RESEARCH_CHARTER.md`.
