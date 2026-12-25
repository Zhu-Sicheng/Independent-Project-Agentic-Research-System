# Project Summary — Slides 7–12 中英对照 / Bilingual Translation

Source: `project_summary.pptx` (12 slides, 2026-12-13). Slides 7–12 covered.
Slides 1–6 are the framework part; slides 7–12 are the comparison-experiment part.

## 术语对照 / Terminology

| 中文 | English used here |
|---|---|
| 有 debater（基础信息） | with debater (basic information) |
| 无 debater | without debater |
| 有 debater（字段信息） | with debater (field information) |
| 有 debater（全面信息） | with debater (full information) |
| 两组配置 | the two configurations |
| 唯一因子 | unique factors |
| 同时>0 | both OOS and holdout > 0 |
| 逐 idea 配对 | per-idea paired comparison |
| idea unit / unit | idea unit (unit) |
| 展示层 | display layer |
| 优质 accept | high-quality accept (good accept) |
| 样本外验证 OOS | out-of-sample validation (OOS) |
| 最终 holdout | final holdout |

---

## Slide 7 — 对比实验设计 / Comparison Experiment Design

**中文原文**

- 副标题：复用相同假设，只切换 debater 的存在性与信息量；实验 5 为同表达式受控对照
- 表格：

| 实验 | 两组配置（全称） | idea 数 | 唯一因子（两组） | 并行方式 |
|---|---|---|---|---|
| 实验 1 | 有 debater（基础信息） vs 无 debater | 500 个 | 353 / 358 | 7 个 worker × 2 组 |
| 实验 2 | 有 debater（字段信息） vs 有 debater（基础信息） | 500 个 | 511 / 504 | 7 个 worker × 2 组 |
| 实验 3 | 有 debater（全面信息） vs 有 debater（字段信息） | 500 个 | 509 / 512 | 7 个 worker × 2 组 |
| 实验 4 | 有 debater（全面信息） vs 无 debater | 500 个 | 442 / 473 | 24 worker（限流 9 条 pipeline） |
| 实验 5 | 同表达式、同 IS 证据：无 debate vs 有 debate | — | 3703 条表达式 | 两条 reviewer 条件 |

- 共同设置：
  - 实验 1–4 复用 2026-11-27 campaign 的同一批 Agent-1/2 产物（51 组 unit），同一 unit 使用同一份假设。
  - 相同参数：rounds=2、max_idea_rounds=2、max_evals=8、max_expressions_per_idea=2。
  - 统一精简评估：关闭 IS stability battery、跳过逐图渲染，保留 OOS/holdout 指标计算；两组一致。
  - 指标：唯一因子数、accept/optimize/abandon、IS、OOS/holdout、因子集合 Jaccard、逐 idea 配对；实验 5 另加 bootstrap CI、Fisher 与 McNemar。

**English translation**

- Subtitle: *The same hypotheses are reused; only the presence and information level of the debater are toggled. Experiment 5 is a controlled comparison on identical expressions.*

| Experiment | Two configurations (full names) | No. of ideas | Unique factors (two configurations) | Parallelism |
|---|---|---|---|---|
| Experiment 1 | With debater (basic information) vs without debater | 500 | 353 / 358 | 7 workers × 2 groups |
| Experiment 2 | With debater (field information) vs with debater (basic information) | 500 | 511 / 504 | 7 workers × 2 groups |
| Experiment 3 | With debater (full information) vs with debater (field information) | 500 | 509 / 512 | 7 workers × 2 groups |
| Experiment 4 | With debater (full information) vs without debater | 500 | 442 / 473 | 24 workers (at most 9 pipelines concurrently) |
| Experiment 5 | Same expressions, same IS evidence: without debate vs with debate | — | 3,703 expressions | Two reviewer conditions |

- Shared settings:
  - Experiments 1–4 reuse the same Agent-1/2 outputs from the 2026-11-27 campaign (51 units); the same unit uses the same set of hypotheses in both configurations.
  - Identical parameters: rounds=2, max_idea_rounds=2, max_evals=8, max_expressions_per_idea=2.
  - Unified reduced evaluation: the IS stability battery is disabled and per-figure rendering is skipped, while OOS/holdout metrics are still computed for display. The setting is identical for both configurations.
  - Metrics: number of unique factors, accept/optimize/abandon, IS, OOS/holdout, factor-set Jaccard, and per-idea paired comparison; Experiment 5 additionally uses bootstrap CI, the Fisher exact test, and the McNemar test.

---

## Slide 8 — 大规模 campaign：规模与结果走势 / Large-Scale Campaigns: Scale and Result Trends

**中文原文**

- 副标题：四轮 campaign 的已评估表达式与样本外指标（展示层，非优化目标）
- 图表：柱状图为已评估表达式数量（275 / 518 / 554 / 504），折线为 OOS+holdout 同时为正的比例（22.4% / 36.2% / 39.5% / 41.7%）。
- 表格：

| 时间 | 唯一因子 | accept/opt/abandon | 同时>0 |
|---|---|---|---|
| 2026-11-01 | 256 | 4 / 43 / 228 | 22.4% |
| 2026-11-14/15 | 518 | 12 / 82 / 404 | 36.2% |
| 2026-11-22 | 525 | 9 / 99 / 446 | 39.5% |
| 2026-11-27 | 487 | 5 / 162 / 337 | 41.7% |

- 2026-11-27 的 campaign 首次全程启用 debater；其余三轮未启用 debater。
- 每轮参数、并行度与失败处理记录在各自 README；OOS/holdout 仅用于结果记录。
- 这些数字来自不同时间、不同配置的运行，仅作规模与走势参考。

**English translation**

- Subtitle: *Evaluated expressions and out-of-sample metrics of the four campaigns (display layer, not optimisation targets).*
- Chart: bars = number of evaluated expressions (275 / 518 / 554 / 504); line = share with both OOS and holdout positive (22.4% / 36.2% / 39.5% / 41.7%).
- Table:

| Date | Unique factors | accept / optimize / abandon | Both OOS and holdout > 0 |
|---|---|---|---|
| 2026-11-01 | 256 | 4 / 43 / 228 | 22.4% |
| 2026-11-14/15 | 518 | 12 / 82 / 404 | 36.2% |
| 2026-11-22 | 525 | 9 / 99 / 446 | 39.5% |
| 2026-11-27 | 487 | 5 / 162 / 337 | 41.7% |

- The 2026-11-27 campaign was the first to run with the debater enabled throughout; the other three campaigns did not use the debater.
- Parameters, degree of parallelism, and failure handling for each campaign are recorded in the respective README; OOS/holdout are used only for recording results.
- These figures come from runs at different times and with different configurations; they should be read only as a reference for scale and trend.

---

## Slide 9 — Debater A/B：因子集合与决策结构 / Debater A/B: Factor Sets and Decision Structure

**中文原文**

- 副标题：四组同 idea 对照；每个实验只切换 debater 的存在性或信息量。
- 图表：左图“因子集合 Jaccard（两组之间）”：实验 1–4 分别为 0.047 / 0.070 / 0.077 / 0.074。右图“optimize 决策占比（%，各组配置）”：实验 1 为 32.9 vs 12.6；实验 2 为 31.7 vs 31.5；实验 3 为 33.6 vs 30.3；实验 4 为 32.1 vs 12.3。
- 四组实验的因子集合重叠都很少（Jaccard 0.047–0.077）：同 idea 下，LLM 采样与 debater 反馈共同决定生成轨迹。
- 有 debater 的配置把更多候选判为 optimize（要求改写回答质疑），无 debater 的配置更多直接 abandon。
- accept 数量在两组之间接近；具体数值见下页表格。

**English translation**

- Subtitle: *Four same-idea comparisons; each experiment toggles only whether the debater is present or how much information it receives.*
- Charts: left, "Factor-set Jaccard (between the two configurations)": 0.047 / 0.070 / 0.077 / 0.074 for Experiments 1–4. Right, "Share of optimize decisions (%, by configuration)": Experiment 1, 32.9 vs 12.6; Experiment 2, 31.7 vs 31.5; Experiment 3, 33.6 vs 30.3; Experiment 4, 32.1 vs 12.3.
- In all four experiments, the two configurations' factor sets overlap very little (Jaccard 0.047–0.077): under the same ideas, LLM sampling and debater feedback jointly determine the generation trajectory.
- Configurations with a debater mark more candidates as optimize (requiring revisions that address its objections); configurations without a debater abandon more candidates directly.
- The number of accepts is similar between the two configurations; exact values are given in the table on the next slide.

---

## Slide 10 — Debater A/B：质量指标（仅记录数值） / Debater A/B: Quality Metrics (Recorded Values Only)

**中文原文**

- 副标题：IS / OOS / holdout 与 accept 计数；两组配置逐项对照。
- 表格：

| 实验 | 配置（全称） | 唯一因子 | accept | IS 中位数 | IS>1 | OOS>0 | holdout>0 | 同时>0 |
|---|---|---|---|---|---|---|---|---|
| 实验 1 | 有 debater（基础信息） | 353 | 22 | 0.182 | 37 | 52.0% | 44.3% | 28.0% |
| 实验 1 | 无 debater | 358 | 20 | 0.178 | 42 | 55.3% | 46.3% | 30.6% |
| 实验 2 | 有 debater（字段信息） | 511 | 34 | 0.209 | 62 | 56.2% | 49.3% | 35.0% |
| 实验 2 | 有 debater（基础信息） | 504 | 30 | 0.189 | 55 | 52.1% | 45.7% | 30.5% |
| 实验 3 | 有 debater（全面信息） | 509 | 26 | 0.193 | 47 | 53.8% | 46.0% | 31.6% |
| 实验 3 | 有 debater（字段信息） | 512 | 31 | 0.158 | 56 | 49.2% | 45.7% | 28.7% |
| 实验 4 | 有 debater（全面信息） | 442 | 24 | 0.187 | 52 | 56.9% | 46.6% | 34.0% |
| 实验 4 | 无 debater | 473 | 27 | 0.191 | 57 | 57.5% | 49.0% | 34.0% |

- 逐 idea 配对：
  - 实验 1：unit 最优 IS 均值 有 debater（基础信息）1.126 vs 无 debater 1.212；有交集 unit 15 个。
  - 实验 2：有 debater（字段信息）1.184 vs 有 debater（基础信息）1.186；实验 3：全面信息 1.096 vs 字段信息 1.114。
  - 实验 4：有 debater（全面信息）1.119 vs 无 debater 1.197；各实验配对 unit 数量 32–50 个。

**English translation**

- Subtitle: *IS / OOS / holdout and accept counts, compared configuration by configuration.*
- Table:

| Experiment | Configuration (full name) | Unique factors | accept | Median IS | IS>1 | OOS>0 | holdout>0 | Both>0 |
|---|---|---|---|---|---|---|---|---|
| Experiment 1 | With debater (basic information) | 353 | 22 | 0.182 | 37 | 52.0% | 44.3% | 28.0% |
| Experiment 1 | Without debater | 358 | 20 | 0.178 | 42 | 55.3% | 46.3% | 30.6% |
| Experiment 2 | With debater (field information) | 511 | 34 | 0.209 | 62 | 56.2% | 49.3% | 35.0% |
| Experiment 2 | With debater (basic information) | 504 | 30 | 0.189 | 55 | 52.1% | 45.7% | 30.5% |
| Experiment 3 | With debater (full information) | 509 | 26 | 0.193 | 47 | 53.8% | 46.0% | 31.6% |
| Experiment 3 | With debater (field information) | 512 | 31 | 0.158 | 56 | 49.2% | 45.7% | 28.7% |
| Experiment 4 | With debater (full information) | 442 | 24 | 0.187 | 52 | 56.9% | 46.6% | 34.0% |
| Experiment 4 | Without debater | 473 | 27 | 0.191 | 57 | 57.5% | 49.0% | 34.0% |

- Per-idea paired comparison:
  - Experiment 1: mean best IS Sharpe per unit — with debater (basic information) 1.126 vs without debater 1.212; 15 units overlap.
  - Experiment 2: with debater (field information) 1.184 vs with debater (basic information) 1.186; Experiment 3: full information 1.096 vs field information 1.114.
  - Experiment 4: with debater (full information) 1.119 vs without debater 1.197; the number of paired units ranges from 32 to 50 across experiments.

---

## Slide 11 — 实验 5：固定表达式 Reviewer A/B（受控对照） / Experiment 5: Fixed-Expression Reviewer A/B (Controlled Comparison)

**中文原文**

- 副标题：同一批 3703 条表达式、同一份 IS 证据，只切换是否给 reviewer 看 debater 质疑。
- 图表：左“accept 数量”：无 debate 56、有 debate 20。中“accepted-pool precision（OOS>0 且 holdout>0）”：0.750 vs 0.800（95% CI [0.625, 0.857] vs [0.600, 0.950]）。右“每 1000 个候选的优质 accept”：11.3 vs 4.3。
- precision 差值 +0.050，95% bootstrap CI [−0.171, +0.250]；Fisher 单侧 p = 0.453。
- McNemar（accept vs 非 accept）：无 debate 独有 accept 55 个，有 debate 独有 accept 19 个。
- 决策翻转：abandon→optimize 633、accept→optimize 22、accept→abandon 33、abandon→accept 11。
- 该实验把“表达式采样差异”排除，是本项目里唯一的同表达式受控对照。

**English translation**

- Subtitle: *The same 3,703 expressions and the same IS evidence; the only difference is whether the reviewer sees the debater's objections.*
- Charts: left, "Number of accepts": without debate 56, with debate 20. Middle, "Accepted-pool precision (OOS>0 and holdout>0)": 0.750 vs 0.800 (95% CI [0.625, 0.857] vs [0.600, 0.950]). Right, "High-quality accepts per 1,000 candidates": 11.3 vs 4.3.
- Precision difference: +0.050, 95% bootstrap CI [−0.171, +0.250]; one-sided Fisher p = 0.453.
- McNemar (accept vs non-accept): 55 accepts unique to the without-debate condition and 19 accepts unique to the with-debate condition.
- Decision flips: abandon→optimize 633, accept→optimize 22, accept→abandon 33, abandon→accept 11.
- This experiment removes "expression sampling differences" and is the only same-expression controlled comparison in this project.

---

## Slide 12 — 目前结论 / Current Conclusions

**中文原文**

- 框架层面
  - pipeline 端到端可稳定运行：四轮 campaign 从 275 条扩展到约 500 条唯一因子/轮。
  - 数据隔离被执行：优化 / 评审仅见 IS；OOS/holdout 只在展示层。
  - 工程化完整：campaign driver、日期化实验库、field cards、CI。
- Debater A/B
  - 同 idea 下两组因子集合几乎不重叠（Jaccard 0.047–0.077），debater 改变的是生成轨迹。
  - 有 debater 的配置 optimize 比例更高；accept 数量接近。
  - IS/OOS/holdout 方向在不同实验中不一致，单次差异在采样噪声内。
- 受控对照
  - 同表达式下，有 debate 的 accept 从 56 降到 20；precision 75%→80%，95% CI 跨 0（p=0.45）。
  - 每 1000 个候选的优质 accept 从 11.3 降到 4.3。
  - 更像“流程 / 审查改变器”，尚无“绩效提升器”的证据。
- 综合判断：debater 对因子绩效的增益尚未得到证据支持；目前可确认的价值在审查与改写流程。

**English translation**

- Framework level
  - The pipeline runs stably end-to-end: across the four campaigns, unique factors per round grew from 275 to about 500.
  - Data isolation is enforced: optimisation and review see only IS data; OOS/holdout appear only in the display layer.
  - The engineering stack is complete: campaign driver, date-ordered experiment repository, field cards, and CI.
- Debater A/B
  - Under the same ideas, the two configurations' factor sets barely overlap (Jaccard 0.047–0.077): the debater changes the generation trajectory.
  - Configurations with a debater have a higher optimize share; accept counts are close.
  - The direction of IS/OOS/holdout differences is inconsistent across experiments; single-run differences are within sampling noise.
- Controlled comparison
  - On the same expressions, with debate lowers the number of accepts from 56 to 20; precision rises from 75% to 80%, with the 95% CI crossing zero (p = 0.45).
  - High-quality accepts per 1,000 candidates fall from 11.3 to 4.3.
  - The debater looks more like a "process/review modifier" than a "performance enhancer"; there is no evidence of a performance gain yet.
- Overall judgment: the evidence does not yet support a performance gain from the debater; the value confirmed so far lies in the review and revision process.

---

## Notes for writing the report

1. **Number wording on Slide 12**: the sentence "from 275 to about 500 unique factors per round" mixes two measures. In the Slide 8 table, 2026-11-01 has 275 evaluated expressions and 256 unique factors; later rounds have 487–525 unique factors. For precision, write: *"the number of evaluated expressions per campaign rose from 275 to roughly 500–550, with 256–525 unique factors per round"* (or quote unique factors only: **256 → 487–525**).
2. Keep "configuration" (not "arm") when referring to the two conditions; the deck deliberately writes the full names: with debater (basic information) / without debater / with debater (field information) / with debater (full information).
3. "Both > 0" in the tables means **both OOS Sharpe > 0 and holdout Sharpe > 0**; spell it out at first use in the report.
4. "High-quality accept" = an accepted expression whose OOS Sharpe > 0 and holdout Sharpe > 0 (the "accepted-pool precision" numerator/denominator definition: good accepts / all accepts).
