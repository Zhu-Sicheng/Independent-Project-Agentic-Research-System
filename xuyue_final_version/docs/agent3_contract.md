# Agent 3：角色与输入输出契约

## 角色

名称：Constrained Factor Expression Agent。

职责：把 Agent 2 的假设转成具体数学表达式，检查算子、输入、复杂度、时间、数值可用性和冗余，并解释实现与假设的对应关系。

完成标准：每个可实现 idea 有至少一条接受的表达式，或有明确的 defer 原因。流程 completed 不代表所有 idea 可用，也不代表表达式通过收益检验。

入口：`run_agent3.py`；实现：`agent3/agent.py`；角色提示词：`prompts/agent3_system.md`。

## 输入

- Agent 2 的 completed 运行及其 `ideas.json`。
- 与 Agent 2 完全相同的 Agent 1 运行、观察截止日和文件指纹。
- 同一个算子文档与注册表实现指纹。
- 时间过滤的研究记忆，包括已接受表达式、失败尝试和外部绩效反馈。

```powershell
.\.venv\Scripts\python.exe run_agent3.py --config configs/agent3.example.json
```

## 算子与语法

目前文档中的 35 个算子，23 个具有本地可审计的 pandas 实现；其余 12 个依赖未提供的 helper 或缺少足够明确的语义，列为 disabled。Markdown 中的源码不执行。

允许启用算子、基础四则运算、正负号、abs、safe_div，以及通过 `field("列名")` 引用特殊字段名。使用 Python AST 白名单解释器，未使用 eval/exec。属性、索引、任意调用、导入、动态参数、负窗口、无穷常量和过度复杂结构会被拒绝。

窗口为 1—252 的正整数字面量；标准差等要求至少 2。滚动统计采用完整有效窗口，较原文部分 `min_periods=1` 的实现更严格。缺失不向前填补；除法屏蔽接近零的分母。EMA 明确标记无限递归历史，而非声称有限精确 lookback。

符号量纲只能检查价格、成交量、市值等暂定角色是否相容；它不证明真实物理单位或货币一致。真实单位仍由字段契约管理。

## 表达式输出

| 字段 | 含义 |
| --- | --- |
| `expression_id / canonical` | 结构标识与规范化表达式 |
| `idea_id / dataset_id / family` | 对应假设与数据来源 |
| `fields / operators` | 实际使用的全部输入和算子 |
| `construction_rationale / alignment_explanation` | 实现选择和方向解释 |
| `alignment_status` | 离线模板匹配，或模型解释但未独立证明 |
| `warmup_rows_before_execution_lag` | 组合表达式的完整预热要求 |
| `finite_lookback_rows` | 有限历史依赖；EMA 及其组合为 null |
| `execution_lag` | 外部统一施加的正滞后，默认 1 个观察日 |
| `numerical_validation` | 有效数量、覆盖率、常数、范围、来源指纹和样本范围 |
| `field_blockers` | 从 Agent 1 继承，试算成功不会解除 |
| `historical_matches / behavioral_similarity_flags` | 有限历史中的结构近似和本批次样本相关性，不证明完整行为新颖性 |
| `ready_for_agent4_factor_evaluation` | 已通过数值检查且字段具备批准；尚非投资决策批准 |
| `portfolio_backtest_ready` | 本角色始终 false；股票池、真实成交时点和成本由 Agent 4 验证 |

输出 schema：`schemas/agent3_expressions.schema.json`。

## 数值检查范围

默认从 Agent 1 实际分析过的文件中选最多 8 个文件、8 个证券。重新核对源数据 SHA-256、按相同前缀和 research_end 过滤，按证券和时间构建矩阵，拒绝跨文件重复键。所有表达式输入必须来自该 idea 的必要字段，并且必须全部使用。

计算后统一向后移 1 个观察日，避免把当日收盘数据当作当日可交易信息。这不替代事件级数据的真实发布时间或成交规则。

默认要求至少 30 个有效值、覆盖率至少 50%、非常数且没有无穷输出。同 idea 中绝对相关性达到 0.995 的变体会被判冗余；跨 idea 的高相关会保留并标记。没有使用未来收益来筛选表达式。

`allow_unapproved_dry_run=true` 允许对待确认字段做**研究试算**，输出保留阻塞，正式评估就绪为 false。设为 false 时，相应实现会被拒绝并明确延后。

LLM 模式在输入中预载必要字段、EDA 证据索引和相关历史参考，工具用于提交公式、延后假设和收尾。每组最多处理 6 条假设，默认每组可用 40 个模型轮次和 128 次工具调用，每条假设最多尝试 12 个公式。某组达到额度时继续处理其余组，最终将通过验证的公式交给下一阶段，并标记尚未实现的假设。

## 输出目录

`outputs/agent3/<run_id>/` 包含：

- `expressions.json`：接受的表达式、延后原因和批次状态。
- `attempts.json`：全部表达式尝试及失败类型；失败不意味着经济假设被反驳。
- `next_agent_payload.json`：供 Agent 4 检查的载荷，ready_expressions 仅保留字段已批准者。
- `validation/*.json`：各表达式的数值检查结果。
- `previews/*.csv`：有界、仅研究用途的已滞后因子值，默认最多导出最近 5,000 行。
- `scripts/*.py / jobs/*.json`：重跑脚本、公式、配置及源数据/代码指纹。
- `report.md / report.html`、输入快照、注册表、记忆快照、日志和运行状态。

重跑示例：

```powershell
.\.venv\Scripts\python.exe outputs/agent3/<run_id>/scripts/<expression_id>.py
```

重跑核对上游文件、算子与实现指纹，不写数据库，也不执行回测。数据或代码变化时应创建新运行。

LLM 路径可自由组合批准的算子，在错误反馈后有限修复；离线路径只实现已明确标识的模板族。模板不能实现的假设会 defer，不会伪装成自主构造成功。
