# Informed Debater A/B：给 debater 更多信息 vs 普通 debater

## 实验设计

- **相同 idea**：两臂复用 2026-11-27 campaign 中完全相同的 Agent-1 / Agent-2 产物，只有 debater 拿到的信息不同。
- **informed-debater**：`--debater-evidence`，debater 除了假设与表达式外，还收到：
  1. 表达式中每个字段对应的 **EDA 字段卡片**（Agent 1 的数据目录证据：语义角色、缺失率、point-in-time 等 caveat、数据集来源）；
  2. 这些字段上**已跑过的回测证据**（表达式、reviewer 决策、IS Sharpe）；
  3. 本 run 内**更早的评估记录**（最近 8 条：表达式、决策、debate 判定、IS Sharpe），用于识别重复/同义改写。
- **basic-debater**：与上一版 debater 完全一致，只看假设与表达式（Agent 3 同样只能看到idea、算子库和它自己的反馈记忆）。
- 两臂参数完全一致：`--rounds 2 --max-idea-rounds 2 --max-evals 8 --max-expressions-per-idea 2`；统一精简评估（关闭 IS stability battery、跳过逐图渲染，保留 OOS/holdout 指标计算），该精简对两臂一致。
- 数据隔离不变：优化/评审只看 IS（cutoff 2020-12-31），OOS/holdout 仅展示层；debater 新增的信息全部来自 IS/EDA 侧，不包含任何 OOS/holdout 数字。

## 评估规模

| 指标 | informed-debater | basic-debater |
|---|---|---|
| 已评估表达式（唯一 canonical） | 511 | 504 |
| run 数 | 50 | 51 |
| idea unit 数 | 50 | 51 |

## Debater 信息使用情况

| 指标 | informed-debater | basic-debater |
|---|---|---|
| debate 判定分布 | {'concerns': 405, 'reject': 101, 'sound': 5} | {'reject': 94, 'concerns': 403, 'sound': 7} |
| 带 evidence 元数据的判定占比 | 1.000 | 0.000 |
| 质疑文本提到表达式字段的比例 | 0.963 | 0.974 |
| 平均质疑文本长度（字符） | 1064 | 1078 |

## 因子集合差异

| 指标 | 数值 |
|---|---|
| 交集（同一 canonical 表达式） | 66 |
| 仅 informed-debater | 445 |
| 仅 basic-debater | 438 |
| Jaccard | 0.070 |

> 交集因子上的决策分布：
> informed `{'abandon': 46, 'optimize': 18, 'accept': 2}`；basic `{'abandon': 46, 'optimize': 19, 'accept': 1}`

## 决策与质量

| 指标 | informed-debater | basic-debater |
|---|---|---|
| accept / optimize / abandon | {'abandon': 315, 'optimize': 162, 'accept': 34} | {'abandon': 315, 'optimize': 159, 'accept': 30} |
| accept 比例 | 0.067 | 0.060 |
| IS Sharpe 中位数 | 0.209 | 0.189 |
| IS Sharpe p90 | 1.142 | 1.066 |
| IS Sharpe > 1 | 62 | 55 |
| OOS Sharpe 中位数 | 0.057 | 0.031 |
| OOS 为正比例 | 0.562 | 0.521 |
| holdout 中位数 | -0.024 | -0.088 |
| holdout 为正比例 | 0.493 | 0.457 |
| OOS+holdout 同时为正 | 178/509 | 153/501 |

## 同一 idea unit 的配对对比

- 两臂都有表达的 unit：**50** 个
- 每 unit 平均表达式数：informed 10.2，basic 9.9
- 每 unit 平均交集因子数：1.0；有交集的 unit：27/50
- unit 最优 IS Sharpe 均值：informed 1.184，basic 1.186
- informed 更优的 unit：21；basic 更优的 unit：19

## 结论

1. **信息确实被用上（部分）**：informed 臂 1.000 的判定带有 evidence 元数据；质疑文本提到表达式字段的比例 informed 0.963 vs basic 0.974，平均质疑长度 1064 vs 1078 字符。说明 EDA/回测证据让 debater 的质疑更具体地落在字段上。
2. **判定结构变化**：informed 的 verdict 分布 {'concerns': 405, 'reject': 101, 'sound': 5} vs basic {'reject': 94, 'concerns': 403, 'sound': 7}；对应 reviewer 决策 informed {'abandon': 315, 'optimize': 162, 'accept': 34} vs basic {'abandon': 315, 'optimize': 159, 'accept': 30}（accept 34 vs 30）。
3. **因子集合仍高度分叉**：交集 66 个，Jaccard 0.070。即使 idea 完全相同，Agent 3 的采样与 debater 反馈共同决定了最终因子集合，新增信息没有把两臂收敛到同一集合。
4. **IS 质量**：中位数 0.209 vs 0.189，p90 1.142 vs 1.066，IS>1 的 62 vs 55。给 debater 更多信息没有显著抬高 IS 上限——它改变的是“以什么理由接受/要求改写”，而不是直接搜索更高 Sharpe。
5. **展示层（不回流）**：OOS 为正比例 0.562 vs 0.521，同时为正 178/509 vs 153/501；在精简评估与单次实验下，该差异不足以断言信息增强会改善样本外表现。
6. **配对 unit**：50 个两臂都覆盖的 unit 中，informed 更优 21 个、basic 更优 19 个。

## 复现

```bash
# 复用 2026-11-27 campaign 的 Agent-1/Agent-2 产物，两臂各跑到 500 个评估
python -u .git/ab2_driver.py     # 7 workers/arm, target=500/arm
python -u .git/ab2_compare.py    # 生成 comparison.json / csv / comparison.png
```

![comparison](comparison.png)
