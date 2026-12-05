# Field card: `sprtrn`

_updated 2026-12-05 14:32:00_

- in current panel vocabulary: **no (raw data-contract field, historical records only)**

## EDA evidence

_no Agent-1 EDA evidence for this field (derived or not in raw data)_

## Backtest evidence (2)

| run_id | round | hypothesis | expression | decision | is_sharpe | is_turnover | is_rank_ic | oos_sharpe | holdout_sharpe | subuniverse_sharpe |
|---|---|---|---|---|---|---|---|---|---|---|
| s500-c7-r004 | 0 | 指数成交量高潮状态：下跌伴相对放量后的短期弱势 | -1 * safe_div(ts_returns(close, 5) * ts_sum(sprtrn, 5), ts_std_dev(sprtrn, 63)) * safe_div(ts_mean(volume, 5), ts_mean(volume, 252)) | - | - | - | - | - | - | - |
| s500-c7-r004 | 1 | 指数成交量高潮状态：下跌伴相对放量后的短期弱势 | -1 * ts_returns(close, 5) * ts_sum(sprtrn, 5) * safe_div(ts_mean(volume, 5), ts_mean(volume, 252)) | - | - | - | - | - | - | - |

## Summary

