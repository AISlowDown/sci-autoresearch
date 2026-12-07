# Stage 5 Paper Writing Pipeline (Skill-Orchestrated IMRaD Assembly Line)

Once Stages 0–4 pass their gates, execute manuscript drafting in this strict sequence so every section stays grounded in verified experiments and literature benchmarks.

## End-to-End Chapter & Skill Routing

| Order | Manuscript Section | Input Evidence from Stages 0–4 | Primary Skill (if installed) | Portable Fallback / Rules |
| :---: | :--- | :--- | :--- | :--- |
| **1** | **Title** | `docs/TOPIC_SCOPING.md` (Section 6) | `good-title-half-success` | Evidence-bound, no buzzword piling, reflects data constraint + core method/indicator. |
| **2** | **Section 1: Introduction** | `docs/TOPIC_SCOPING.md` (Sections 1–5) + inspected PDFs | `reference-grounded-introduction-writer` | P1 macro quantitative data → P2 focal process → P3 synthesized streams (1–2 paras) → P4 consequential gap → P5 merged closing (setting + objectives + concise 1–2 sentence contribution) + citation audit. |
| **3** | **Section 2: Materials & Methods** | `docs/DATA_AUDIT.md`, `src/`, `eval/eval_harness.py` | `designing-academic-method-figures` (for Fig. 1) | **Adaptive to experimental design:** start with **2.1 Overview Framework** + an overall framework diagram (**Fig. 1**), then map every core component in Fig. 1 one-to-one into subsections **2.2, 2.3, 2.4...** |
| **4** | **Section 3: Results** | `experiments/ledger.tsv`, `outputs/figures/`, literature benchmark | `nature-figure` (plots) + **`results`** (Result Explainer / 看图说话大师) | Describe each experiment's results through *analytical purpose → evidence-grounded findings → brief takeaway*, cross-linking figures/tables and benchmarking against Stage 0 literature ranges. Apply `be-human-and-less-defense`. |
| **5** | **Section 4: Discussion** | `docs/RIGOR_AUDIT.md`, negative results, literature benchmark | `discussion` skill (if installed; else `results` Discussion module + `plain-academic-writing`) | Explain *why* performance differs from literature baselines, interpret mechanisms/ablations, state operational value, and disclose scope boundaries & limitations honestly. |
| **6** | **Section 5: Conclusion** | Full drafted Sections 1–4 + `CLAIM_EVIDENCE_MAP` | **`closing-speaker` (四辩)** | Distill core takeaways and broader value cleanly without repeating a laundry list of numbers. |
| **7** | **Abstract & Highlights (Final Step)** | **Completed full manuscript** (after Sections 1–5 are done) | **`closing-speaker` (四辩)** | Extract high-density Abstract and Highlights *last* so every number and claim matches the finished manuscript 100%. |

## Cross-Cutting Global Layers (Apply Throughout ALL Sections)

| Global Layer | Skill (if installed) | Mandate |
| :--- | :--- | :--- |
| **Prose Style & Tone** | **`be-human-and-less-defense`** | Apply automatically from the very first draft across all sections (Introduction, Methods, Results, Discussion, Conclusion, Abstract, Captions) to eliminate AI filler, unnecessary defensive hedging, mechanical delta strings, stacked parentheses, and semicolons while preserving technical precision. |
| **Reference Insertion & Audit** | **`zotero-use`** | Use `zotero-use` whenever searching, verifying, inserting, or formatting citations and reference lists from the local Zotero library—never hand-type unverified bibliographic metadata. |

## Non-Negotiable Quality Rules
1. **Fig. 1 ↔ Section 2 One-to-One Alignment:** Every box/module drawn in the Section 2.1 Overview Framework figure must appear as a matching subsection (2.2, 2.3, ...) in the same order and with identical terminology.
2. **Claim–Evidence Traceability:** Every quantitative claim in Results, Discussion, Conclusion, and Abstract must trace to an exact `exp_id` in `experiments/ledger.tsv` or a verified reference in `docs/TOPIC_SCOPING.md`.
3. **Abstract Last:** Never freeze the Abstract before Conclusion and Results are finalized; always run `closing-speaker` as the final synthesis pass.
