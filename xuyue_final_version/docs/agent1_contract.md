# Agent 1 的角色、输入、工具与输出契约

## 角色定义

名称：Data Understanding and Adaptive EDA Agent。

目标：为下游因子研究提供可追溯的数据认识和使用边界，避免字段误用、时间错位、跨证券计算和无证据总结。

完成标准：所有已发现的数据集都有分析结果或明确失败原因；保存分析规格和脚本；计算结果与模型解读分开；生成可机器读取的数据契约和下游载荷；如未完成，输出明确的不完整状态。

## 输入

1. `data_root`：只读表格目录。
2. `research_end`：研究观察截止日，必填。
3. 文件/行数/样本/工具/脚本/轮次预算。
4. 可选的 dataset override：类型、日期列、证券列、解析选项与经过复核的字段元数据。
5. LLM 模式额外需要环境变量指定的 API 地址、认证密钥和模型 ID。

配置放在 `configs/` 时，相对输入输出路径以其父目录为基准；其他目录下的配置以配置所在目录为基准。命令行路径以当前工作目录为基准。

## 内部接口

`Config.from_dict({...})` 检查配置；`discover(config)` 建立 schema 分组；`RunContext` 管理制品和运行状态；`EDAAgent(context, client=None).run()` 完成离线或模型工具循环；`publish(context)` 输出报告和契约。

`client` 可注入实现 `complete(messages, tools)` 的适配器，返回 `message`、`usage` 与 `usage_reported`。测试通过该接口模拟真实的工具调用循环，不模拟数值计算结果。

## 工具

| 工具 | 参数 | 结果与限制 |
| --- | --- | --- |
| `inspect_dataset` | `dataset_id` | schema 与已计算字段画像，无自由文件访问 |
| `run_eda_analysis` | `dataset_id, analyses, columns, rationale` | 验证规格、写脚本、执行、返回摘要及证据索引 |
| `read_evidence` | `evidence_ids` | 读取至多 12 条真实证据 |
| `finish_eda` | `findings, recommended_followups` | 检查引用并保存模型解释，不能改变数值或批准字段 |

模型上下文包含各数据集的最新分析、证据索引和有限的近期工具往返。完整证据和工具结果保存在本地制品中。网关提前断开、超时或已连通的接口在运行中返回 HTTP 404 时，客户端按配置重试。探索请求遇到运行中的 404 且重试未恢复时，Agent 1 会用已计算的证据重新提交精简总结。使用 `ANTHROPIC_*` 网关配置时，这份恢复总结提交到同一网关的 Messages 接口。网页运行记录会显示重试和总结恢复进度。

网页流程中，如果所有数据集的 EDA 已完成且问题仅出在模型连接或总结预算，Agent 1 会标记 `verified_data_only` 并交付已核查的证据和字段契约。网页会显示模型解读未完成。数据检查失败仍会阻止该交接。

`analyses` 可选项：

| 名称 | 内容 | 条件 |
| --- | --- | --- |
| `basic` | 缺失、数值画像、主键、重复、来源与范围 | 所有平面表格 |
| `distribution` | 分布、分位数与直方图 | 有数值候选 |
| `correlation` | 样本同期 Pearson 相关性和配对有效数量 | 有数值候选；最多 12 列 |
| `time_series` | 日期范围和逐日覆盖数量 | 有日期列 |
| `market_quality` | OHLC、成交量、市值和异常相邻观察收益 | 已识别为市场行情 |
| `interval_quality` | 逆序区间、开放终点、潜在重叠 | 有识别出的起止列 |
| `text_quality` | 样本文本长度、空字符串、重复值 | 文本或类别字段 |
| `drift` | 研究区间内样本前后半段的描述性均值变化 | 有日期列 |

所有脚本都包含基础范围和字段画像。`columns=[]` 表示自动选择适用字段。`columns` 限制专项统计与图表，不删除基础画像字段。

## 证据格式

```json
{
  "evidence_id": "eda_001.field_5",
  "dataset_id": "ds_example",
  "analysis_id": "eda_001",
  "category": "field_profile",
  "metrics": {"column": "Adj_Close", "missing_fraction": 0.0},
  "scope_note": "统计仅覆盖已纳入分析的行；分位数来自样本。"
}
```

证据由 Python 计算生成。模型最终结论引用这些 ID；不存在的引用会被拒绝。引用检查不证明文字解释一定正确，因此模型解释保存在独立字段，不允许覆盖程序发现。

## 字段契约

`data_contract.json` 以数据集为单位保存主键、时间列、分析范围、约束和字段。

```json
{
  "name": "Adj_Close",
  "semantic_role": "price",
  "role_source": "column_name_heuristic",
  "unit": null,
  "earliest_availability": null,
  "point_in_time_verified": false,
  "factor_usage": "candidate_requires_confirmation",
  "blocking_reasons": ["point_in_time_not_verified", "earliest_availability_unknown"]
}
```

示例只展示关键字段；完整 schema 见 `schemas/agent1_data_contract.schema.json`。

- `eligible`：用户复核元数据与程序检查满足条件；仍须遵守执行时间和数据范围。
- `candidate_requires_confirmation`：可供提出研究假设，实施前必须解决阻塞项。
- `context_only`：标识、日期、有效区间或上下文；不能直接作为数值因子输入。
- `requires_transformation`：文本或类别，需要明确的转换流程与后续批准。
- `prohibited`：已识别的标签或未来收益字段。

## 下游读取约定

Agent 2 首先读取 `next_agent_payload.json`，需要细节时读取 `data_contract.json` 和对应分析制品。它应携带 `run_id`、`dataset_id`、`research_end` 和证据引用，不能把待确认字段描述成已经可交易。

Agent 3 应只使用已解决 blocking_reasons 的字段，并另外验证算子、表达式和交易时点。Agent 1 的报告不批准任何具体表达式。

`status=completed` 表示本次计划按其预算范围完成；`scope.limited=true` 仍表示数据只做了有界分析。二者不能混淆。脚本超时、数据加载失败、模型未 finish 或预算耗尽会明确记录。每个作业可以独立重跑，但当前没有自动恢复整个模型对话的功能。
