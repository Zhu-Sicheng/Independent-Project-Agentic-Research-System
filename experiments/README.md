# Experiments

One directory per experiment, named `<YYYYMMDD>-<slug>` so the listing is
chronological. Raw run directories live in `<experiment>/runs/` (local, gitignored)
and archived attempt records in `<experiment>/records/`.

| directory | date | what | records | reports | figures | runs | evaluations |
|---|---|---|---|---|---|---|---|
| 20261030-llm-real | 20261030 | 2026-10-30 real-LLM mining run | 1 | 1 |  |  |  |
| 20261030-us-mining | 20261030 | 2026-10-30 US equity mining run | 1 | 1 |  |  |  |
| 20261031-batch10 | 20261031 | 2026-10-31 classic batch10 | 2 | 1 |  |  |  |
| 20261031-batch100 | 20261031 | 2026-10-31 100-hypothesis batch | 27 | 17 |  |  |  |
| 20261031-e2e | 20261031 | 2026-10-31 end-to-end smoke run | 1 | 1 |  |  |  |
| 20261031-systemv1_50 | 20261031 | Published results: `systemv1_50` |  |  | 53 | 7 | 56 |
| 20261101-sysv1-campaign | 20261101 | Published results: `sysv1-campaign` |  |  | 275 | 19 | 267 |
| 20261114-systemv1-500 | 20261114 | Published results: `systemv1-500` |  |  |  |  |  |
| 20261115-systemv1-500 | 20261115 | Published results: `systemv1-500` |  |  | 60 |  |  |
| 20261122-systemv1-500 | 20261122 | Published results: `systemv1-500` |  |  | 60 |  |  |
| 20261127-systemv1-500 | 20261127 | Published results: `systemv1-500` |  |  | 60 |  |  |
| 20261129-ab-debate | 20261129 | 同 idea 的 Debater A/B 对比（with vs without） |  |  |  | 2 |  |
| 20261205-ab-informed-debate | 20261205 | Informed Debater A/B：给 debater 更多信息 vs 普通 debater |  |  |  | 2 |  |
| 20261205-ab-rich-debate | 20261205 | Rich Debater A/B：debater 掌握更多信息 vs 上一版 informed debater |  |  |  | 2 |  |
| 20261206-frozen-review-ab | 20261206 | 固定表达式 Reviewer A/B：Debater 是否能提升 accept 池精度 |  |  |  |  |  |
| 20261213-ab-rich-vs-none | 20261213 | 有 debater（全面信息）vs 无 debater：同 idea 对照实验 |  |  |  | 2 |  |
