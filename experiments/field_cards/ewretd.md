# Field card: `ewretd`

_updated 2026-11-28 11:04:35_

- in current panel vocabulary: **no (raw data-contract field, historical records only)**

## EDA evidence

_no Agent-1 EDA evidence for this field (derived or not in raw data)_

## Backtest evidence (30)

| run_id | round | hypothesis | expression | decision | is_sharpe | is_turnover | is_rank_ic | oos_sharpe | holdout_sharpe | subuniverse_sharpe |
|---|---|---|---|---|---|---|---|---|---|---|
| 20261031-systemv1_50 | 0 | Cross-sectional dispersion regime and index reversal after wide-dispersion days | -1 * (ts_zscore(ts_sum(ewretd, 5), 60) - ts_zscore(ts_sum(vwretd, 5), 60)) * ts_ir(returns, 60) | - | - | - | - | - | - | - |
| 20261031-systemv1_50 | 0 | Index idiosyncratic-to-common volatility ratio predicts index reversal | -1 * ts_ir(returns, 20) * safe_div(ts_ir(ewretd, 20), ts_ir(vwretd, 20)) | - | - | - | - | - | - | - |
| 20261101-sysv1-campaign | 0 | Breadth versus capitalization weighting: equal-weighted return dominating cap-weighted return signals broad participation and continued strength | safe_div(ts_mean(ewretd, 10), ts_mean(vwretd, 20)) | - | - | - | - | - | - | - |
| 20261101-sysv1-campaign | 0 | Equal-weighted minus value-weighted leadership gap predicts index reversal | 0 - ts_zscore(ts_returns(safe_div(ewretd, vwretd), 5), 60) | - | - | - | - | - | - | - |
| 20261101-sysv1-campaign | 1 | Equal-weighted minus value-weighted leadership gap predicts index reversal | 0 - ts_zscore(ts_returns(safe_div(vwretd, ewretd), 5), 60) | - | - | - | - | - | - | - |
| s500-c1-r004 | 0 | 等权与市值权收益差收敛：横截面广度走弱后市场层面的短期修复 | -1 * ts_zscore(ts_mean(safe_div(vwretd, ewretd), 10), 60) | - | - | - | - | - | - | - |
| s500-c1-r004 | 1 | 等权与市值权收益差收敛：横截面广度走弱后市场层面的短期修复 | -1 * ts_zscore(ts_mean(safe_div(ewretd, vwretd), 10), 60) | - | - | - | - | - | - | - |
| s500-c1-r004 | 2 | 等权与市值权收益差收敛：横截面广度走弱后市场层面的短期修复 | -1 * ts_zscore(ts_mean(safe_div(ewretd, vwretd), 20), 60) | - | - | - | - | - | - | - |
| s500-c2-r003 | 0 | Concentrated cap-weighted declines (index return lagging equal-weighted breadth) precede index rebounds | ts_mean(ts_zscore(ewretd, 60) - ts_zscore(returns, 60), 10) | - | - | - | - | - | - | - |
| s500-c2-r003 | 1 | Concentrated cap-weighted declines (index return lagging equal-weighted breadth) precede index rebounds | ts_mean(ts_zscore(ewretd, 20) - ts_zscore(returns, 20), 10) | - | - | - | - | - | - | - |
| s500-c2-r003 | 2 | Concentrated cap-weighted declines (index return lagging equal-weighted breadth) precede index rebounds | ts_mean(safe_div(returns, ts_mean(ewretd, 10)), 10) - ts_mean(safe_div(returns, ts_mean(ewretd, 10)), 60) | - | - | - | - | - | - | - |
| s500-c1-r002 | 0 | 残余特质波动率上升预示指数层面短期负面回撤（时序信号） | -1 * ts_av_diff(safe_div(ts_std_dev(ewretd, 20), ts_std_dev(vwretd, 20)), 63) | - | - | - | - | - | - | - |
| s500-c1-r002 | 1 | 残余特质波动率上升预示指数层面短期负面回撤（时序信号） | -1 * safe_div(ts_std_dev(ewretd, 20), ts_std_dev(vwretd, 20)) | - | - | - | - | - | - | - |
| s500-c1-r002 | 2 | 残余特质波动率上升预示指数层面短期负面回撤（时序信号） | -1 * (ts_zscore(safe_div(ewretd, vwretd), 63) - ts_av_diff(ts_zscore(safe_div(ewretd, vwretd), 63), 20)) | - | - | - | - | - | - | - |
| s500-c1-r006 | 0 | Market-wide cap-weighted versus equal-weighted return gap as a breadth-style state variable for the index | -1 * (ts_delta(safe_div(ts_mean(vwretd, 21), ts_std_dev(vwretd, 21)), 21) - ts_delta(safe_div(ts_mean(ewretd, 21), ts_std_dev(ewretd, 21)), 21)) | - | - | - | - | - | - | - |
| s500-c1-r006 | 1 | Market-wide cap-weighted versus equal-weighted return gap as a breadth-style state variable for the index | -1 * (ts_zscore(vwretd, 63) - ts_zscore(ewretd, 63)) | - | - | - | - | - | - | - |
| s500-c2-r002 | 1 | Breadth divergence: equal-weight minus cap-weight index performance | 0.5 * (ts_zscore(ewretd, 60) - ts_zscore(vwretd, 60)) + 0.5 * (ts_zscore(ewretx, 60) - ts_zscore(vwretx, 60)) | - | - | - | - | - | - | - |
| s500-c2-r002 | 2 | Breadth divergence: equal-weight minus cap-weight index performance | 0.5 * (ts_zscore(ewretd, 20) - ts_zscore(vwretd, 20)) + 0.5 * (ts_zscore(ewretx, 20) - ts_zscore(vwretx, 20)) | - | - | - | - | - | - | - |
| s500-c2-r002 | 3 | Breadth divergence: equal-weight minus cap-weight index performance | ts_zscore(ewretd, 60) - ts_zscore(vwretd, 60) + ts_zscore(ewretx, 60) - ts_zscore(vwretx, 60) | - | - | - | - | - | - | - |
| s500-c3-r002 | 0 | 等权与市值加权横截面收益差的风格轮动信号 | ts_zscore(safe_div(ewretd, vwretd), 63) | - | - | - | - | - | - | - |
| s500-c3-r002 | 1 | 等权与市值加权横截面收益差的风格轮动信号 | ts_mean(safe_div(ewretd, vwretd), 63) | - | - | - | - | - | - | - |
| s500-c3-r002 | 2 | 等权与市值加权横截面收益差的风格轮动信号 | ts_ir(safe_div(ewretd, vwretd), 63) | - | - | - | - | - | - | - |
| s500-c6-r005 | 2 | 等权与市值加权市场收益的差(广度)衡量风险扩散，扩散期后指数收益走低 | -1 * ts_zscore(ts_sum(ts_zscore(ewretd, 120) - ts_zscore(vwretd, 120), 40), 120) * safe_div(ts_std_dev(close, 40), ts_std_dev(close, 40)) | - | - | - | - | - | - | - |
| s500-c6-r005 | 3 | 等权与市值加权市场收益的差(广度)衡量风险扩散，扩散期后指数收益走低 | -1 * ts_zscore(ts_sum(ts_zscore(ewretd, 120) - ts_zscore(vwretd, 120), 20), 120) * safe_div(ts_std_dev(close, 40), ts_std_dev(close, 40)) | - | - | - | - | - | - | - |
| s500-c6-r005 | 4 | 等权与市值加权市场收益的差(广度)衡量风险扩散，扩散期后指数收益走低 | -1 * ts_zscore(ts_sum(ts_zscore(ewretd, 60) - ts_zscore(vwretd, 60), 20), 60) * safe_div(ts_std_dev(close, 20), ts_std_dev(close, 60)) | - | - | - | - | - | - | - |
| sysv1-h5 | 0 | Cross-sectional dispersion regime and index reversal after wide-dispersion days | -1 * (ts_zscore(ts_sum(ewretd, 5), 60) - ts_zscore(ts_sum(vwretd, 5), 60)) * ts_ir(returns, 60) | - | - | - | - | - | - | - |
| sysv1-h5 | 0 | Index idiosyncratic-to-common volatility ratio predicts index reversal | -1 * ts_ir(returns, 20) * safe_div(ts_ir(ewretd, 20), ts_ir(vwretd, 20)) | - | - | - | - | - | - | - |
| camp-c1-r004 | 0 | Breadth versus capitalization weighting: equal-weighted return dominating cap-weighted return signals broad participation and continued strength | safe_div(ts_mean(ewretd, 10), ts_mean(vwretd, 20)) | - | - | - | - | - | - | - |
| camp-c3-r003 | 0 | Equal-weighted minus value-weighted leadership gap predicts index reversal | 0 - ts_zscore(ts_returns(safe_div(ewretd, vwretd), 5), 60) | - | - | - | - | - | - | - |
| camp-c3-r003 | 1 | Equal-weighted minus value-weighted leadership gap predicts index reversal | 0 - ts_zscore(ts_returns(safe_div(vwretd, ewretd), 5), 60) | - | - | - | - | - | - | - |

## Summary

