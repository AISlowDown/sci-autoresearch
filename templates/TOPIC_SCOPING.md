# Topic Scoping, Background & Literature Benchmark (Stage 0): {{TITLE}}

- **Created (UTC):** {{CREATED_AT}}
- **Purpose:** Build the project background before writing code: map existing studies, dissect latest papers' structural frameworks, collect typical literature model performance benchmarks, extract indicators, pinpoint innovation levers, and draft candidate titles.

---

## 1. 现有研究脉络（Existing Research Landscape）
*按研究流派/范式/系统层级归纳已有研究，明确前人已经做到了哪一步。*

| 研究流派 / 方向 | 代表性文献（作者, 年份, 期刊） | 核心方法 / 模型 | 依赖数据条件 | 主要结论与局限 |
| :--- | :--- | :--- | :--- | :--- |
| 流派 1： | | | | |
| 流派 2： | | | | |
| 流派 3： | | | | |

---

## 2. 最新论文的结构框架拆解（Structural Frameworks of Latest Papers）
*拆解近 2–3 年顶刊/顶会代表性论文的整体结构，提炼本领域认可的标准研究范式与模块衔接。*

| 最新代表论文 | 问题与输入层 | 特征 / 机理层 | 核心建模层 | 验证协议（划分/对比/消融） | 决策 / 应用输出层 | 可借鉴的结构亮点 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Paper 1 | | | | | | |
| Paper 2 | | | | | | |
| Paper 3 | | | | | | |

---

## 3. 文献典型模型性能基线（Literature Model Performance Benchmark）
*收集主流模型在公开或实际数据集上的一般性能表现，作为后续 Stage 3–5 评判自研模型效果的外部参照系（同步通过 `sci_research.py set-benchmark` 写入状态机）。*

| 来源文献 | 模型类型 | 数据集规模与口径（如全量/仅故障） | 验证切分方式 | 核心指标（如 C-index / AUC / RMSE） | 报告性能数值 | 与本项目可比性说明 |
| :--- | :--- | :--- | :--- | :--- | :---: | :--- |
| 传统基线 | | | | | | |
| 统计/生存模型 | | | | | | |
| 机器学习/深度学习 | | | | | | |
| 当前 SOTA | | | | | | |

- **文献典型性能区间（Typical Range）：** `[low, high]`（指标：`{{METRIC_NAME}}`）
- **参考 SOTA 上界：** `TBD`
- **口径差异提醒（Comparability Caveat）：** *说明数据集完整性、时间跨度或评价口径差异，避免跨数据集机械硬比。*

---

## 4. 指标体系矩阵（Indicators & Metrics Matrix）
*系统梳理上述研究使用的核心指标（评价指标、风险/状态指标、关键输入/输出变量），识别指标缺口与数据瓶颈。*

| 指标名称（中/英） | 所属维度 / 层级 | 数学定义或计算口径 | 数据依赖（是否需全量/高频数据） | 现有不足（静态/有偏/不可识别等） |
| :--- | :--- | :--- | :--- | :--- |
| Indicator 1 | | | | |
| Indicator 2 | | | | |
| Indicator 3 | | | | |

---

## 5. 研究缺口与关键创新点（Gaps & Key Innovation Levers）
*将“现有研究 × 论文结构框架 × 指标体系 × 性能瓶颈 × 数据约束”交叉对照，提炼可验证的创新点。*

| 编号 | 创新类型 | 现有研究的明确缺口（Gap） | 拟提出的关键创新点（Innovation） | 可验证性 / 预期证据 |
| :---: | :--- | :--- | :--- | :--- |
| **IN-1** | 指标创新（Indicator） | | | |
| **IN-2** | 方法/模型创新（Method） | | | |
| **IN-3** | 数据约束突破（Data/Identifiability） | | | |
| **IN-4** | 系统/跨尺度耦合（System） | | | |

---

## 6. 潜在题目拟定与优选（Candidate Titles & Selection）
*基于上述指标与创新点拟定 3–5 个具体、无堆砌、证据可支撑的候选题目，供 Stage 0 人工门禁拍板。*

| 编号 | 潜在题目（中/英文） | 核心依赖 Indicator | 对应创新点 | 数据可行性（高/中/低） | 目标期刊定位 | 选定状态 |
| :---: | :--- | :--- | :---: | :---: | :--- | :---: |
| **T1** | | | IN- | | | [ ] |
| **T2** | | | IN- | | | [ ] |
| **T3** | | | IN- | | | [ ] |

### 最终选定理由（锁定后同步写入 `RESEARCH_CHARTER.md`）
- **选定题目：**
- **舍弃其他候选的主要原因：**
