# sci-autoresearch

> **An End-to-End 6-Stage Scientific Research Workflow & Agent Skill** — upgrading Karpathy-style `autoresearch` from a single-metric hill-climbing loop into a complete, auditable, shareable scientific research pipeline.

## 为什么做 `sci-autoresearch`？（相比原版 `autoresearch` 的升级）

原版 `autoresearch` 非常适合“数据干净、问题明确、单指标刷分”的模型训练循环，但在真实科研（尤其是实证、工程、环境、医学与数据受限课题）中用起来往往不顺手：
1. **缺少前半段**：没有科学问题与文献锚定，也没有**数据摸底与统计可识别性审计**（例如仅有故障工单而缺失未故障分母、存在右截断/实体泄漏时，直接开刷指标只会刷出虚假高分）。
2. **等数据时卡死**：真实课题常面临数据分批到位，原流程没有**“接口先行 + 已知真值仿真基准（MVP & Ground-Truth Benchmark）”**阶段，导致拿到新数据又要推倒重写。
3. **缺少人机协同门禁**：强行 `NEVER STOP` 容易在方向或指标定义有误时白烧算力；合理的方式是 **前段人工门禁定方向（Stage 0–2）+ 中段锁死评测自动跑循环（Stage 3）+ 后段严谨性复核与论文证据打包（Stage 4–5）**。
4. **缺少科研级严谨性**：单靠一个标量分数不够发表，必须自带**护栏约束（Guardrails）**、消融/基线对比、敏感性检验与负结果账本。

## 6 阶段完整科研生命周期

```
Stage 0: Topic Scoping & Background      (研究脉络 → 最新论文框架 → 文献性能基线 → Indicators → 创新点 → 潜在题目) [Human Gate]
   │
Stage 1: Data & Identifiability Audit    (数据摸底、截断/删失/泄漏审计、选路)   [Human Gate]
   │
Stage 2: Interface & MVP Benchmark       (数据适配器接口 + 锁死评测 + 仿真验证) [Verify Gate]
   │
Stage 3: Bounded Autonomous Loop         (受控 Autoresearch：单假设→实验→账本)  [Autonomous Loop]
   │
Stage 4: Rigor & Validity Verification   (消融、敏感性、防泄漏、负结果边界审计) [Audit Gate]
   │
Stage 5: Evidence & Paper Packaging      (论文级图表、可复现报告、无缝衔接写作) [Deliverable]
```

> **支持灵活切入**：已有数据和清晰问题时，可直接从 Stage 1 或 Stage 3 切入，无需机械重跑前面阶段。

## 一键安装为 Agent Skill（跨平台）

支持 **Antigravity**、**Claude Code**、**Codex**、**Gemini CLI**（纯 Python 3.9+ 标准库，零外部依赖）：

```bash
# 安装到 Antigravity（默认）
bash install.sh antigravity

# 或安装到 Claude Code / Codex / 自定义目录
bash install.sh claude
bash install.sh codex
bash install.sh /path/to/custom/skills
```

## CLI 命令行快速上手

```bash
# 1. 初始化一个标准 6 阶段科研项目
python3 scripts/sci_research.py init \
  --project ./my-study \
  --title "Failure-Only Pipe Recurrent Survival Study" \
  --metric "c_index_test" \
  --direction maximize \
  --max-iterations 15

# 2. 录入文献典型模型性能基线（作为项目 Background 对标标尺）
python3 scripts/sci_research.py set-benchmark \
  --project ./my-study --low 0.65 --high 0.78 --sota 0.82 \
  --source "Domain Review 2023-2025" --caveat "注意全量台账与仅故障口径差异"

# 3. 查看当前阶段、门禁与自研模型 vs 文献性能基线对标结果
python3 scripts/sci_research.py status --project ./my-study

# 3. 校验产物并通过阶段门禁
python3 scripts/sci_research.py gate --project ./my-study --stage 0 --note "Charter confirmed"
python3 scripts/sci_research.py gate --project ./my-study --stage 1 --note "Path-1 gap-time selected"

# 4. 运行锁死评测脚本（验证 JSON 契约与护栏）
python3 scripts/sci_research.py run-eval --project ./my-study

# 5. 记录单假设实验（自动更新最佳指标与连续 3 次无提升转向预警）
python3 scripts/sci_research.py log --project ./my-study \
  --exp-id EXP-000 \
  --hypothesis "Stratified Cox PWP-GT baseline" \
  --change "Initial Path-1 baseline" \
  --metric 0.6258 --guardrail-pass true --decision baseline

# 6. 一键生成可审计科研总结报告与 Stage 5 论文写作蓝图
python3 scripts/sci_research.py report --project ./my-study
python3 scripts/sci_research.py paper-pack --project ./my-study
```

## 项目目录结构

```
sci-autoresearch/
├── SKILL.md                             # 标准跨平台 Agent Skill 定义
├── install.sh                           # 一键安装脚本
├── README.md                            # 开源使用文档
├── scripts/
│   └── sci_research.py                  # 零依赖科研状态机 CLI
├── references/
│   ├── topic-scoping-guide.md           # Stage 0 选题漏斗指南（研究→框架→性能基线→指标→创新点→潜在题目）
│   ├── stage-gates.md                   # 6 阶段门禁与交付物标准
│   ├── statistical-audit-checklist.md   # 统计偏差/截断/泄漏自检清单
│   ├── evaluator-contract.md            # 锁死评测脚本 JSON 契约
│   └── paper-writing-pipeline.md        # Stage 5 分章节写作流水线与技能编排
├── templates/
│   ├── TOPIC_SCOPING.md                 # Stage 0 选题、文献性能基线与候选题目模板
│   ├── RESEARCH_CHARTER.md              # Stage 0 研究章程模板
│   ├── DATA_AUDIT.md                    # Stage 1 数据与可识别性审计模板
│   ├── RIGOR_AUDIT.md                   # Stage 4 严谨性复核模板
│   ├── PAPER_BLUEPRINT.md               # Stage 5 论文写作蓝图（主张-证据表 + 2.1 框架映射 + 图表故事板）
│   ├── adapter_interface.py             # Stage 2 数据适配器接口模板
│   └── eval_harness.py                  # Stage 2/3 锁死评测脚本模板
└── tests/
    └── test_cli.py                      # 端到端自动化测试
```

## 运行测试

```bash
python3 -m unittest discover -s tests -v
```
