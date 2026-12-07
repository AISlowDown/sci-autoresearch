# Paper Writing Blueprint (Stage 5): {{TITLE}}

- **Generated (UTC):** {{GENERATED_AT}}
- **Primary Metric:** `{{METRIC_NAME}}` (`{{DIRECTION}}`)
- **Best Kept Experiment:** `{{BEST_EXP_ID}}` → `{{BEST_METRIC}}`
- **Literature Benchmark Verdict:** `{{BENCHMARK_VERDICT}}`

---

## 1. Claim-to-Evidence Binding Table (主张-证据溯源表)
*正文、结论与摘要中的每条核心结论必须绑定到具体 `exp_id` 和图表，严禁脱靶或编造数字。*

| Claim ID | 核心主张（Claim） | 支撑实验 `exp_id` | 关键数值 / 置信区间 | 对应图表 | 适用边界（Scope） |
| :---: | :--- | :---: | :---: | :---: | :--- |
| C1 | | {{BEST_EXP_ID}} | {{BEST_METRIC}} | Fig. 2 / Table 1 | |
| C2 | | | | | |
| C3 | | | | | |

---

## 2. Section 2: Materials & Methods — 框架图与二级标题映射
*根据本项目实际实验设计动态调整组件数量，确保 **2.1 整体框架图（Fig. 1）** 中的每个模块与后续二级标题 **一一对应**。*

- **2.1 Overview Framework（整体研究框架）**
  - 对应图件：**Fig. 1**（使用 `designing-academic-method-figures` 设计方法框架图，展示输入数据约束 → 核心模块 → 验证与决策输出）
- **组件 ↔ 二级标题映射表：**

| 框架图模块（Fig. 1） | 对应二级标题 | 核心输入 / 输出 | 对应代码/审计依据 |
| :--- | :--- | :--- | :--- |
| Module A | 2.2 | | `docs/DATA_AUDIT.md`, `src/adapters.py` |
| Module B | 2.3 | | `src/` |
| Module C | 2.4 | | `eval/eval_harness.py` |
| Module D（按需增删） | 2.5 | | `docs/RIGOR_AUDIT.md` |

---

## 3. Figure & Table Storyboard（图表故事板）

| 编号 | 图表类型 | 核心展示内容 | 一句话核心结论（Take-home Message） | 绘图 / 解读技能 |
| :---: | :--- | :--- | :--- | :--- |
| **Fig. 1** | 整体方法框架图 | Section 2.1 Overview Framework | | `designing-academic-method-figures` |
| **Fig. 2** | 主结果对比图 | 自研模型 vs 基线 vs 文献性能区间 | | `nature-figure` + `results` |
| **Fig. 3** | 机制/消融/敏感性图 | 关键组件贡献或稳健性验证 | | `nature-figure` + `results` |
| **Table 1** | 汇总指标表 | 保留实验与文献基线对照 | | `experiments/ledger.tsv` |

---

## 4. Chapter-by-Chapter Writing Checklist（分章节技能执行清单）

- **全局贯穿规则（所有章节均适用）**：
  - 全程套用 **`be-human-and-less-defense`**（从初稿起即保持自然学术人声，减少防御性套话、AI 填充词与堆砌括号）
  - 所有文献查证、正文引用插入与参考文献表生成统一调用 **`zotero-use`**（杜绝手打或未核验文献）
- [ ] **Title**：基于 `docs/TOPIC_SCOPING.md` 候选题目，用 `good-title-half-success` 最终定题
- [ ] **1. Introduction**：基于 `docs/TOPIC_SCOPING.md` 与精读文献，用 `reference-grounded-introduction-writer` 起草（P1 宏观数据 → P2 焦点 → P3 流派综合 1–2 段 → P4 Gap → P5 末段合并 + 1–2 句贡献 + 引用审计）
- [ ] **2. Materials & Methods**：先定 **2.1 Overview Framework + Fig. 1**，再按实验设计将组件逐一展开为 2.2 / 2.3 / 2.4...
- [ ] **3. Results**：围绕各实验结果与图件，用 **`results`（看图说话大师）** 组织“分析目的 → 证据发现 → 简短小结”，并对照文献性能基线
- [ ] **4. Discussion**：用 `discussion` 技能（或 `results` Discussion 模块 + `docs/RIGOR_AUDIT.md`）展开机理解释、对比文献、工程价值与局限性
- [ ] **5. Conclusion**：用 **`closing-speaker`（四辩）** 凝练核心结论与价值
- [ ] **Abstract & Highlights（全文定稿后最后执行）**：全稿完成后，用 **`closing-speaker`（四辩）** 提炼摘要与投稿亮点

---

## 5. Retained Experiments Snapshot（自动导入自 `experiments/ledger.tsv`）

{{KEPT_EXPERIMENTS_TABLE}}
