# 研究记忆库

默认数据库为本目录中的 `research.sqlite3`，由本地 SQLite 自动管理。浏览器知识库读取 `factor_cards` 表，支持添加和删除项目因子与研报因子。

旧版审计表 `records` 仍可供独立研究工具读取。记录包含 `record_id / kind / run_id / logical_id / dataset_id / family / data_end / available_at / created_at / split / outcome / payload_json`。

| kind | 写入方 | 含义 |
| --- | --- | --- |
| `idea` | Agent 2 | 未经收益检验的假设和字段限制 |
| `expression` | Agent 3 | 已通过实现与样本数值检查的表达式，仍未回测 |
| `attempt` | Agent 3 | 语法、数据、数值或冗余问题；不代表经济假设失败 |
| `feedback` | 外部评估导入 | Agent 4/5 或人工提供的评估结果与来源 |
| `manager_decision` | Agent 6 | 当前批次摘要、继续或停止理由及下轮研究方向 |

新版流程将完整实验写到运行产物。Agent 5 选留项目因子，项目分区最多 60 条。Agent 7 保存研报出处、页码和指标口径。已存在的合格样本内反馈会在首次使用时迁入精选库。

Agent 2/3 不能给 idea/expression 写入 positive/negative 的投资表现标签。外部反馈必须给出评估截止日、知识可得时间、数据划分和指标；来源会被标注为导入、未重新计算。

```powershell
# 请先用真实评估结果替换模板。程序不会自动导入该模板。
.\.venv\Scripts\python.exe run_research_memory.py --database research_database/research.sqlite3 --feedback <实际评估反馈.json>
```

研究检索要求 `data_end <= research_end` 且 `available_at <= knowledge_cutoff`。`final_test` 记录可保存用于审计，但不会被研究工具检索。每次运行冻结一个至多 1,000 条的快照，当前运行中的写入不反过来改变其检索结果。检索预留不同结果类型的位置，避免只返回赢家。

默认 knowledge_cutoff 是本次运行开始的真实 UTC 时间；如需历史知识可得性模拟，应显式设置带时区的历史时间。它和研究数据截止日是两个不同维度。模型预训练知识及外部评估来源的真实性不由数据库过滤机制保证。

重复执行相同命令时，历史设计可以明确标注为复用；这不是新发现。同一批次的相同设计或规范化表达式会被拒绝。相同记录身份只有在内容与时间/划分等元数据相同的情况下才允许幂等重试。
