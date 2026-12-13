# 有 debater（全面信息）vs 无 debater：同 idea 对照实验

## 实验设计

- **同 idea**：两组配置复用 2026-11-27 campaign 中相同的 Agent-1 / Agent-2 产物（51 组 unit，每组 5–6 个假设），同一个 unit 在两组配置下使用同一份假设。
- **有 debater（全面信息）**：`--debater-evidence-level rich`。debater 看到：假设与表达式、字段卡片、字段回测、本 run 历史、数据目录、同一 unit 的全部 idea、跨实验历史因子、算子语义、异象分类目录。
- **无 debater**：`--no-debate`，pipeline 中不包含 debater 质疑。
- 两组配置参数一致：`--rounds 2 --max-idea-rounds 2 --max-evals 8 --max-expressions-per-idea 2`；统一精简评估（关闭 IS stability battery、跳过逐图渲染，保留 OOS/holdout 指标计算）。
- 数据隔离：优化与评审仅使用 IS（cutoff 2020-12-31）；OOS/holdout 仅在展示层计算。

## 评估规模

| 指标 | 有 debater（全面信息） | 无 debater |
|---|---|---|
| 唯一因子 | 442 | 473 |
| run 数 | 44 | 47 |
| idea unit 数 | 44 | 47 |

## 因子集合差异

| 指标 | 数值 |
|---|---|
| 交集 | 63 |
| 仅有 debater（全面信息） | 379 |
| 仅无 debater | 410 |
| Jaccard | 0.074 |

> 交集因子上的决策：有 debater（全面信息） `{'abandon': 48, 'accept': 4, 'optimize': 11}`；无 debater `{'abandon': 51, 'accept': 4, 'optimize': 8}`

## 决策与结果

| 指标 | 有 debater（全面信息） | 无 debater |
|---|---|---|
| accept / optimize / abandon | {'abandon': 276, 'optimize': 142, 'accept': 24} | {'abandon': 388, 'optimize': 58, 'accept': 27} |
| accept 比例 | 0.054 | 0.057 |
| debater 质疑判定 | {'concerns': 371, 'reject': 69, 'sound': 2} | {} |
| IS Sharpe 中位数 | 0.187 | 0.191 |
| IS Sharpe p90 | 1.060 | 1.098 |
| IS Sharpe > 1 | 52 | 57 |
| OOS Sharpe 中位数 | 0.085 | 0.084 |
| OOS 为正比例 | 0.569 | 0.575 |
| holdout 中位数 | -0.084 | -0.028 |
| holdout 为正比例 | 0.466 | 0.490 |
| OOS+holdout 同时为正 | 149/438 | 160/471 |

## 同一 idea unit 的配对对比

- 两组配置都有表达的 unit：**40** 个
- 每 unit 平均表达式数：有 debater（全面信息） 10.0，无 debater 10.2
- 每 unit 平均交集因子数：1.1；有交集的 unit：23/40
- unit 最优 IS Sharpe 均值：有 debater（全面信息） 1.119，无 debater 1.197
- 更优 unit 数：有 debater（全面信息） 15，无 debater 18

## 说明

- 本实验沿用与前三组同 idea 实验一致的设计：相同假设、相同参数、相同精简评估口径。
- OOS / holdout 仅用于结果记录与评估，不回流到优化或评审。

![comparison](comparison.png)
