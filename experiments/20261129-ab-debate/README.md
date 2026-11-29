# 同 idea 的 Debater A/B 对比（with vs without）

## 实验设计

- **相同 idea**：两臂复用 2026-11-27 campaign 中完全相同的 Agent-1 / Agent-2 产物（共 51 组可用 unit，每组 5–6 个假设；本次两臂分别覆盖 35 / 33 个 unit 的因子，其余 unit 因 Agent-3 采样未被评估），只有 debater 开关不同。
- with-debater：`--rounds 2 --max-idea-rounds 2 --max-evals 8 --max-expressions-per-idea 2`，debater 开启（LLM）。
- without-debater：完全相同的参数，追加 `--no-debate`。
- 评估预算：两臂都关闭了 IS stability battery（`FACTORLAB_SKIP_STABILITY=1`），grid 仍为 8 个配置。该精简对两臂完全一致，不改变因子集合，但 accept/optimize 的判定会比完整流水线更保守。
- Agent 3 是 LLM，两臂的表达式不保证逐字相同；因此同时给出“整体因子集合”和“同一 idea unit 内配对”两种口径。
- 数据隔离不变：优化/评审只看 IS（cutoff 2020-12-31），OOS/holdout 仅存在于展示层。

## 评估规模

| 指标 | with-debater | without-debater |
|---|---|---|
| 已评估表达式（唯一 canonical） | 353 | 358 |
| run 数 | 35 | 33 |
| idea unit 数 | 35 | 33 |

## 因子集合差异

| 指标 | 数值 |
|---|---|
| 交集（同一 canonical 表达式） | 32 |
| 仅 with-debater | 321 |
| 仅 without-debater | 326 |
| Jaccard | 0.047 |
| 交集占 with-debater | 0.091 |
| 交集占 without-debater | 0.089 |

> 交集因子上的决策分布（同一表达式，排除 Agent 3 采样差异）：
> with-debater `{'abandon': 23, 'optimize': 9}`；without-debater `{'abandon': 27, 'optimize': 4, 'accept': 1}`

## 决策与 debater 判定

| 指标 | with-debater | without-debater |
|---|---|---|
| accept / optimize / abandon | {'abandon': 215, 'optimize': 116, 'accept': 22} | {'abandon': 293, 'optimize': 45, 'accept': 20} |
| accept 比例 | 0.062 | 0.056 |
| debate verdicts | {'concerns': 279, 'reject': 70, 'sound': 4} | {'null': 358} |

## IS / OOS / holdout

| 指标 | with-debater | without-debater |
|---|---|---|
| IS Sharpe 中位数 | 0.182 | 0.178 |
| IS Sharpe p90 | 1.021 | 1.087 |
| IS Sharpe > 1 | 37 | 42 |
| IS Sharpe > 1.5 | 5 | 8 |
| OOS Sharpe 中位数 | 0.014 | 0.061 |
| OOS 为正比例 | 0.520 | 0.553 |
| holdout 中位数 | -0.117 | -0.052 |
| holdout 为正比例 | 0.443 | 0.463 |
| OOS+holdout 同时为正 | 98/350 | 109/356 |
| 平均 turnover（IS） | 44.969 | 41.859 |

## 同一 idea unit 的配对对比

- 两臂都有表达的 unit：**32** 个
- 每 unit 平均表达式数：with 10.2，without 11.0
- 每 unit 平均交集因子数：0.9；有交集的 unit：15/32
- unit 最优 IS Sharpe 均值：with 1.126，without 1.212
- with 更优的 unit：7；without 更优的 unit：16

## 结论

1. **因子集合几乎不重叠**：两臂都复用相同 idea，但 353 vs 358 个唯一因子中只有 32 个交集（Jaccard=0.047）。Agent 3 的 LLM 采样差异是主导因素，debater 的反馈又进一步改变了后续轮的搜索方向——因此 debater 的作用不是“筛掉同一个集合里的坏因子”，而是改变整条生成轨迹。
2. **决策结构明显不同**：with-debater accept 22 个（0.062）vs without 20 个（0.056）；optimize 116 vs 45，abandon 215 vs 293。debater 把大量候选从 abandon 提升为 optimize（要求改写），并给出 {'concerns': 279, 'reject': 70, 'sound': 4} 的经济/逻辑判定。
3. **IS 质量接近**：IS Sharpe 中位数 0.182 vs 0.178，p90 1.021 vs 1.087，>1 的比例 37 vs 42。debater 并没有显著提高 IS 上限，符合它“质疑逻辑”而非“搜绩效”的定位。
4. **展示层（不回流）**：OOS 为正比例 0.520 vs 0.553，OOS+holdout 同时为正 98/350 vs 109/356，holdout 中位数 -0.117 vs -0.052。本实验关闭了 stability/图形，且样本仅 600 个因子，该差异不足以断言 debater 会改善 OOS，但说明两臂的“故事质量”并不等价。
5. **同一 idea 配对**：32 个两臂都有的 unit 中，with 更优 7 个、without 更优 16 个；交集因子在共享集合上的决策也偏向 optimize（with）而不是直接 abandon/accept。

## 复现

两臂复用同一批 Agent-1/Agent-2 运行目录，逐个 unit 调用两次流水线（只有 debater 开关不同）：

```bash
# with-debater（默认开启 debater；评估预算与实验一致）
python -m factorlab.xy_pipeline --mode offline --agent2-mode llm --agent3-mode llm \
  --rounds 2 --max-idea-rounds 2 --max-evals 8 --max-expressions-per-idea 2 \
  --agent1-run <agent1_run_dir> --agent2-run <agent2_run_dir> \
  --out-root experiments/20261129-ab-debate/runs/with-debater \
  --run-id ab-u000-with-debater

# without-debater：同样的命令追加 --no-debate，输出目录改成 runs/without-debater
python -m factorlab.xy_pipeline ... --no-debate \
  --out-root experiments/20261129-ab-debate/runs/without-debater \
  --run-id ab-u000-without-debater
```

两个环境变量只影响计算量、不改变因子集合、且两臂一致：
`FACTORLAB_FAST_DISPLAY=1`（只算 OOS/holdout 指标、不画图）、
`FACTORLAB_SKIP_STABILITY=1`（跳过 IS stability battery）。
对比脚本读取 `runs/<arm>/*/evaluations.json`，去重后生成
`factors_<arm>.csv`、`comparison.json`、`comparison.png` 与本 README。

![comparison](comparison.png)