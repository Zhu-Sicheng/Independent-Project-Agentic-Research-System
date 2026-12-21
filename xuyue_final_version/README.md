# 量价因子研究 Agent 1–7

EDA 默认抽取 48 个股票文件，个股回测独立读取 `processed/panel/` 中的 1,195 只历史证券，按每日有效成分建仓。切换到 CSV 时也使用完整文件清单。旧的 `selected` 配置自动按全量面板运行。默认网格预算 16，信号当日收盘成交、成本 0 bps。若信号在收盘后才可得，请选择次日收盘。SPY 单独读取 CSV。

网页「回测与预算设置」可调整最低有效证券数、最长连续空仓天数和最低有效交易日占比。回测榜红标可点开查看触发原因，含被淘汰的网格参数统计。

每轮先检查经济逻辑，再以样本内净 Sharpe 搜索参数、检查稳定性。Agent 6 可将待优化因子打回 Agent 2/3。弱因子首轮可获得改写机会，每个数据集和机制最多选一个父因子。仅使用样本内证据做裁决。

每次运行的 `summary.csv` 可从回测榜下载。运行目录的 `field_cards/` 保存字段证据与近期评估，`pool/` 保存被接受的因子清单、信号矩阵、日收益及收益相关性。跨运行的样本内记录保存在 `outputs/pipeline/experiments.sqlite3`。Agent 7 从 PDF 提取原文公式和研究思路，保留来源页码。

## 本地浏览器

在项目根目录运行 PowerShell 命令。服务默认监听本机 `127.0.0.1:8765`。

```powershell
.\.venv\Scripts\python.exe run_dashboard.py --open
```

填写任务目标、模式和预算后点击 **开始研究**。**Agent 2 因子猜想**在进度区下方按轮次显示已校验的自然语言假设。**运行记录**实时展示模型输出、工具调用与评估理由。**因子回测**按样本外净 Sharpe 降序展示，缺少样本外结果的候选排在末尾。

**因子知识库**包含项目因子和研报因子。两个分区都支持手动添加和删除。项目库优先留下样本内有效、覆盖足够的候选，最多保留 60 条，完整实验保存在运行记录中。首次打开新版知识库时，已有且符合门槛的项目回测反馈会纳入精选库。

在 **Agent 7 导入研报** 中可上传 32 MB 以内有文字层的 PDF。Agent 7 使用当前配置的网关独立摘录因子说明、公式、多项表现指标和来源页码。也可单独设置 `AGENT7_BASE_URL`、`AGENT7_API_KEY`、`AGENT7_MODEL`。如遇相似因子，按可比较口径保留更好的条目，比较依据不足时保留已有条目。扫描版先生成 OCR 文字层再上传。

LLM 模式可在 **模型请求重试** 中设置每个 API 请求的最大尝试次数和重试间隔。默认最多 6 次（含首次请求），遇到可重试的网关错误或超时后等待 15 秒再发送同一个请求。运行记录会显示下一次尝试及等待时间。命令行可在 `configs/pipeline.example.json` 中设置 `api_max_attempts` 和 `api_retry_wait_seconds`。

命令行入口使用相同流程。可在示例配置或页面中设置交易成本、研究日期、首轮假设上限、评估预算和字段审批选项。首轮默认最多 20 个假设，每个最多 3 个公式。后续轮次比较同一机制下的公式变体。

回测详情按样本内、样本外和保留集展示 Pearson IC、Rank IC 与多期限 IC decay。各期限只统计从信号日到持有期结束都落在同一分区内的观测。具体成交时点和指标口径见[回测说明](docs/agent_pipeline_notes.md)。

```powershell
.\.venv\Scripts\python.exe run_agent6.py --config configs/pipeline.example.json
```

离线模式依据可用数据和模板扩展机制覆盖。LLM 模式在本地后端读取 `.env` 或进程环境，并将任务和有界研究证据发送到配置的模型网关。Agent 1、2、3 和 6 使用兼容 Chat Completions 工具调用的模型。Agent 4 的评审使用本地规则。

项目侧的累计 token 上限和单次输出上限均已移除，输出长度由模型网关决定。运行事件继续记录服务返回的 token 用量。旧配置里的 `max_total_tokens`、`max_output_tokens` 和 `token_parameter` 会在读取时忽略。

## 研究流程

| 角色 | 负责什么 | 主要输出 |
| --- | --- | --- |
| Agent 1 | 数据理解、选择与执行 EDA、建立字段契约 | EDA 证据、报告、数据契约 |
| Agent 2 | 根据 EDA、字段条件和历史实验提出可检验假设 | 自然语言 ideas、方向、期限、依据和失效条件 |
| Agent 3 | 将假设实现为受约束表达式，检查时间和数值可用性 | 表达式、预热/滞后、研究试算、验证记录和重跑脚本 |
| Agent 4 | 在历史股票池上完成样本内回测、网格和稳定性评审 | 净收益指标、选定参数与分段展示 |
| Agent 5 | 从开发期评估中保留值得继续研究的项目因子 | 项目因子卡、样本内指标和评审依据 |
| Agent 6 | 根据样本内证据选择父因子并决定是否继续 | 本轮摘要、入选父因子及下一轮提纲 |
| Agent 7 | 独立读取上传的研报，提取因子与来源并处理相似记录 | 研报因子卡和导入结果 |

产物保存到 `outputs/pipeline/<run_id>/`，记忆库沿用 `research_database/research.sqlite3`。轮次决策使用样本内开发证据。样本外与保留集指标在研究结束后计算。回测假设、脚本和默认配置见 [项目笔记](docs/agent_pipeline_notes.md)。

Agent 2/3 说明：[Agent 2 契约](docs/agent2_contract.md)、[Agent 3 契约](docs/agent3_contract.md)、[研究记忆库](research_database/README.md)。

已有 Agent 1 运行后，可以直接在当前 PowerShell 中运行：

```powershell
.\.venv\Scripts\python.exe run_agent2.py --config configs/agent2.example.json
.\.venv\Scripts\python.exe run_agent3.py --config configs/agent3.example.json
```

默认使用最新 completed 上游运行。需要固定实验时：

```powershell
.\.venv\Scripts\python.exe run_agent2.py --config configs/agent2.example.json --agent1-run outputs/agent1/<agent1_run_id>
.\.venv\Scripts\python.exe run_agent3.py --config configs/agent3.example.json --agent1-run outputs/agent1/<agent1_run_id> --agent2-run outputs/agent2/<agent2_run_id>
```

Agent 2/3 的 offline 模式用于验证工具与接口，采用公开标识的先验模板，不代表 LLM 自主研究效果。真实 LLM 入口已实现，使用同类 Chat Completions 工具调用接口：

```powershell
$env:AGENT2_BASE_URL = 'https://hkust.azure-api.net/hkust-genai/v1'
$env:AGENT2_API_KEY = '<实际 key>'
$env:AGENT2_MODEL = '<实际支持工具调用的模型 ID>'
$env:AGENT3_BASE_URL = $env:AGENT2_BASE_URL
$env:AGENT3_API_KEY = $env:AGENT2_API_KEY
$env:AGENT3_MODEL = $env:AGENT2_MODEL
.\.venv\Scripts\python.exe run_agent2.py --config configs/agent2.example.json --mode llm
.\.venv\Scripts\python.exe run_agent3.py --config configs/agent3.example.json --mode llm
```

密钥只从环境变量读取。`.env.example` 不会自动加载。示例使用 `api-key` 认证头，其他提供商可能需要改为 `Authorization`。模型需支持工具调用。模型接口失败或工具预算耗尽时，运行会记录实际状态。

当前字段的首次可得时间、单位和复权口径尚待确认。Agent 3 保留字段限制。Agent 4 对这些表达式的评估带有研究候选标记，可在配置中只接受字段已获批准的候选。

完整检查：`.\.venv\Scripts\python.exe -m unittest discover -s tests -v`。

## Agent 1：量化研究数据理解与自适应 EDA

这是五角色因子研究系统的第一个模块。它读取数据，建立可检查的字段使用契约，选择并运行 EDA，然后把证据和限制交给后续研究环节。

**角色职责：** 数据理解 → 选择分析 → 生成脚本 → 执行 → 读结果 → 追加检查 → 输出证据、报告和字段约束。

**职责边界：** 本模块不生成因子 idea、因子表达式、IC、组合收益或回测结论，不把同期相关性解释为预测能力，不修改原始文件，也不擅自填充或清洗数据。

角色提示词见 [prompts/agent1_system.md](prompts/agent1_system.md)。完整输入输出说明见 [docs/agent1_contract.md](docs/agent1_contract.md)。

## 运行方式

需要 Python 3.11+。若 `python` 或 `py` 指向不可用的 Windows Store 别名，请使用真实解释器路径。

本工作区已经建立 `.venv`。在 PowerShell 中运行：

```powershell
# 快速查看：每个相同 schema 的数据集最多分析 3 个文件。
.\.venv\Scripts\python.exe run_agent1.py --config configs/agent1.example.json --max-files-per-dataset 3

# 分析全部已发现文件。示例配置的单文件前缀上限为 20,000 行。
.\.venv\Scripts\python.exe run_agent1.py --config configs/agent1.example.json

# 显式移除文件数量和单文件行数上限。
.\.venv\Scripts\python.exe run_agent1.py --config configs/agent1.example.json --max-files-per-dataset 0 --max-rows-per-file 0

# 改变研究数据边界；示例日期只用于演示，并非推荐的训练/测试划分。
.\.venv\Scripts\python.exe run_agent1.py --config configs/agent1.example.json --research-end 2019-12-31
```

`research_end` 必须由命令行或配置显式提供。示例配置使用 `2020-12-31`。目录和 schema 发现覆盖输入目录，实际数值分析按截止日过滤。日期无法解析的观察会被排除并计数。

在另一台电脑上创建环境：

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

建议使用独立环境。脚本子进程使用相同解释器和 `-P` 安全路径选项，继承该解释器可用的包；同时清除 API 凭据等不需要的环境变量。

## 离线模式与 LLM 模式

`offline` 模式按数据类型选择预置分析，运行同样的脚本和输出流程，不调用模型。它用于核对 EDA 工具、证据和接口，不能作为自主决策能力的实验证据。

`llm` 模式先运行不可跳过的基础检查，再让模型通过工具调用检查数据、选择补充分析、读取结果并提交总结。需要支持 Chat Completions 工具调用的接口。

```powershell
$env:AGENT1_BASE_URL = 'https://hkust.azure-api.net/hkust-genai/v1'
$env:AGENT1_API_KEY = '<你的 API key>'
$env:AGENT1_MODEL = '<学校平台实际提供的模型 ID>'
.\.venv\Scripts\python.exe run_agent1.py --config configs/agent1.example.json --mode llm --max-files-per-dataset 3
```

示例配置使用 HKUST 的 `api-key` 请求头。接入使用 Bearer 认证的接口时，将 `llm.auth_header` 改为 `Authorization`。`.env.example` 只是模板，程序**不会自动加载** `.env`。

用实际账号验证模型是否支持 `tools`，确认网关支持后可以启用 `strict_tools`。应用会校验工具参数。连接失败、工具或轮次预算耗尽时会保留计算结果并标记状态。

LLM 接收字段、范围、统计证据和可能包含类别值的工具输出，不接收 API 密钥。启用此模式即会将这些上下文发往配置的服务。密钥只从环境变量读取，不写入配置快照或日志。

接入依据：[OpenAI function calling](https://developers.openai.com/api/docs/guides/function-calling)、[HKUST API integration](https://itso.hkust.edu.hk/services/general-it-services/generative-ai-tools/hkust-genai-api-service/integration-ai-tools)。本实现没有对具体学校模型做在线调用验证。

## Agent 如何写脚本

模型提交 `dataset_id / analyses / columns / rationale`，经过校验后，程序把分析规格编译为真实 Python 脚本，保存到 `scripts/`，并在有超时限制的子进程运行。

这是**受约束的分析规格生成**。模型选择和组合分析，不提交任意 Python 源码；脚本调用本项目可审计的分析实现。子进程不是任意代码的安全沙箱。如果未来需要自由生成 Python，应另外接入真正的隔离环境。

每个生成脚本都有对应的 `jobs/*.json`，其中保存字段选择、选择理由、配置、来源 SHA-256 和实现代码 SHA-256。重跑示例：

```powershell
.\.venv\Scripts\python.exe outputs/agent1/<run_id>/scripts/eda_001.py
```

数据或实现发生变化时，旧脚本会拒绝静默重跑。请重新创建一次运行。当前路径使用绝对路径，移动项目后也应创建新运行。

## 输入支持与当前数据

- CSV/TSV：默认 UTF-8 BOM 兼容；解码失败时尝试 GB18030，可用 override 指定编码与分隔符。
- JSON/JSONL：支持平面表格；嵌套单元格需要先显式展平。
- Parquet：需要额外安装 `pyarrow`。
- XLSX：需要额外安装 `openpyxl`；默认读取第一个工作表，可指定 `sheet_name`。
- 原始音频、图像和任意文档不作为表格自动读取，跳过原因会记录。

同目录、同格式、相同有序字段和相同元数据配置的文件会被视为一个数据集。当前股票文件因此可以统一分析，不必每个证券调用一次模型。行数上限按文件前缀应用，均匀行样本只在已经纳入分析的范围内抽取；未分析部分不会被概括成全量结果。

`configs/agent1.example.json` 针对现有行情、SPY、历史成分、证券映射和行业分类设置了结构识别。证券 ID 的实际连接、历史行业分类可得性、复权口径和数据单位仍需复核。

## 输出

每次运行写入独立的 `outputs/agent1/<run_id>/`，不覆盖旧运行。

| 文件 | 用途 |
| --- | --- |
| `report.html` / `report.md` | 面向研究者的范围、主要发现、图表与限制 |
| `data_contract.json` | 字段含义、可得性、研究使用状态及阻塞原因 |
| `next_agent_payload.json` | 交给 Agent 2 的精简输入 |
| `eda_results.json` | 程序发现、模型解读、证据索引和分析结果引用 |
| `field_catalog.csv` | 便于人工检查的字段表 |
| `input_manifest.json` | 数据集分组、源文件与跳过项 |
| `resolved_config.json` | 本次运行的配置快照，不包含密钥 |
| `scripts/` / `jobs/` | 可重跑脚本、分析规格和指纹 |
| `analysis/` | 计算结果 JSON、统计证据与图表 |
| `logs/` / `events.jsonl` | 子进程输出与模型/工具调用记录 |
| `run_state.json` | 完成状态、预算使用与失败记录 |

字段状态包括 `eligible`、`candidate_requires_confirmation`、`context_only`、`requires_transformation` 和 `prohibited`。示例配置没有擅自批准任何金融字段：数值候选仍可供 Agent 2 思考，但后续实现必须解决 blocking_reasons。

只有明确提供单位、首次可得时点、PIT 确认、字段批准，以及必要的价格复权说明，同时通过本次数据检查的字段，才可能标记为 `eligible`。该状态不代表该字段具有预测能力。

## 检查与局限

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

检查覆盖时间截断、YYYYMMDD 解析、分证券收益、来源指纹、字段批准、脚本运行、证据引用和模拟模型工具循环。

均值、方差、极值和基础计数基于实际纳入分析的行计算；分位数、相关性、文本诊断和漂移使用有记录的均匀行样本。已识别的标签/未来收益列只报告 schema，其值会被屏蔽，不进入分布或模型上下文。未识别的业务语义仍需人工确认。时间覆盖只统计观察日期，不推断交易所应有交易日。未带时区的时间按 UTC 解释；事件级数据需要先确认时区与可得时点。有效区间表过滤所有已识别的区间起点，未来终点在分析视图中截到截止日，原始文件不改写。

跨文件同一证券的连续收益和全局重复键尚未合并验证；跨数据集证券映射、历史股票池连接也尚未自动验证。这些限制会进入输出契约。模型引用的证据 ID 会被验证，但文字解释仍需要研究者复核。

退出码：`0` 完成；`2` 有部分结果但未全部完成；`1` 配置错误或没有可用分析结果。
