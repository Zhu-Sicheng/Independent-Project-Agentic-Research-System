# Rich Debater A/B：debater 掌握更多信息 vs 上一版 informed debater

## 实验设计

- **相同 idea**：两臂复用 2026-11-27 campaign 中完全相同的 Agent-1 / Agent-2 产物，只有 debater 掌握的信息量不同。
- **informed-debater（上一版水平）**：`--debater-evidence-level field`。debater 收到：
  1. 表达式中每个字段的 EDA 字段卡片（语义角色、缺失率、point-in-time caveat）；
  2. 这些字段上已跑过的回测证据；
  3. 本 run 内更早的评估记录（最近 8 条）。
- **rich-debater（本轮新增）**：`--debater-evidence-level rich`，在上一版基础上再增加：
  4. Agent-1 的 **数据目录**（该 unit 的 field_catalog：原始字段名、dataset、语义角色、覆盖/缺失、point-in-time 等 blocking reasons）；
  5. **完整 idea batch**（同一 unit 的全部假设：标题/机制/family/所需字段），用于判断跨 idea 重复、机制冲突与差异化；
  6. **跨 campaign 的近期因子历史**（整个 experiments store 最近评估过的因子：表达式/决策/IS Sharpe/family），用于识别已经做过或被否决的构造；
  7. **算子语义**（docs/ts_operators.md 中与表达式算子相关的定义）；
  8. **异象分类目录**（skills anomaly_catalog 的机制分类标题）。
- 两臂参数完全一致：`--rounds 2 --max-idea-rounds 2 --max-evals 8 --max-expressions-per-idea 2`；统一精简评估（关闭 IS stability battery、跳过逐图渲染、保留 OOS/holdout 指标计算），对两臂一致。
- 数据隔离不变：debater 新增的信息全部来自 EDA / IS 回测 / 历史决策，跨 campaign 历史只取 IS 指标与决策，不含任何 OOS/holdout 数字。

## 评估规模

| 指标 | rich-debater | informed-debater |
|---|---|---|
| 已评估表达式（唯一 canonical） | 509 | 512 |
| run 数 | 51 | 50 |
| idea unit 数 | 51 | 50 |

## Debater 信息使用情况

| 指标 | rich-debater | informed-debater |
|---|---|---|
| evidence level 分布 | {'rich': 509} | {'field': 512} |
| debate verdict 分布 | {'concerns': 411, 'reject': 93, 'sound': 5} | {'concerns': 407, 'reject': 103, 'sound': 2} |
| 带数据目录比例 | 1.000 | 0.000 |
| 带完整 idea batch 比例 | 1.000 | 0.000 |
| 带跨 campaign 历史比例 | 1.000 | 0.000 |
| 质疑文本提到表达式字段比例 | 0.980 | 0.979 |
| 平均质疑文本长度（字符） | 1100 | 1063 |

## 因子集合差异

| 指标 | 数值 |
|---|---|
| 交集（同一 canonical 表达式） | 73 |
| 仅 rich-debater | 436 |
| 仅 informed-debater | 439 |
| Jaccard | 0.077 |

> 交集因子上的决策分布：
> rich `{'optimize': 14, 'abandon': 54, 'accept': 5}`；informed `{'abandon': 56, 'optimize': 12, 'accept': 5}`

## 决策与质量

| 指标 | rich-debater | informed-debater |
|---|---|---|
| accept / optimize / abandon | {'abandon': 312, 'optimize': 171, 'accept': 26} | {'abandon': 326, 'optimize': 155, 'accept': 31} |
| accept 比例 | 0.051 | 0.061 |
| IS Sharpe 中位数 | 0.193 | 0.158 |
| IS Sharpe p90 | 0.970 | 1.025 |
| IS Sharpe > 1 | 47 | 56 |
| OOS Sharpe 中位数 | 0.053 | -0.006 |
| OOS 为正比例 | 0.538 | 0.492 |
| holdout 中位数 | -0.053 | -0.071 |
| holdout 为正比例 | 0.460 | 0.457 |
| OOS+holdout 同时为正 | 160/507 | 146/508 |

## 同一 idea unit 的配对对比

- 两臂都有表达的 unit：**50** 个
- 每 unit 平均表达式数：rich 10.1，informed 10.2
- 每 unit 平均交集因子数：1.1；有交集的 unit：24/50
- unit 最优 IS Sharpe 均值：rich 1.096，informed 1.114
- rich 更优的 unit：15；informed 更优的 unit：22

## 结论

1. **信息确实传到了 debater**：rich 臂 evidence level 分布 {'rich': 509}，数据目录/完整 idea batch/跨 campaign 历史覆盖率分别为 1.000 / 1.000 / 1.000；informed 臂对应为 0.000 / 0.000 / 0.000。
2. **判定分布**：rich {'concerns': 411, 'reject': 93, 'sound': 5} vs informed {'concerns': 407, 'reject': 103, 'sound': 2}；reviewer 决策 rich {'abandon': 312, 'optimize': 171, 'accept': 26} vs informed {'abandon': 326, 'optimize': 155, 'accept': 31}（accept 26 vs 31）。
3. **因子集合**：交集 73 个，Jaccard 0.077——即使 idea 完全相同，Agent 3 的采样与 debater 反馈仍让两臂产出几乎不同的集合。
4. **IS 质量**：中位数 0.193 vs 0.158，p90 0.970 vs 1.025，IS>1 的 47 vs 56。
5. **展示层（不回流）**：OOS 为正比例 0.538 vs 0.492，同时为正 160/507 vs 146/508；精简评估 + 单次实验下该差异不足以断言信息量增加会改善样本外表现。
6. **配对 unit**：50 个 unit 中 rich 更优 15 个、informed 更优 22 个；unit 最优 IS 均值 1.096 vs 1.114。
7. 总体看，更多信息让 debater 的质疑更有据可查（数据目录/历史/算子语义/分类目录），但在这套流程里并没有把 accept 结构、IS 上限或样本外质量系统性拉开；信息量的边际收益递减，下一步应关注“证据引用是否改变决策”的固定表达式实验，而不是继续堆信息。

## 复现

```bash
# 复用 2026-11-27 campaign 的 Agent-1/Agent-2 产物，两臂各跑到 500 个评估
python -u .git/ab3_driver.py     # 7 workers/arm, target=500/arm
python -u .git/ab3_compare.py    # 生成 comparison.json / csv / comparison.png
```

![comparison](comparison.png)
