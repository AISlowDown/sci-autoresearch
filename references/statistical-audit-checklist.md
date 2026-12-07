# Statistical & Data Identifiability Audit Checklist (Stage 1)

Run through these checks before designing models or launching autonomous loops:

## 1. Denominator & Selection Bias
- **Missing Unfailed / Negative Population?** (e.g., maintenance-only or event-only logs)
  - *Trap:* Standard survival/classification models severely underestimate lifetimes or inflate base rates.
  - *Remedies:* Recurrent gap-time entry at 1st observed event (Path 1), truncated conditional likelihood (Path 2), or macro cohort reconstruction (Path 3).
- **Observation Window Boundaries:**
  - Left truncation (subjects already old at `T_start`) and right censoring (subjects still event-free at `T_end`).

## 2. Unit of Analysis & Grouping Leakage
- **Repeated Measures on Same Entity?** (same pipe, patient, sensor, site)
  - *Trap:* Random row-level train/test split leaks entity identity across folds, inflating test metrics.
  - *Remedy:* Always use entity-grouped splits (`GroupKFold` / entity holdout) or temporal forward splits.
- **Duplicate / Rework Events:**
  - Short-interval repeated logs (e.g., 1–10 day repair rework) artificially create near-zero gap times and distort hazard functions. Always audit inter-event time histograms first.

## 3. Lifecycle & State-Reset Events
- Do replacement, decommissioning, or regime-change events terminate an entity's lifecycle?
- Never treat a decommissioned/replaced asset as "survived until `T_end`".

## 4. Target & Feature Leakage
- Does any covariate contain post-outcome information (e.g., repair cost, repair duration, future inspection count, or end-of-period aggregate stats)?
- Ensure all features at time $t$ use strictly information available at or before $t$.

## 5. Sample Size & Degrees of Freedom
- Rule of thumb for regression/survival models: maintain $\ge 10$ observed events per model parameter (EPV $\ge 10$), or use explicit L2/Bayesian regularization and parametric assumptions when events are sparse.
