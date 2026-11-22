# Field card: `cap`

_updated 2026-11-22 17:49:00_

- in current panel vocabulary: **yes**

## EDA evidence

| source_field | dataset_id | semantic_role | factor_usage | unit | missing_fraction | blocking_reasons |
|---|---|---|---|---|---|---|
| Adj_MktCap | ds_86999418bce1 | market_cap | candidate_requires_confirmation | - | 0 | point_in_time_not_verified;earliest_availability_unknown;unit_unknown;not_approved_in_reviewed_config;full_selected_dataset_not_successfully_profiled |
| DlyCap | ds_bd2eab70d3b9 | market_cap | candidate_requires_confirmation | - | 0 | point_in_time_not_verified;earliest_availability_unknown;unit_unknown;not_approved_in_reviewed_config |

## Backtest evidence (337)

| run_id | round | hypothesis | expression | decision | is_sharpe | is_turnover | is_rank_ic | oos_sharpe | holdout_sharpe | subuniverse_sharpe |
|---|---|---|---|---|---|---|---|---|---|---|
| s500-c3-r007 | 1 | Market-cap repair after a drawdown: names that recovered capitalisation within a noisy window outperform | -1 * safe_div(ts_max_diff(cap, 126), ts_max(cap, 126)) * safe_div(close, ts_max(close, 126)) | accept | 1.443 | 86.5 | 0.0092 | 0.438 | 0.082 | 1.387 |
| s500-c3-r007 | 0 | Market-cap repair after a drawdown: names that recovered capitalisation within a noisy window outperform | -1 * ts_max_diff(cap, 63) * safe_div(close, close) | abandon | 1.421 | 90.6 | 0.0103 | 0.431 | 0.133 | 1.414 |
| s500-c3-r008 | 0 | Short-horizon overreaction in illiquid names reverses more strongly | -1 * safe_div(ts_returns(close, 5), ts_mean(safe_div(volume, cap), 20)) | optimize | 1.300 | 47.0 | 0.0120 | 0.287 | 0.866 | 1.300 |
| s500-c3-r003 | 0 | Residual size within the index as a liquidity-friction premium | -1 * safe_div(safe_div(ts_mean(volume, 21) * ts_mean(close, 21), ts_mean(cap, 21)), ts_mean(safe_div(volume, cap), 21)) | abandon | 1.221 | 0.9 | 0.0042 | 0.774 | 0.622 | 1.221 |
| s500-c5-r003 | 0 | Short-horizon reversal conditioned on turnover intensity: low-participation losers recover within two weeks | -1 * safe_div(ts_returns(close, 10), safe_div(ts_mean(volume, 10), ts_mean(cap, 10))) | optimize | 1.169 | 50.2 | 0.0102 | 0.425 | 0.157 | 1.083 |
| s500-c6-r003 | 0 | 短期反转：极端收益后的过度反应修正 | -(ts_sum(ts_returns(close, 1, 0), 5)) * safe_div(ts_mean(volume, 20), cap) | abandon | 1.134 | 85.8 | 0.0114 | 0.191 | 0.675 | 1.134 |
| s500-c3-r007 | 2 | Market-cap repair after a drawdown: names that recovered capitalisation within a noisy window outperform | (1 - ts_scale(ts_max_diff(cap, 126), 126, 0)) * safe_div(close - ts_min(close, 126), ts_max(close, 126) - ts_min(close, 126)) | optimize | 1.093 | 86.6 | 0.0096 | -0.003 | -0.126 | 1.093 |
| s500-c6-r003 | 1 | 短期反转：极端收益后的过度反应修正 | -ts_sum(ts_returns(close, 1, 0), 5) * ts_bollinger_position(safe_div(ts_mean(volume, 20), cap), 60, 2.0) | abandon | 1.075 | 84.4 | 0.0105 | 0.206 | 0.682 | 1.075 |
| s500-c2-r005 | 2 | 横截面：小市值与相对规模的负向收益预测 | 0 - ts_zscore(safe_div(cap, ts_mean(cap, 21)), 63) | accept | 1.061 | 49.7 | 0.0145 | -0.077 | 0.154 | 1.061 |
| s500-c2-r006 | 2 | Shared rather than own-news moves revert: the systematic component of a stock's recent return predicts negative continuation while the idiosyncratic component d | -ts_zscore(close * cap - ts_mean(close * cap, 63), 126) | accept | 1.016 | 30.3 | 0.0142 | 0.070 | 0.195 | 1.016 |
| s500-c2-r005 | 0 | 横截面：小市值与相对规模的负向收益预测 | 0 - ts_zscore(cap, 21) | optimize | 0.988 | 29.4 | 0.0098 | -0.007 | 0.337 | 0.988 |
| s500-c1-r005 | 0 | 规模溢价：小市值股票的月度正向预期 | -1 * ts_zscore(ts_mean(cap, 5), 20) | optimize | 0.962 | 29.8 | 0.0087 | 0.046 | 0.335 | 0.962 |
| s500-c2-r001 | 1 | 规模调整后的中期价格动量：12-1 月收益排名延续 | ts_returns(close, 252) - ts_returns(close, 21) - ts_zscore(cap, 21) | abandon | 0.960 | 27.5 | 0.0122 | -0.018 | 0.946 | 0.960 |
| s500-c3-r005 | 1 | 放量滞涨（量增价不动）对下月收益的负向预测 | -ts_mean(ts_returns(close, 1), 10) * safe_div(ts_mean(volume, 10), ts_sum(volume, 60)) * safe_div(ts_mean(volume, 60), cap) | abandon | 0.946 | 35.4 | 0.0085 | 0.244 | 0.319 | 0.946 |
| s500-c1-r005 | 1 | 规模溢价：小市值股票的月度正向预期 | -1 * safe_div(cap - ts_mean(cap, 21), ts_mean(cap, 21)) | abandon | 0.915 | 53.8 | 0.0079 | 0.397 | 0.750 | 0.915 |
| s500-c3-r008 | 2 | Short-horizon overreaction in illiquid names reverses more strongly | -1 * (ts_returns(close, 5) / (1 + abs(ts_returns(close, 5)))) * (2 / (1 + ts_zscore(safe_div(volume, cap), 20))) | optimize | 0.908 | 64.0 | 0.0073 | -0.073 | 0.883 | 0.908 |
| s500-c7-r005 | 0 | 市值上下文中枢偏移：市值相对自身趋势的异常跃升伴随后续回撤 | -ts_zscore(cap, 63) * (0.5 - abs(ts_bollinger_percent(safe_div(cap, close), 63, 2.0) - 0.5)) | optimize | 0.906 | 45.5 | 0.0053 | 1.131 | 0.808 | 0.906 |
| camp-c4-r003 | 0 | Market-cap-relative size band signal: small-cap overweight within the sampled panel | -1 * ts_scale(cap, 20) | optimize | 0.905 | 52.6 | 0.0102 | 0.307 | 0.733 | 0.886 |
| 20261101-sysv1-campaign | 0 | Market-cap-relative size band signal: small-cap overweight within the sampled panel | -1 * ts_scale(cap, 20) | optimize | 0.905 | 52.6 | 0.0102 | 0.307 | 0.733 | 0.886 |
| s500-c3-r005 | 2 | 全市成交量分布凝聚度（成交额加权重心稳定性）对下月收益的预测 | safe_div(ts_mean(volume * close, 20), ts_std_dev(volume * close, 20)) * safe_div(ts_mean(close, 20), ts_std_dev(close, 20)) / cap | optimize | 0.860 | 12.2 | 0.0086 | -0.050 | -1.163 | 0.709 |
| s500-c2-r006 | 3 | Shared rather than own-news moves revert: the systematic component of a stock's recent return predicts negative continuation while the idiosyncratic component d | -ts_zscore(ts_returns(close, 21) * safe_div(cap, ts_mean(cap, 63)), 126) | optimize | 0.840 | 39.7 | 0.0124 | 0.104 | 0.150 | 0.840 |
| s500-c5-r002 | 0 | 规模溢价：相对市值水平与更长周期的收益方向 | -ts_zscore(cap, 60) | abandon | 0.836 | 33.5 | 0.0073 | 0.127 | 0.139 | 0.836 |
| s500-c7-r004 | 1 | Market-cap expansion drag: firms whose adjusted market value has outgrown its own baseline underperform | - ts_scale(safe_div(cap, ts_mean(cap, 252)), 126) | optimize | 0.831 | 21.4 | 0.0096 | 0.287 | 0.636 | 0.831 |
| camp-c3-r002 | 1 | 市值规模的长期漂移：对数市值偏离自身趋势 | -1 * ts_zscore(safe_div(ts_delta(cap, 60), ts_mean(cap, 250)), 250) | abandon | 0.822 | 22.8 | 0.0094 | 0.513 | 0.286 | 0.822 |
| 20261101-sysv1-campaign | 1 | 市值规模的长期漂移：对数市值偏离自身趋势 | -1 * ts_zscore(safe_div(ts_delta(cap, 60), ts_mean(cap, 250)), 250) | abandon | 0.822 | 22.8 | 0.0094 | 0.513 | 0.286 | 0.822 |
| s500-c6-r003 | 1 | 异常成交量后的情绪回归：量能放大的价格走势更易反转 | -ts_zscore(ts_returns(close, 20, 0), 60) * ts_bollinger_position(safe_div(volume, cap), 60, 2.0) | accept | 0.821 | 66.4 | 0.0108 | -0.024 | -0.318 | 0.821 |
| s500-c3-r005 | 0 | 全市成交量分布凝聚度（成交额加权重心稳定性）对下月收益的预测 | safe_div(safe_div(safe_div(ts_mean(volume * close, 20), ts_std_dev(volume * close, 20)), cap), 1) | optimize | 0.816 | 11.9 | 0.0062 | -0.130 | -0.879 | 0.816 |
| s500-c2-r006 | 1 | Shared rather than own-news moves revert: the systematic component of a stock's recent return predicts negative continuation while the idiosyncratic component d | -ts_mean(safe_div(ts_returns(close, 1) * cap, ts_mean(cap, 126)) - ts_mean(ts_returns(close, 1), 126), 21) | optimize | 0.799 | 38.4 | 0.0143 | 0.192 | 0.249 | 0.799 |
| s500-c2-r007 | 1 | Size-scaled downside head risk: average volume-weighted daily loss magnitude relative to market cap | safe_div(abs(ts_min(ts_returns(close, 1), 120)) * safe_div(volume, cap), ts_std_dev(ts_returns(close, 1), 120) + 1e-08) | abandon | 0.795 | 35.1 | -0.0001 | 0.578 | 1.267 | 0.777 |
| camp-c3-r001 | 0 | 小盘溢价：相对市值偏小的股票随后收益较高 | -1 * cap | abandon | 0.785 | 1.5 | 0.0006 | -0.402 | -0.544 | 0.709 |
| 20261101-sysv1-campaign | 0 | 小盘溢价：相对市值偏小的股票随后收益较高 | -1 * cap | abandon | 0.785 | 1.5 | 0.0006 | -0.402 | -0.544 | 0.709 |
| s500-c6-r003 | 0 | 异常成交量后的情绪回归：量能放大的价格走势更易反转 | -1 * ts_zscore(ts_returns(close, 20, 0), 60) * safe_div(safe_div(ts_mean(volume, 20), ts_mean(volume, 60)), safe_div(cap, ts_mean(cap, 60))) | optimize | 0.779 | 43.4 | 0.0112 | 0.024 | -0.316 | 0.779 |
| 20261101-sysv1-campaign | 1 | Volume-confirmed 12-1 style momentum in SP500 constituents | safe_div(ts_mean(close, 126), ts_mean(close, 252)) * safe_div(ts_mean(volume, 21), ts_mean(cap, 21)) * safe_div(close, open) | abandon | 0.755 | 3.9 | -0.0022 | -0.059 | 1.340 | 0.727 |
| camp-c3-r004 | 1 | Volume-confirmed 12-1 style momentum in SP500 constituents | safe_div(ts_mean(close, 126), ts_mean(close, 252)) * safe_div(ts_mean(volume, 21), ts_mean(cap, 21)) * safe_div(close, open) | abandon | 0.755 | 3.9 | -0.0022 | -0.059 | 1.340 | 0.727 |
| s500-c3-r005 | 2 | 温和上涨日期占比（上涨天数比例相对温和程度）对下月收益的预测 | safe_div(ts_mean(close, 63), ts_max(close, 63)) * safe_div(ts_mean(volume, 60), cap) | abandon | 0.755 | 2.6 | -0.0013 | 0.532 | 1.085 | 0.715 |
| s500-c1-r001 | 1 | Implied float breadth from price and capitalization as a neglect-premium signal | ts_mean(safe_div(cap, close), 20) | abandon | 0.746 | 1.7 | 0.0004 | 1.268 | 1.909 | 0.746 |
| camp-c4-r003 | 1 | Market-cap-relative size band signal: small-cap overweight within the sampled panel | -1 * ts_mean(cap, 5) | optimize | 0.724 | 0.8 | 0.0001 | -0.406 | -0.567 | 0.626 |
| 20261101-sysv1-campaign | 1 | Market-cap-relative size band signal: small-cap overweight within the sampled panel | -1 * ts_mean(cap, 5) | optimize | 0.724 | 0.8 | 0.0001 | -0.406 | -0.567 | 0.626 |
| camp-c3-r003 | 0 | Lower-cap / smaller size tilts within the S&P universe earn higher subsequent returns | ts_mean(-cap, 5) | abandon | 0.724 | 0.8 | 0.0001 | -0.406 | -0.567 | 0.626 |
| 20261101-sysv1-campaign | 0 | Lower-cap / smaller size tilts within the S&P universe earn higher subsequent returns | ts_mean(-cap, 5) | abandon | 0.724 | 0.8 | 0.0001 | -0.406 | -0.567 | 0.626 |
| s500-c7-r004 | 0 | Market-cap expansion drag: firms whose adjusted market value has outgrown its own baseline underperform | - ts_scale(ts_returns(cap, 126), 252) | abandon | 0.717 | 18.2 | 0.0041 | 0.322 | 0.442 | 0.717 |
| s500-c3-r005 | 1 | 全市成交量分布凝聚度（成交额加权重心稳定性）对下月收益的预测 | safe_div(ts_mean(volume * close, 20), ts_std_dev(volume * close, 20)) * safe_div(ts_mean(volume, 60), cap) | abandon | 0.704 | 8.3 | -0.0002 | 0.593 | 1.387 | 0.647 |
| s500-c5-r002 | 2 | 规模溢价：相对市值水平与更长周期的收益方向 | -safe_div(cap, ts_mean(cap, 60)) | abandon | 0.697 | 27.1 | 0.0092 | 0.271 | -0.040 | 0.697 |
| camp-c1-r004 | 0 | Smaller-cap tilt within the S&P universe: lower market cap names carry a size premium after controlling for liquidity | -safe_div(ts_mean(cap, 21), ts_mean(volume, 252)) | abandon | 0.693 | 0.5 | -0.0024 | 0.243 | 1.788 | 0.596 |
| 20261101-sysv1-campaign | 0 | Smaller-cap tilt within the S&P universe: lower market cap names carry a size premium after controlling for liquidity | -safe_div(ts_mean(cap, 21), ts_mean(volume, 252)) | abandon | 0.693 | 0.5 | -0.0024 | 0.243 | 1.788 | 0.596 |
| s500-c6-r004 | 1 | 小市值高注意力股票的短期估值回归 | -ts_mean(cap, 60) * ts_zscore(volume * close, 60) * safe_div(volume * close, ts_median(volume * close, 60)) | abandon | 0.684 | 8.6 | 0.0011 | 0.367 | -0.223 | 0.599 |
| s500-c1-r010 | 1 | 横截面低波动异象：近期已实现波动率越低的股票未来相对收益越高 | -1 * ts_ir(ts_returns(close, 1, 1), 60) * safe_div(cap, ts_mean(cap, 21)) | abandon | 0.680 | 24.4 | 0.0035 | 0.307 | 0.067 | 0.680 |
| s500-c1-r010 | 0 | 横截面市值分位：小市值股票的横截面收益差(规模溢价) | -1 * ts_mean(cap, 21) * (1 + 0.000000001 * safe_div(close, ts_mean(close, 21))) | abandon | 0.676 | 0.4 | -0.0002 | -0.388 | -0.639 | 0.590 |
| 20261031-systemv1_50 | 0 | 规模溢价：横截面中市值相对较低的股票在未来1个月相对跑赢 | -1 * ts_mean(cap, 21) | abandon | 0.676 | 0.4 | -0.0001 | -0.388 | -0.632 | 0.548 |
| camp-c4-r002 | 0 | Size premium within large-cap universe (smaller-half outperformance) | -ts_mean(cap, 21) | abandon | 0.676 | 0.4 | -0.0001 | -0.388 | -0.632 | 0.548 |
| camp-c2-r007 | 0 | 规模溢价：相对市值更小的成分股表现更好 | -1 * ts_mean(cap, 21) | abandon | 0.676 | 0.4 | -0.0001 | -0.388 | -0.632 | 0.548 |
| camp-c3-r001 | 1 | 小盘溢价：相对市值偏小的股票随后收益较高 | -1 * ts_mean(cap, 21) | abandon | 0.676 | 0.4 | -0.0001 | -0.388 | -0.632 | 0.548 |
| 20261101-sysv1-campaign | 0 | Size premium within large-cap universe (smaller-half outperformance) | -ts_mean(cap, 21) | abandon | 0.676 | 0.4 | -0.0001 | -0.388 | -0.632 | 0.548 |
| sysv1-h4 | 0 | 规模溢价：横截面中市值相对较低的股票在未来1个月相对跑赢 | -1 * ts_mean(cap, 21) | abandon | 0.676 | 0.4 | -0.0001 | -0.388 | -0.632 | 0.548 |
| sysv1-h2 | 0 | 市值规模溢价：横截面市值水平对中期收益的预测 | -1 * ts_mean(cap, 21) | abandon | 0.676 | 0.4 | -0.0001 | -0.388 | -0.632 | 0.548 |
| 20261101-sysv1-campaign | 1 | 小盘溢价：相对市值偏小的股票随后收益较高 | -1 * ts_mean(cap, 21) | abandon | 0.676 | 0.4 | -0.0001 | -0.388 | -0.632 | 0.548 |
| s500-c2-r005 | 1 | 横截面：小市值与相对规模的负向收益预测 | 0 - safe_div(cap, ts_mean(cap, 63)) | optimize | 0.675 | 26.5 | 0.0088 | 0.279 | -0.043 | 0.675 |
| s500-c4-r010 | 0 | 小市值/低流动性容量标的后续截面收益更高（规模—流动性补偿） | -ts_mean(cap, 20) | optimize | 0.671 | 0.4 | -0.0002 | -0.389 | -0.639 | 0.584 |
| camp-c2-r001 | 0 | 横截面市值规模溢价：小市值相对大市值的正向收益差 | -(ts_mean(cap, 20)) | abandon | 0.668 | 0.4 | -0.0002 | -0.386 | -0.632 | 0.540 |
| 20261101-sysv1-campaign | 0 | 横截面市值规模溢价：小市值相对大市值的正向收益差 | -(ts_mean(cap, 20)) | abandon | 0.668 | 0.4 | -0.0002 | -0.386 | -0.632 | 0.540 |
| s500-c2-r001 | 0 | 规模调整后的中期价格动量：12-1 月收益排名延续 | ts_returns(close, 252) - ts_returns(close, 21) - ts_zscore(cap, 252) | abandon | 0.640 | 18.4 | 0.0002 | 0.174 | 0.570 | 0.640 |
| s500-c1-r002 | 1 | 横截面高价日成交量反转：成交活跃（换手放大）的股票在随后两周内相对落后 | -1 * ts_ir(safe_div(safe_div(volume, cap), ts_mean(safe_div(volume, cap), 20)), 60) * safe_div(close, cap) | abandon | 0.638 | 1.8 | -0.0003 | 1.138 | 1.942 | 0.638 |
| s500-c6-r005 | 0 | 成交量早于价格的“异常换手”溢价：相对自身成交量中枢的抬升预示正向漂移 | safe_div(ts_mean(safe_div(volume, close), 5), ts_median(safe_div(volume, close), 60)) * safe_div(cap, cap) | abandon | 0.637 | 37.7 | 0.0018 | 0.337 | 0.717 | 0.585 |
| 20261031-systemv1_50 | 0 | 大盘股内部的规模倾斜：相对市值分位与季度收益 | -(safe_div(ts_delta(cap, 60), cap) * close) | abandon | 0.636 | 19.3 | 0.0021 | 0.569 | 0.120 | 0.619 |
| sysv1-h7 | 0 | 大盘股内部的规模倾斜：相对市值分位与季度收益 | -(safe_div(ts_delta(cap, 60), cap) * close) | abandon | 0.636 | 19.3 | 0.0021 | 0.569 | 0.120 | 0.619 |
| s500-c6-r002 | 0 | Size-graded range compression: extreme volume-scaled cap deciles mean-revert | 0 - safe_div(safe_div(cap, ts_delta(cap, 60)), safe_div(ts_mean(volume, 60), ts_delta(volume, 60) + ts_mean(volume, 60))) | abandon | 0.623 | 45.2 | -0.0002 | 0.401 | 0.090 | 0.587 |
| s500-c6-r005 | 2 | 成交量早于价格的“异常换手”溢价：相对自身成交量中枢的抬升预示正向漂移 | ts_zscore(safe_div(ts_mean(safe_div(safe_div(volume, close), cap), 20), ts_median(safe_div(safe_div(volume, close), cap), 120)), 120) | optimize | 0.622 | 13.0 | 0.0029 | 0.175 | 0.889 | 0.583 |
| s500-c5-r003 | 1 | Short-horizon reversal conditioned on turnover intensity: low-participation losers recover within two weeks | -1 * safe_div(ts_returns(close, 10), 1 + ts_zscore(safe_div(ts_mean(volume, 10), ts_mean(cap, 10)), 63)) | optimize | 0.596 | 68.3 | 0.0058 | 0.486 | 0.118 | 0.596 |
| s500-c3-r003 | 2 | Residual size within the index as a liquidity-friction premium | -1 * safe_div(ts_std_dev(cap, 252), ts_std_dev(safe_div(volume * close, cap), 252)) | abandon | 0.595 | 0.7 | -0.0017 | -0.463 | -0.566 | 0.507 |
| s500-c1-r005 | 1 | 相对换手率抬升：投机性需求后的月度负向预期 | -1 * safe_div(safe_div(ts_mean(volume, 20), ts_mean(volume, 250)), ts_mean(safe_div(cap, close), 20)) | abandon | 0.595 | 4.3 | 0.0003 | 1.163 | 2.043 | 0.595 |
| sysv1-h4 | 0 | 彩票型偏好：近期出现大幅单日上涨（右尾收益）的股票在未来1个月相对跑输 | -1 * (ts_mean(ts_returns(close, 1, 1) * ts_returns(close, 1, 1) * ts_returns(close, 1, 1), 63) / ts_mean(cap, 63)) | abandon | 0.592 | 12.3 | 0.0073 | 0.205 | -0.499 | 0.592 |
| 20261031-systemv1_50 | 0 | 彩票型偏好：近期出现大幅单日上涨（右尾收益）的股票在未来1个月相对跑输 | -1 * (ts_mean(ts_returns(close, 1, 1) * ts_returns(close, 1, 1) * ts_returns(close, 1, 1), 63) / ts_mean(cap, 63)) | abandon | 0.592 | 12.3 | 0.0073 | 0.205 | -0.499 | 0.592 |
| s500-c5-r005 | 2 | Abnormal volume surge as a turnover-driven reversal trigger | -1 * ts_zscore(volume, 20) * safe_div(cap, close * cap) | abandon | 0.592 | 17.6 | 0.0011 | 0.426 | 0.124 | 0.185 |
| s500-c2-r001 | 2 | 规模调整后的中期价格动量：12-1 月收益排名延续 | safe_div(ts_returns(close, 252), abs(ts_returns(close, 21))) * (0.25 + ts_zscore(cap, 60)) | abandon | 0.585 | 6.1 | 0.0065 | -0.239 | -0.632 | 0.405 |
| s500-c4-r004 | 0 | Recent market-cap acceleration beyond own baseline growth predicts underperformance | -1 * safe_div(ts_returns(cap, 20), ts_std_dev(ts_returns(cap, 250), 250)) * safe_div(close, close) | optimize | 0.585 | 32.6 | 0.0078 | 0.117 | -0.079 | 0.585 |
| s500-c2-r007 | 0 | Size-scaled downside head risk: average volume-weighted daily loss magnitude relative to market cap | ts_mean(abs(ts_min(ts_returns(close, 1), 1)) * safe_div(volume, cap), 120) | abandon | 0.577 | 0.7 | -0.0057 | -0.102 | 1.491 | 0.569 |
| sysv1-h5 | 0 | Volume-driven valuation expansion signals subsequent index underperformance | -1 * (ts_returns(cap, 60) - ts_returns(close, 60)) | abandon | 0.539 | 11.2 | 0.0027 | 1.091 | 0.002 | 0.539 |
| 20261031-systemv1_50 | 0 | Volume-driven valuation expansion signals subsequent index underperformance | -1 * (ts_returns(cap, 60) - ts_returns(close, 60)) | abandon | 0.539 | 11.2 | 0.0027 | 1.091 | 0.002 | 0.539 |
| s500-c1-r004 | 0 | 规模异质性：市值相对自身历史路径的抬升预示短期回报偏弱 | -1 * ts_zscore(cap, 252) | optimize | 0.533 | 15.0 | -0.0040 | 0.153 | -0.166 | 0.483 |
| s500-c3-r005 | 1 | 温和上涨日期占比（上涨天数比例相对温和程度）对下月收益的预测 | ts_ir(ts_returns(close, 1), 63) * safe_div(ts_mean(volume, 10), ts_sum(volume, 60)) * safe_div(ts_mean(volume, 60), cap) | abandon | 0.520 | 6.2 | 0.0029 | -0.232 | -0.276 | 0.520 |
| s500-c7-r005 | 2 | 横截面特质波动率溢价：高特质波动股票在未来一个月相对跑输 | -ts_std_dev(ts_returns(close, 1) - ts_returns(cap, 1), 63) | abandon | 0.518 | 6.7 | -0.0009 | -0.387 | 0.466 | 0.518 |
| s500-c6-r004 | 2 | 小市值高注意力股票的短期估值回归 | -safe_div(1, ts_mean(cap, 60)) * ts_zscore(volume * close, 60) | abandon | 0.511 | 11.4 | -0.0009 | 0.024 | -0.552 | 0.156 |
| s500-c6-r001 | 0 | Rising implied share count (net issuance) predicts lower future returns | safe_div(ts_returns(close, 63), ts_returns(cap, 63)) * safe_div(ts_mean(volume, 5), ts_mean(volume, 63)) | abandon | 0.509 | 48.6 | 0.0016 | -0.105 | 1.227 | 0.321 |
| s500-c4-r005 | 0 | 日内高低价区间波动率（Parkinson 型）：高波动股票未来一个月跑输 | -ts_mean(safe_div(high - low, close), 60) * safe_div(cap, ts_mean(cap, 120)) | optimize | 0.501 | 8.7 | 0.0135 | -0.011 | -1.253 | 0.501 |
| s500-c2-r007 | 2 | Alpha decay between an active volume-to-price-mean pricing block and its own earlier pricing block | -1 * ts_delta(ts_mean(ts_returns(close, 1) * safe_div(volume, cap), 60), 60) | abandon | 0.499 | 5.6 | 0.0036 | 0.192 | 1.076 | 0.443 |
| s500-c2-r007 | 2 | Size-scaled downside head risk: average volume-weighted daily loss magnitude relative to market cap | -1 * ts_mean(ts_returns(close, 1) * safe_div(volume, cap), 60) | abandon | 0.494 | 19.0 | 0.0015 | 0.427 | 0.060 | 0.430 |
| s500-c4-r003 | 0 | Turnover-adjusted illiquidity premium (traded value relative to market cap) | ts_median(safe_div(cap, volume), 60) | abandon | 0.490 | 31.7 | 0.0006 | -0.756 | 0.168 | -0.188 |
| camp-c2-r003 | 1 | 换手率水平与稳定性（持股结构投机度） | 0 - safe_div(ts_mean(safe_div(safe_div(volume * close, close), cap), 63), ts_std_dev(safe_div(safe_div(volume * close, close), cap), 63)) | abandon | 0.484 | 8.2 | -0.0021 | -0.874 | 0.829 | 0.277 |
| 20261101-sysv1-campaign | 1 | 换手率水平与稳定性（持股结构投机度） | 0 - safe_div(ts_mean(safe_div(safe_div(volume * close, close), cap), 63), ts_std_dev(safe_div(safe_div(volume * close, close), cap), 63)) | abandon | 0.484 | 8.2 | -0.0021 | -0.874 | 0.829 | 0.277 |
| s500-c6-r002 | 1 | Size-graded range compression: extreme volume-scaled cap deciles mean-revert | 0 - safe_div(ts_delta(cap, 60) / ts_mean(cap, 60), ts_delta(volume, 60) / ts_mean(volume, 60)) | abandon | 0.471 | 96.9 | 0.0017 | -0.635 | -0.532 | 0.471 |
| s500-c6-r004 | 0 | 小市值高注意力股票的短期估值回归 | (-safe_div(cap, ts_median(cap, 60))) * ts_zscore(volume * close, 60) | abandon | 0.470 | 125.8 | -0.0031 | -0.223 | -0.508 | 0.470 |
| s500-c6-r005 | 2 | 横截面日内区间压缩后波动回升：低区间股相对高区间股的超额收益 | -1 * safe_div(ts_mean(safe_div(high - low, close), 60), ts_std_dev(safe_div(high - low, close), 60)) * safe_div(cap, cap) | abandon | 0.468 | 5.0 | 0.0014 | -0.984 | 0.617 | 0.216 |
| s500-c1-r005 | 2 | 相对换手率抬升：投机性需求后的月度负向预期 | -1 * safe_div(safe_div(ts_mean(safe_div(volume, cap), 20), ts_mean(safe_div(volume, cap), 250)), safe_div(cap, close)) | abandon | 0.442 | 4.3 | 0.0011 | 0.998 | 2.004 | 0.442 |
| s500-c6-r001 | 2 | High-turnover / capital-intensity trend confirmation (money-flow confirmation of price trend) | ts_mean(safe_div(volume * close, cap), 21) * (1 + ts_returns(close, 21)) | abandon | 0.436 | 9.6 | 0.0002 | 1.167 | 0.151 | -0.201 |
| camp-c2-r003 | 1 | 隔夜与日间收益分歧的短期修正 | 0 - ts_mean(safe_div(safe_div(open, cap) - safe_div(ts_delta(close, 1), cap), safe_div(ts_delta(close, 1), cap)), 21) | abandon | 0.435 | 26.5 | 0.0012 | 0.033 | 0.655 | 0.435 |
| 20261101-sysv1-campaign | 1 | 隔夜与日间收益分歧的短期修正 | 0 - ts_mean(safe_div(safe_div(open, cap) - safe_div(ts_delta(close, 1), cap), safe_div(ts_delta(close, 1), cap)), 21) | abandon | 0.435 | 26.5 | 0.0012 | 0.033 | 0.655 | 0.435 |
| 20261101-sysv1-campaign | 0 | Market-state-conditioned relative strength: high market-sensitivity names with weak recent relative return underperform | -1 * safe_div(ts_sum(ts_returns(close, 1, 1), 63), cap) * ts_std_dev(ts_returns(close, 1, 1), 252) | abandon | 0.429 | 21.1 | 0.0010 | -0.168 | 0.069 | 0.276 |
| camp-c1-r005 | 0 | Market-state-conditioned relative strength: high market-sensitivity names with weak recent relative return underperform | -1 * safe_div(ts_sum(ts_returns(close, 1, 1), 63), cap) * ts_std_dev(ts_returns(close, 1, 1), 252) | abandon | 0.429 | 21.1 | 0.0010 | -0.168 | 0.069 | 0.276 |
| camp-c1-r005 | 1 | Market-state-conditioned relative strength: high market-sensitivity names with weak recent relative return underperform | -1 * ts_sum(ts_returns(close, 1, 1), 63) * safe_div(ts_std_dev(ts_returns(close, 1, 1), 252), cap) | abandon | 0.429 | 21.1 | 0.0010 | -0.168 | 0.069 | 0.276 |
| 20261101-sysv1-campaign | 1 | Market-state-conditioned relative strength: high market-sensitivity names with weak recent relative return underperform | -1 * ts_sum(ts_returns(close, 1, 1), 63) * safe_div(ts_std_dev(ts_returns(close, 1, 1), 252), cap) | abandon | 0.429 | 21.1 | 0.0010 | -0.168 | 0.069 | 0.276 |
_showing top 100 of 337 backtests by IS Sharpe; the full history is in `cap.json`_

## Summary

- backtests: 337, median IS Sharpe 0.204, p90 0.755
- best IS Sharpe 1.443: `-1 * safe_div(ts_max_diff(cap, 126), ts_max(cap, 126)) * safe_div(close, ts_max(close, 126))`
- share of expressions with OOS Sharpe > 0: 55.9% (n=333)
