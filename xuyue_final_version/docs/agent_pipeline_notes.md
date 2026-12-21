# 量价因子研究与研报导入

项目从量价和参考数据出发，依次进行数据检查、提出假设、构造表达式和样本内评估。样本内评估反馈可以进入下一轮研究。样本外（OOS）和保留集（Holdout）的结果由展示路径生成。

## 职责和交接

| 角色 | 职责 | 下游使用的产物 |
| --- | --- | --- |
| Agent 1 数据理解 | 按表结构识别数据集，以 `research_end` 截断观测，检查缺失、主键、时间覆盖及行情和参考表质量。LLM 在必做的基础画像之上选择补充 EDA，Python 运行受约束的分析规格。字段契约记录单位、复权、首次可得时点、PIT 确认及使用限制。 | `data_contract.json`、`eda_results.json`、证据 ID 和 `next_agent_payload.json` |
| Agent 2 研究假设 | 读取 Agent 1 的证据与字段契约、可用算子和有时间边界的历史记录。提出自然语言假设，写明量价机制、所需字段、预期收益方向、预测期限、适用条件和失效条件，并检查证据引用、同批去重及多样性。 | `ideas.json`，包含每个假设的字段和算子限制 |
| Agent 3 表达式实现 | 固定 Agent 1/2 运行与算子指纹，用 AST 白名单把假设实现为受约束的公式。检查字段、量纲、复杂度、窗口与预热，再按日期和证券在有界历史样本上计算，默认滞后一行。用覆盖率、常数、无穷值和相关性检查数值可用性与冗余。 | `expressions.json`、验证记录、因子值预览、重跑脚本和含 `ready_expressions` 的下游载荷 |
| Agent 4 回测与展示 | 校验并去重候选表达式，在本地样本内面板上跑参数网格、稳定性检查与规则评审。展示路径将冻结的样本内配置应用于完整面板。 | 样本内最优配置、指标、稳定性、评审决定、可选修订和分段图表 |
| Agent 5 反馈与迭代 | 筛出覆盖足够且值得继续研究的样本内结果，保存精选项目因子。 | 因子卡、实际测试公式、开发期指标、来源和父因子。 |
| Agent 6 轮次管理 | 从已评估结果按数据集和机制择优选父因子。可据改进机会、停滞和轮次上限停止。 | `manager_decision.json` 及下一轮 Agent 2 的 `research_brief.json`。 |
| Agent 7 研报导入 | 通过页面独立接收文字 PDF。提取因子卡、表达式、指标与页码，并对相似因子比较可比指标。 | 研报因子卡与导入结果。 |

## 实现边界

- Agent 1 的 EDA 证据用于数据可行性判断。Agent 3 的数值试算验证给定样本上能否计算，字段审批状态仍由 Agent 1 的契约约束。Agent 3 的 `ready_expressions` 要求字段已获批准。Agent 4 的研究评估入口同时接收 `research_validated*` 和 `critic_revision*` 状态，因此 IS 评估也可能覆盖研究试算候选。
- 缺少观察日期和有效区间的参考表只用于本地审计。参与历史研究的证据须能按观察日或有效区间截断。
- `split_is_panel` 可截取 IS 面板，默认截止 `2020-12-31`。调用方负责将截取后的面板和对应的网格对象传入评估。Agent 5 的反馈载荷只提取 IS 指标、IS 稳定性和评审意见。
- 本地 SQLite 的精选知识库分为项目和研报两区。研报与手动录入的卡片需同时标明公开日和样本终点，两者均须在样本内截止日或之前，才能进入模型的研究快照。
- `run_agent6.py` 和 `run_dashboard.py` 使用同一套本地回测与编排。Agent 1 每次运行做一次数据检查。Agent 2 和 3 首轮探索不同方向，之后只延伸 Agent 6 选定的样本内父因子。
- 六角色流程可读取根目录 `.env` 或进程环境，并支持现有 Anthropic 网关及每个角色的 `AGENT{1,2,3,6}_*` 变量。独立 Agent 1–3 CLI 沿用各自的配置和进程环境。

## 本地回测脚本

| 文件 | 用途 |
| --- | --- |
| `backtests/engine.py`、`metrics.py` | 将滞后权重与日收益对齐，计入换手成本，计算净收益、Sharpe、回撤、换手与 IC |
| `backtests/ic.py` | 对冻结信号计算多个持有期的 Pearson IC、Rank IC 和有效样本数 |
| `backtests/grid.py`、`split.py` | 搜索窗口、衰减及横截面处理参数，按固定边界汇总分段表现 |
| `backtests/panel.py`、`expressions.py` | 核对 Agent 1 的数据指纹，按日期与证券对齐，按 PERMNO 对接历史成分，用 Agent 3 的算子执行公式 |
| `backtests/stability.py`、`view.py` | 检查窗口、衰减、转换、子股票池和 PnL 相关性，绘制分段回测图 |
| `backtests/agent_adapter.py` | 旧面板的字段映射。当前流程直接使用原始字段，保留 `DlyRet` 和 `DlyRetx` 等变量各自的含义。 |
| `backtests/archive_runs.py`、`batch_report.py` | 归档运行与图表，按批次导出 CSV 和 Markdown |

- `panel_mode=full` 使用 Factorlab 历史 S&P 500 面板，旧配置 `selected` 自动迁移至全量。CSV 路径按完整文件清单和成分区间构建，SPY 单独回测。EDA 文件和行数上限仅影响研究证据及试算。
- 按收益日统计，扣除公式预热、衰减窗口和成交滞后。个股有效证券少于 20 只时当日空仓并提醒。连续空仓超过 60 个交易日、有效交易日占比低于 80%、持仓收益覆盖率低于 99% 或没有有效交易日时，参数组合失效。有效交易日要求实际有仓且收益可计算。前三个界面参数可按任务调整，SPY 最低证券数固定为 1。
- 仅样本内门槛参与选参。全部组合失效时保留覆盖率最高的组合用于诊断，标为回测无效。跨分区连续空仓由完整面板单独检测。
- 回测默认 `delay=1`，假设信号可在当日收盘成交，首笔收益为 t 至 t+1 的收盘到收盘收益，成本 0 bps。选择 `delay=2`、成本 5 bps 可使用原有次日收盘口径。Agent 3 的预览滞后独立记录。持仓收益缺失时，当日组合收益记为缺失并记录持仓收益覆盖率。
- 默认样本内截止 `2020-12-31`，保留集从 `2025-01-01` 开始。保留集开始日留空时，样本内截止之后的数据用于样本外展示。参数排序及同分时的换手率比较使用样本内数据。研究结束后才用冻结公式和参数生成样本外及保留集展示。
- IC decay 比较同一个信号与成交后 1、2、3、5、10、20 个观察日的累计收益，并加入假设指定的预测期限。收益按持有期复利计算。信号日到收益结束日必须完全落在同一分区，缺失日收益使该证券的该期限标签无效。
- 个股池每日计算横截面 Pearson IC 和 Spearman Rank IC，再汇总每个分区的均值、标准差、未年化 ICIR、IC 为正的比例及有效天数。SPY 按每个分区计算跨时间的信号与持有期收益相关性。

## 当前模型网关

根目录 `.env` 使用 `ANTHROPIC_BASE_URL`、`ANTHROPIC_AUTH_TOKEN` 和 `ANTHROPIC_MODEL`。2026-11-21 的连通性测试中，配置的模型在原生 `/v1/messages` 与项目客户端使用的 `/v1/chat/completions` 均成功返回工具调用。测试将配置加载到临时进程，以 `Authorization: Bearer` 认证并设置 `User-Agent`。同一兼容接口使用默认 Python `User-Agent` 返回 HTTP 403，使用显式 `User-Agent` 和 `api-key` 认证返回 HTTP 401。

## 源码入口

- [Agent 1 编排](../agent1/agent.py)、[Agent 2 假设校验](../agent2/agent.py)、[Agent 3 表达式实现](../agent3/agent.py)
- [Agent 4 样本内评估](../agent4/evaluation.py)、[Agent 4 展示](../agent4/display.py)、[Agent 5 反馈](../agent5/feedback.py)、[Agent 5 轮次决策](../agent5/decision.py)
- [Agent 6 轮次管理](../agent6/manager.py)、[六角色编排](../agent6/pipeline.py)、[浏览器入口](../run_dashboard.py)
- [研究记忆](../research/memory.py)、[共用模型客户端](../agent1/llm.py)
