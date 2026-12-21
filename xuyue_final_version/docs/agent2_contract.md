# Agent 2：角色与输入输出契约

## 角色

名称：Evidence-aware Factor Hypothesis Agent。

职责：结合数据能力、质量证据、算子能力和过去实验，提出可检验的自然语言因子假设。它负责提出要研究什么、为什么可能成立、何时可能失效。

工作边界：不生成公式，不测量未来收益关系，不编造绩效或文献，不修改字段批准状态。

角色提示词：`prompts/agent2_system.md`。入口：`run_agent2.py`。实现：`agent2/agent.py`。

## 必要输入

- 一个 completed 的 Agent 1 运行目录，读取 `data_contract.json`、`eda_results.json`、`input_manifest.json`、`resolved_config.json`。
- `ts_operators.md`：只提取声明并与本地批准实现取交集，形成能力摘要。
- SQLite 研究记忆：不存在时自动初始化；检索按数据时间、知识时间和最终测试隔离。
- 运行配置：数量、多样性和模型调用预算。

`agent1_run=latest` 选择本项目 `outputs/agent1` 中最新 completed 的运行。为了固定实验，建议显式提供运行路径。

## 每个 idea 的输出

| 字段 | 含义 |
| --- | --- |
| `idea_id / fingerprint` | 由数据集、机制族、必要字段、方向、期限和窗口建议生成的设计标识 |
| `title / family` | 自然语言标题和机制族 |
| `mechanism / signal_concept` | 可检验的机制与原始信号概念 |
| `required_fields` | 全部必要输入；一次假设仅引用一个已建立契约的数据集 |
| `expected_return_direction` | 原始信号概念与未来收益的预期正/负关系 |
| `forecast_horizon_days` | 计划检验的预测期限，1—252 个交易观察日 |
| `lookback_hint_days` | 有限数量的历史窗口建议，尚不是公式 |
| `applicability / failure_modes` | 适用条件和反驳条件 |
| `evidence_ids` | 当前数据集的真实 EDA 证据，不代表该机制已被验证 |
| `history_record_ids` | 当前可见快照中的历史引用 |
| `required_operators` | 实现能力要求；缺失时标记 needs_operators |
| `field_blockers / status` | 继承的字段限制；research_ready、needs_metadata 或 needs_operators |
| `novelty_status` | 历史设计复用或未发现完全相同设计；不等于经济机制原创 |

JSON schema：`schemas/agent2_ideas.schema.json`。

## 运行与输出目录

```powershell
.\.venv\Scripts\python.exe run_agent2.py --config configs/agent2.example.json
```

每次生成 `outputs/agent2/<run_id>/`，包括：

- `ideas.json`：完整的假设批次、状态、限制和错误。
- `next_agent_payload.json`：供 Agent 3 读取的假设及上游指纹。
- `report.md / report.html`：便于检查的研究设计报告。
- `memory_snapshot.json`：本次可见的有限历史快照。
- `operator_capabilities.json`：启用/禁用算子与明确语义。
- `input_snapshot.json / resolved_config.json / agent_system_prompt.md`：来源、配置与角色。
- `events.jsonl / run_state.json`：模型、工具和完成状态。

## 两种模式

offline 使用明确列出的先验模板（反转、趋势、低波动、量价确认、日内压力、振幅和规模），检查数据与多样性后输出；它用于验证接口，不代表模型自主发现。

llm 通过 inspect_dataset、read_evidence、search_memory、submit_idea、finish_ideas 进行研究。单批最多 20 条假设，默认可用 80 个模型轮次和 256 次工具调用。无效字段、伪造引用、同批重复或数量超预算会返回错误供修复。达到额度时，已通过校验的假设达到配置的最小数量即可提交给 Agent 3，并在日志中标记收尾原因。主流程的最小数量为 1。

模型请求保留研究任务和已接受假设的进度，并优先携带较近的完整工具交互。inspect_dataset 的字段和证据索引按列名与行返回，详情仍可按证据 ID 读取。运行日志记录每次模型调用的上下文大小，原始 EDA 与冻结的研究记忆可从本地运行产物查阅。

同一个设计在后续运行中可以复用并标明历史来源，避免复跑示例命令被误报成新发现。只有外部评估反馈才能说明哪些设计在指定条件下表现好或不好。
