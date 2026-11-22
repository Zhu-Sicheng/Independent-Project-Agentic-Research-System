# Field card: `vwretx`

_updated 2026-11-22 17:49:00_

- in current panel vocabulary: **no (raw data-contract field, historical records only)**

## EDA evidence

_no Agent-1 EDA evidence for this field (derived or not in raw data)_

## Backtest evidence (6)

| run_id | round | hypothesis | expression | decision | is_sharpe | is_turnover | is_rank_ic | oos_sharpe | holdout_sharpe | subuniverse_sharpe |
|---|---|---|---|---|---|---|---|---|---|---|
| s500-c2-r002 | 1 | Breadth divergence: equal-weight minus cap-weight index performance | 0.5 * (ts_zscore(ewretd, 60) - ts_zscore(vwretd, 60)) + 0.5 * (ts_zscore(ewretx, 60) - ts_zscore(vwretx, 60)) | - | - | - | - | - | - | - |
| s500-c2-r002 | 2 | Breadth divergence: equal-weight minus cap-weight index performance | 0.5 * (ts_zscore(ewretd, 20) - ts_zscore(vwretd, 20)) + 0.5 * (ts_zscore(ewretx, 20) - ts_zscore(vwretx, 20)) | - | - | - | - | - | - | - |
| s500-c2-r002 | 3 | Breadth divergence: equal-weight minus cap-weight index performance | ts_zscore(ewretd, 60) - ts_zscore(vwretd, 60) + ts_zscore(ewretx, 60) - ts_zscore(vwretx, 60) | - | - | - | - | - | - | - |
| s500-c4-r002 | 0 | 市场宽度改善（等权跑赢加权）预示指数未来一个月收益更高（SPY市场宽度） | safe_div(ts_mean(ewretx, 20), ts_mean(vwretx, 20)) | - | - | - | - | - | - | - |
| s500-c7-r005 | 1 | 等权与市值加权收益差走阔方向预示指数后续强弱 | ts_zscore(safe_div(ewretx, vwretx), 252) | - | - | - | - | - | - | - |
| s500-c7-r005 | 3 | 等权与市值加权收益差走阔方向预示指数后续强弱 | ts_zscore(safe_div(ewretx, vwretx), 126) | - | - | - | - | - | - | - |

## Summary

