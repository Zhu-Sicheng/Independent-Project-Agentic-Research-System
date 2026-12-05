# Field card: `DlyBid`

_updated 2026-12-05 14:32:00_

- in current panel vocabulary: **no (raw data-contract field, historical records only)**

## EDA evidence

_no Agent-1 EDA evidence for this field (derived or not in raw data)_

## Backtest evidence (32)

| run_id | round | hypothesis | expression | decision | is_sharpe | is_turnover | is_rank_ic | oos_sharpe | holdout_sharpe | subuniverse_sharpe |
|---|---|---|---|---|---|---|---|---|---|---|
| 20261031-systemv1_50 | 0 | Bid-ask spread widening as liquidity-stress predictor of index drawdowns | -1 * ts_zscore(safe_div(ts_mean(safe_div(ts_range(DlyAsk, 10), DlyBid), 10), ts_mean(safe_div(ts_range(DlyAsk, 120), DlyBid), 120)), 120) | - | - | - | - | - | - | - |
| 20261101-sysv1-campaign | 0 | Relative quoted spread expansion versus its own norm as a liquidity-stress state signal | ts_zscore(ts_mean(safe_div(safe_div(DlyAsk, close), safe_div(DlyBid, close)), 20), 120) | - | - | - | - | - | - | - |
| 20261101-sysv1-campaign | 0 | Elevated SPY quoted spread predicts weaker subsequent index returns | 0 - ts_zscore(ts_mean(ts_returns(safe_div(DlyBid, DlyAsk), 1), 5), 60) | - | - | - | - | - | - | - |
| 20261101-sysv1-campaign | 1 | Elevated SPY quoted spread predicts weaker subsequent index returns | 0 - ts_bollinger_position(safe_div(DlyBid, DlyAsk), 20) | - | - | - | - | - | - | - |
| s500-c1-r002 | 2 | 价差收窄作为流动性修复：SPY 相对价差偏离与区间位置的组合择时 | -1 * ts_min_max_diff(safe_div(DlyAsk, DlyBid), 20, 0.5) * ts_min_max_diff(close, 20, 0.5) * safe_div(high, low) | - | - | - | - | - | - | - |
| s500-c1-r007 | 0 | 报价价差压缩后的指数正收益：流动性成本下降的风险承担渠道 | ts_median(safe_div(DlyAsk, DlyBid), 250) / ts_median(safe_div(DlyAsk, DlyBid), 20) | - | - | - | - | - | - | - |
| s500-c1-r007 | 2 | 报价价差压缩后的指数正收益：流动性成本下降的风险承担渠道 | -ts_delta(safe_div(DlyAsk, DlyBid), 250) / ts_std_dev(safe_div(DlyAsk, DlyBid), 250) | - | - | - | - | - | - | - |
| s500-c3-r005 | 0 | Widening relative quoted bid-ask spread on the index proxy signals elevated risk-bearing cost and precedes higher subsequent index return | safe_div(ts_mean(safe_div(DlyAsk, DlyBid) * safe_div(DlyBid, close), 20), ts_mean(safe_div(DlyAsk, DlyBid) * safe_div(DlyBid, close), 120)) | - | - | - | - | - | - | - |
| s500-c3-r005 | 2 | Widening relative quoted bid-ask spread on the index proxy signals elevated risk-bearing cost and precedes higher subsequent index return | safe_div(ts_mean(safe_div(DlyAsk, close), 20), ts_mean(safe_div(DlyBid, close), 120)) | - | - | - | - | - | - | - |
| s500-c4-r010 | 0 | 流动性压力（报价价差相对自身基线走宽）后短期收益补偿更高 | ts_zscore(safe_div(DlyAsk, DlyBid), 63) | - | - | - | - | - | - | - |
| s500-c4-r010 | 1 | 流动性压力（报价价差相对自身基线走宽）后短期收益补偿更高 | ts_zscore(ts_mean(safe_div(DlyAsk, DlyBid), 20), 63) | - | - | - | - | - | - | - |
| s500-c2-r001 | 3 | 报价价差扩张作为流动性紧张代理与短期未来收益 | -ts_zscore(safe_div(safe_div(DlyAsk, DlyBid), ts_mean(safe_div(DlyAsk, DlyBid), 60)), 60) | - | - | - | - | - | - | - |
| s500-c2-r001 | 4 | 报价价差扩张作为流动性紧张代理与短期未来收益 | -ts_zscore(ts_mean(safe_div(DlyBid, DlyAsk), 5), 60) | - | - | - | - | - | - | - |
| s500-c2-r001 | 5 | 报价价差扩张作为流动性紧张代理与短期未来收益 | -ts_zscore(safe_div(DlyBid, DlyAsk), 60) | - | - | - | - | - | - | - |
| s500-c2-r003 | 1 | 市场级流动性压力：相对买卖价差相对其季度常态的扩大预示指数短期收益偏低 | 0 - ts_zscore(safe_div(DlyAsk, DlyBid), 63) | - | - | - | - | - | - | - |
| s500-c3-r003 | 1 | Closing quote pressure in SPY as an unwind-timing signal | -1 * ts_mean(safe_div(close, DlyAsk) * safe_div(high, DlyBid) * safe_div(low, DlyBid), 5) | - | - | - | - | - | - | - |
| s500-c3-r003 | 2 | Closing quote pressure in SPY as an unwind-timing signal | -1 * safe_div(close, DlyAsk) * safe_div(high, DlyBid) * safe_div(low, DlyBid) * ts_returns(high - low, 5) | - | - | - | - | - | - | - |
| s500-c3-r003 | 3 | Closing quote pressure in SPY as an unwind-timing signal | -1 * ts_zscore(ts_mean(safe_div(close, DlyAsk) * safe_div(high, DlyBid) * safe_div(low, DlyBid), 5), 60) | - | - | - | - | - | - | - |
| s500-c4-r002 | 0 | 相对买卖价差抬升预示指数未来一个月收益走弱（SPY流动性状态） | ts_mean(safe_div(DlyBid, DlyAsk), 20) | - | - | - | - | - | - | - |
| s500-c4-r002 | 2 | 相对买卖价差抬升预示指数未来一个月收益走弱（SPY流动性状态） | -1 * ts_zscore(ts_mean(safe_div(DlyBid, DlyAsk), 20), 60) | - | - | - | - | - | - | - |
| s500-c5-r001 | 1 | Compressed SPY bid-ask spread relative to its own recent norm precedes weaker index returns | -1 * safe_div(ts_zscore(safe_div(DlyAsk, close), 63), ts_zscore(safe_div(DlyBid, close), 63)) | - | - | - | - | - | - | - |
| s500-c5-r001 | 2 | Compressed SPY bid-ask spread relative to its own recent norm precedes weaker index returns | -1 * ts_zscore(safe_div(DlyBid, DlyAsk) * safe_div(close, close), 63) | - | - | - | - | - | - | - |
| s500-c6-r006 | 1 | 大盘报价价差扩张：流动性压力抬升预示短期风险资产回报偏低 | -1 * ts_zscore(ts_mean(safe_div(DlyAsk, close), 5), 60) * ts_delta(ts_mean(safe_div(DlyBid, close), 5), 5) | - | - | - | - | - | - | - |
| s500-c6-r006 | 3 | 大盘报价价差扩张：流动性压力抬升预示短期风险资产回报偏低 | -1 * ts_zscore(ts_mean(safe_div(DlyAsk, close), 5), 60) * ts_zscore(ts_mean(safe_div(DlyBid, close), 5), 60) | - | - | - | - | - | - | - |
| s500-c3-r005 | 0 | 市场流动性紧张度与半价差冲击作为短期大盘收益的反向信号 | ts_zscore(safe_div(safe_div(DlyAsk, DlyBid), safe_div(close, close)), 63) | - | - | - | - | - | - | - |
| s500-c5-r002 | 1 | Liquidity stress timing: widening bid-ask spread predicts weaker forward return | -1 * safe_div(safe_div(ts_mean(safe_div(DlyAsk, DlyBid), 10), ts_mean(safe_div(DlyAsk, DlyBid), 63)), 1 + ts_returns(close, 10, 0)) | - | - | - | - | - | - | - |
| s500-c5-r002 | 2 | Liquidity stress timing: widening bid-ask spread predicts weaker forward return | -1 * ts_zscore(ts_mean(safe_div(safe_div(DlyAsk, close), safe_div(DlyBid, close)), 21), 63) | - | - | - | - | - | - | - |
| s500-c5-r002 | 3 | Liquidity stress timing: widening bid-ask spread predicts weaker forward return | -1 * ts_zscore(ts_mean(safe_div(safe_div(DlyAsk, close), safe_div(DlyBid, close)), 10), 63) | - | - | - | - | - | - | - |
| sysv1-h5 | 0 | Bid-ask spread widening as liquidity-stress predictor of index drawdowns | -1 * ts_zscore(safe_div(ts_mean(safe_div(ts_range(DlyAsk, 10), DlyBid), 10), ts_mean(safe_div(ts_range(DlyAsk, 120), DlyBid), 120)), 120) | - | - | - | - | - | - | - |
| camp-c1-r001 | 0 | Relative quoted spread expansion versus its own norm as a liquidity-stress state signal | ts_zscore(ts_mean(safe_div(safe_div(DlyAsk, close), safe_div(DlyBid, close)), 20), 120) | - | - | - | - | - | - | - |
| camp-c3-r003 | 0 | Elevated SPY quoted spread predicts weaker subsequent index returns | 0 - ts_zscore(ts_mean(ts_returns(safe_div(DlyBid, DlyAsk), 1), 5), 60) | - | - | - | - | - | - | - |
| camp-c3-r003 | 1 | Elevated SPY quoted spread predicts weaker subsequent index returns | 0 - ts_bollinger_position(safe_div(DlyBid, DlyAsk), 20) | - | - | - | - | - | - | - |

## Summary

