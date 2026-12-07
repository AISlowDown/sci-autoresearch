# Data & Statistical Identifiability Audit (Stage 1)

## 1. Inventory of Available Data
| Dataset / File | Rows | Entities | Time Span | Key Missingness / Notes |
| :--- | :---: | :---: | :---: | :--- |
| | | | | |

## 2. Statistical Trap & Bias Screening
- **Denominator / Selection Bias:** (e.g., failure-only logs? right truncation? left truncation?)
- **Entity Grouping & Leakage Risk:** (e.g., repeated records per pipe/patient/site? requires grouped or temporal split?)
- **Duplicate / Rework Noise:** (e.g., short-window repeated events?)
- **Lifecycle / State-Reset Events:** (e.g., replacements or decommissioning?)

## 3. Identifiability Boundary
- **Statistically identifiable with current data:**
- **NOT identifiable until future data arrives:**

## 4. Selected Modeling Path & Data Adapter Contract
- **Chosen Path:**
- **Adapter Interface Needed:** (what schema/columns future real data will map into `src/adapters.py`)
