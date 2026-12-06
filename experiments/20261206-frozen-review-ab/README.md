# 固定表达式 Reviewer A/B：Debater 是否能提升 accept 池精度

## 实验设计

- 冻结候选池：从历史 experiment store 中取 **3703** 条唯一 canonical 表达式，每条都已有 IS 证据与展示层 OOS/holdout 结果（历史所有 run 的 evaluations.json）。
- 同一条表达式只重新做一次 **reviewer 决策**，两种条件：
  - **control**：reviewer 只看到冻结的 IS 证据；
  - **treatment**：reviewer 额外看到 debater 的质疑（field 级信息：字段卡片 + 本 run 历史；debater 对每个候选重新生成一次，两臂使用同一条质疑）。
- 除 debater 质疑外，表达式、假设、IS 指标、reviewer prompt 完全一致；OOS/holdout 只在决策完成后用于评估，不进入决策，符合数据隔离。
- 预注册主指标：**accepted-pool precision = accept 因子中 OOS>0 且 holdout>0 的比例**；辅指标：accept 的 OOS/holdout 中位数、每 1000 个候选的优质 accept 产出、决策翻转率。

## 主结果

| 指标 | control（无 debate） | treatment（有 debate） |
|---|---|---|
| accept 数量 | 56 | 20 |
| 优质 accept（OOS>0 且 holdout>0） | 42 | 16 |
| **accepted-pool precision** | **0.750** [0.625, 0.857] | **0.800** [0.600, 0.950] |
| precision 差值（treatment−control） | \u2014 | **0.050** [-0.171, 0.250] |
| Fisher 单侧 p（treatment 更优） | \u2014 | 0.453 |
| accept OOS 中位数 | 0.148 | 0.188 |
| accept holdout 中位数 | 0.527 | 0.545 |
| 每 1000 候选的优质 accept | 11.3 | 4.3 |

## 决策结构

| decision | control | treatment |
|---|---|---|
| accept | 56 | 20 |
| optimize | 77 | 698 |
| abandon | 3570 | 2985 |

- 决策翻转（control→treatment）：{('abandon', 'abandon'): 2926, ('optimize', 'optimize'): 43, ('abandon', 'optimize'): 633, ('abandon', 'accept'): 11, ('optimize', 'abandon'): 26, ('accept', 'abandon'): 33, ('optimize', 'accept'): 8, ('accept', 'optimize'): 22, ('accept', 'accept'): 1}
- McNemar（accept vs 非 accept）：b=55, c=19, 单侧 p=1.000

## 按 debater verdict 分组的决策

- sound: control {'abandon': 36, 'accept': 3, 'optimize': 2} → treatment {'abandon': 30, 'accept': 5, 'optimize': 6}
- concerns: control {'abandon': 2649, 'optimize': 68, 'accept': 50} → treatment {'abandon': 2257, 'optimize': 495, 'accept': 15}
- reject: control {'abandon': 885, 'optimize': 7, 'accept': 3} → treatment {'abandon': 698, 'optimize': 197}

## 解读与限制

- 这是目前唯一把 **Agent 3 采样差异**排除掉的对照：同一批表达式、同一份 IS 证据，只切换 debater 质疑。
- 冻结证据缺少 stability 与 yearly 明细（原始 run 未完整落盘），因此这里的 accept 率低于完整流水线；但两臂看到的证据完全一致，差值仍可归因于 debater。
- 主指标在 56/20 个 accept 上估计，bootstrap CI 已给出；若 CI 跨 0 则不构成显著证据。
- OOS/holdout 只用于评估，未进入 reviewer 决策；本实验是一次性元评估。

![comparison](comparison.png)
