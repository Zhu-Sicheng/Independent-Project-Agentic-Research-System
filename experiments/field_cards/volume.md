# Field card: `volume`

_updated 2026-11-22 17:49:00_

- in current panel vocabulary: **yes**

## EDA evidence

| source_field | dataset_id | semantic_role | factor_usage | unit | missing_fraction | blocking_reasons |
|---|---|---|---|---|---|---|
| Adj_Volume | ds_86999418bce1 | volume | candidate_requires_confirmation | - | 0 | point_in_time_not_verified;earliest_availability_unknown;unit_unknown;not_approved_in_reviewed_config;full_selected_dataset_not_successfully_profiled |
| DlyVol | ds_bd2eab70d3b9 | volume | candidate_requires_confirmation | - | 0 | point_in_time_not_verified;earliest_availability_unknown;unit_unknown;not_approved_in_reviewed_config |

## Backtest evidence (607)

| run_id | round | hypothesis | expression | decision | is_sharpe | is_turnover | is_rank_ic | oos_sharpe | holdout_sharpe | subuniverse_sharpe |
|---|---|---|---|---|---|---|---|---|---|---|
| s500-c4-r001 | 0 | 异常成交量后的短期折价：资金流冲击回补 | -1 * safe_div(volume, ts_mean(volume, 20)) * ts_returns(close, 1) | optimize | 1.425 | 94.6 | 0.0156 | 0.913 | 0.638 | 1.425 |
| s500-c1-r004 | 1 | 量价背离：成交量相对基线抬升而价格盘中收在区间下沿，预示走弱 | -1 * ts_mean(safe_div(volume, ts_mean(volume, 60)) * (safe_div(close - low, high - low) - 0.5), 10) | optimize | 1.413 | 47.6 | 0.0137 | -0.061 | -0.181 | 1.413 |
| s500-c2-r005 | 0 | ETF 高量下跌的抛压吸收：放量下跌后短期反弹 | safe_div(volume, ts_mean(volume, 20)) * (0 - ts_zscore(ts_returns(close, 1, 1), 60)) | abandon | 1.390 | 93.1 | 0.0158 | 0.839 | 0.652 | 1.390 |
| s500-c3-r008 | 0 | Short-horizon overreaction in illiquid names reverses more strongly | -1 * safe_div(ts_returns(close, 5), ts_mean(safe_div(volume, cap), 20)) | optimize | 1.300 | 47.0 | 0.0120 | 0.287 | 0.866 | 1.300 |
| s500-c2-r005 | 1 | ETF 高量下跌的抛压吸收：放量下跌后短期反弹 | 0 - safe_div(ts_mean(volume, 5), ts_mean(volume, 63)) * ts_zscore(ts_returns(close, 1, 1), 20) / ts_std_dev(ts_returns(close, 1, 1), 60) | abandon | 1.293 | 92.3 | 0.0135 | 0.887 | 0.716 | 1.293 |
| s500-c5-r005 | 3 | Compression-breakout: volatility contraction preceding directional expansion | safe_div(ts_std_dev(close, 20), ts_std_dev(close, 60)) * safe_div(close - low, high - low) * ts_zscore(volume, 20) | optimize | 1.285 | 126.9 | 0.0090 | 0.385 | 1.652 | 1.053 |
| s500-c2-r005 | 2 | ETF 高量下跌的抛压吸收：放量下跌后短期反弹 | 0 - safe_div(ts_mean(volume, 5), ts_mean(volume, 60)) * ts_zscore(ts_returns(close, 1, 1), 20) | abandon | 1.284 | 92.4 | 0.0135 | 0.884 | 0.715 | 1.284 |
| s500-c7-r006 | 2 | 量价背离：放量下跌后的短期反转不足 | -1 * ts_zscore((ts_returns(close, 1) - abs(ts_returns(close, 1))) * safe_div(volume, ts_mean(volume, 63)), 21) | abandon | 1.281 | 44.7 | 0.0103 | 0.158 | 0.627 | 1.281 |
| s500-c3-r001 | 1 | Short-horizon reversal under abnormal volume | -1 * ts_returns(close, 5) * ts_std_dev(ts_zscore(volume, 60), 5) | optimize | 1.280 | 85.1 | 0.0117 | 0.274 | 0.745 | 1.280 |
| s500-c4-r003 | 0 | Volume-confirmed price pressure: moves on abnormal volume reverse harder than quiet moves | 0 - (ts_returns(close, 5) * safe_div(ts_mean(volume, 5), ts_mean(volume, 60))) | optimize | 1.277 | 85.2 | 0.0117 | 0.257 | 0.744 | 1.277 |
| s500-c3-r002 | 2 | 急涨后放量创区间新高的透支反转 | 0 - ts_returns(close, 5) * safe_div(ts_mean(volume, 5), ts_mean(volume, 60)) | optimize | 1.277 | 85.2 | 0.0117 | 0.257 | 0.744 | 1.277 |
| s500-c2-r008 | 1 | Cross-sectional abnormal-volume price shock reversal | -1 * ts_returns(close, 5) * ts_ir(volume, 20) | optimize | 1.242 | 52.3 | 0.0113 | 0.094 | 0.755 | 1.242 |
| s500-c2-r008 | 2 | Cross-sectional abnormal-volume price shock reversal | -1 * ts_returns(close, 5) * safe_div(ts_mean(volume, 5), ts_mean(volume, 20)) | optimize | 1.242 | 52.3 | 0.0113 | 0.094 | 0.755 | 1.242 |
| s500-c4-r001 | 1 | 异常成交量后的短期折价：资金流冲击回补 | safe_div(volume, ts_mean(volume, 20)) * -1 * ts_returns(close, 5) | abandon | 1.242 | 52.3 | 0.0113 | 0.094 | 0.755 | 1.242 |
| s500-c2-r002 | 2 | Short-horizon overreaction: multi-day return reversal after volume-stretched days | -ts_returns(close, 5) * ts_extreme_ratio(volume, 20) * safe_div(high - low, close) | optimize | 1.242 | 52.3 | 0.0113 | 0.094 | 0.755 | 1.242 |
| s500-c2-r002 | 0 | Short-horizon overreaction: multi-day return reversal after volume-stretched days | -(ts_returns(close, 5) * ts_extreme_ratio(volume, 20) * safe_div(high - low, ts_std_dev(ts_returns(close, 1), 20))) | abandon | 1.241 | 52.3 | 0.0113 | 0.093 | 0.758 | 1.241 |
| s500-c2-r002 | 1 | Short-horizon overreaction: multi-day return reversal after volume-stretched days | -(ts_returns(close, 5) * ts_extreme_ratio(volume, 20)) * safe_div(high - low, ts_std_dev(ts_returns(close, 1), 20)) | optimize | 1.241 | 52.3 | 0.0113 | 0.093 | 0.758 | 1.241 |
| s500-c7-r002 | 1 | Attention-Driven Volume Surge with Recent Price Strength as a Short-Horizon Reversal | -1 * safe_div(safe_div(volume, ts_mean(volume, 20)) * safe_div(ts_returns(close, 5), ts_std_dev(ts_returns(close, 5), 20)), ts_std_dev(volume, 20)) | optimize | 1.232 | 85.6 | 0.0114 | 0.278 | 0.720 | 1.232 |
| s500-c3-r003 | 0 | Residual size within the index as a liquidity-friction premium | -1 * safe_div(safe_div(ts_mean(volume, 21) * ts_mean(close, 21), ts_mean(cap, 21)), ts_mean(safe_div(volume, cap), 21)) | abandon | 1.221 | 0.9 | 0.0042 | 0.774 | 0.622 | 1.221 |
| s500-c4-r003 | 0 | Short-horizon overreaction reversal on elevated-volume extremes | 0 - ts_zscore(ts_returns(close, 5), 60) * ts_mean(safe_div(volume, ts_mean(volume, 20)), 5) | optimize | 1.210 | 51.4 | 0.0120 | -0.245 | 0.677 | 1.210 |
| s500-c1-r001 | 1 | Index overextension reverses only in stressed-volatility states | -ts_bollinger_position(close, 20, 2.0) * ts_std_dev(returns, 20) * ts_range(high, 20) * ts_range(low, 20) * safe_div(volume, ts_mean(volume, 20)) | abandon | 1.204 | 38.4 | 0.0167 | 0.687 | -0.256 | 1.204 |
| s500-c5-r003 | 0 | Short-horizon reversal conditioned on turnover intensity: low-participation losers recover within two weeks | -1 * safe_div(ts_returns(close, 10), safe_div(ts_mean(volume, 10), ts_mean(cap, 10))) | optimize | 1.169 | 50.2 | 0.0102 | 0.425 | 0.157 | 1.083 |
| s500-c4-r003 | 1 | Volume-confirmed price pressure: moves on abnormal volume reverse harder than quiet moves | 0 - (ts_ir(ts_returns(close, 1), 10) * safe_div(ts_mean(volume, 10), ts_mean(volume, 60))) | abandon | 1.165 | 57.8 | 0.0114 | 0.191 | 0.432 | 1.165 |
| s500-c2-r007 | 2 | 放量下跌后的短期反应不足：量价确认型反转 | ts_zscore((-1.0) * ts_returns(close, 5) * safe_div(ts_mean(volume, 5), ts_mean(volume, 60)), 120) | optimize | 1.163 | 47.7 | 0.0119 | -0.037 | 0.652 | 1.163 |
| s500-c6-r003 | 0 | 短期反转：极端收益后的过度反应修正 | -(ts_sum(ts_returns(close, 1, 0), 5)) * safe_div(ts_mean(volume, 20), cap) | abandon | 1.134 | 85.8 | 0.0114 | 0.191 | 0.675 | 1.134 |
| s500-c6-r003 | 1 | 短期反转：极端收益后的过度反应修正 | -ts_sum(ts_returns(close, 1, 0), 5) * ts_bollinger_position(safe_div(ts_mean(volume, 20), cap), 60, 2.0) | abandon | 1.075 | 84.4 | 0.0105 | 0.206 | 0.682 | 1.075 |
| s500-c5-r002 | 2 | 短期相对弱势股的超跌反弹（强制卖压回补） | -ts_zscore(ts_returns(close, 10), 60) * safe_div(ts_median(volume, 20), ts_mean(volume, 10)) | accept | 1.074 | 59.0 | 0.0130 | 0.021 | 0.293 | 1.074 |
| s500-c1-r010 | 1 | 日内区间位置与成交量共振的短期反弹：放量收在区间下沿的股票未来数周相对收益更高 | -1 * ts_mean(safe_div(close - low, high - low) * safe_div(volume, ts_mean(volume, 21)), 10) | accept | 1.053 | 40.9 | 0.0085 | 0.171 | -0.621 | 1.053 |
| s500-c1-r001 | 1 | Short-horizon close-strength reversal conditioned on elevated turnover | -ts_bollinger_position(safe_div(close - ts_min(low, 20), ts_max(high, 20) - ts_min(low, 20)), 20, 2.0) + ts_zscore(volume, 60) | optimize | 1.044 | 50.5 | 0.0059 | 0.247 | 1.413 | 0.971 |
| s500-c4-r003 | 1 | Short-horizon overreaction reversal on elevated-volume extremes | 0 - ts_zscore(ts_returns(close, 5), 20) * ts_mean(safe_div(volume, ts_mean(volume, 60)), 5) | optimize | 1.029 | 52.2 | 0.0086 | -0.119 | 0.869 | 1.029 |
| s500-c5-r002 | 0 | 短期相对弱势股的超跌反弹（强制卖压回补） | -(ts_returns(close, 10) * safe_div(ts_median(volume, 20), ts_mean(volume, 10))) | optimize | 0.989 | 58.5 | 0.0145 | 0.349 | 0.099 | 0.989 |
| s500-c5-r002 | 1 | 短期相对弱势股的超跌反弹（强制卖压回补） | -(ts_returns(close, 10) * safe_div(ts_mean(volume, 20), ts_mean(volume, 10))) | optimize | 0.973 | 62.3 | 0.0076 | 0.501 | 0.548 | 0.969 |
| camp-c4-r001 | 0 | Cross-sectional volume-shock amplification of short-horizon reversal | -1 * ts_returns(close, 3) * safe_div(volume, ts_mean(volume, 20)) | optimize | 0.957 | 95.2 | 0.0171 | 0.356 | 0.339 | 0.957 |
| camp-c4-r001 | 1 | Cross-sectional volume-shock amplification of short-horizon reversal | -1 * safe_div(ts_returns(close, 3), safe_div(ts_mean(volume, 20), volume)) | optimize | 0.957 | 95.2 | 0.0171 | 0.356 | 0.339 | 0.957 |
| 20261101-sysv1-campaign | 1 | Cross-sectional volume-shock amplification of short-horizon reversal | -1 * safe_div(ts_returns(close, 3), safe_div(ts_mean(volume, 20), volume)) | optimize | 0.957 | 95.2 | 0.0171 | 0.356 | 0.339 | 0.957 |
| 20261101-sysv1-campaign | 0 | Cross-sectional volume-shock amplification of short-horizon reversal | -1 * ts_returns(close, 3) * safe_div(volume, ts_mean(volume, 20)) | optimize | 0.957 | 95.2 | 0.0171 | 0.356 | 0.339 | 0.957 |
| 20261101-sysv1-campaign | 0 | Short-horizon reversal amplified by elevated recent turnover | -1 * ts_returns(close, 5) * safe_div(ts_mean(volume, 5), ts_mean(volume, 60)) | optimize | 0.951 | 70.2 | 0.0153 | 0.077 | 0.437 | 0.951 |
| sysv1-h6 | 0 | 放量急跌后的流动性冲击回补：高冲击强度股票短期反弹 | -1 * ts_returns(close, 5) * safe_div(ts_mean(volume, 5), ts_mean(volume, 60)) | optimize | 0.951 | 70.2 | 0.0153 | 0.077 | 0.437 | 0.951 |
| camp-c1-r003 | 0 | Short-horizon reversal amplified by elevated recent turnover | -1 * ts_returns(close, 5) * safe_div(ts_mean(volume, 5), ts_mean(volume, 60)) | optimize | 0.951 | 70.2 | 0.0153 | 0.077 | 0.437 | 0.951 |
| 20261031-systemv1_50 | 0 | 放量急跌后的流动性冲击回补：高冲击强度股票短期反弹 | -1 * ts_returns(close, 5) * safe_div(ts_mean(volume, 5), ts_mean(volume, 60)) | optimize | 0.951 | 70.2 | 0.0153 | 0.077 | 0.437 | 0.951 |
| 20261031-systemv1_50 | 0 | 相对成交量的短期脉冲式均值回归（噪声交易者过度反应） | -( -(safe_div(ts_mean(volume, 5), ts_mean(volume, 60))) * -(ts_delta(close, 5) / close) ) | optimize | 0.947 | 70.2 | 0.0152 | 0.078 | 0.442 | 0.947 |
| sysv1-h7 | 0 | 相对成交量的短期脉冲式均值回归（噪声交易者过度反应） | -( -(safe_div(ts_mean(volume, 5), ts_mean(volume, 60))) * -(ts_delta(close, 5) / close) ) | optimize | 0.947 | 70.2 | 0.0152 | 0.078 | 0.442 | 0.947 |
| s500-c3-r005 | 1 | 放量滞涨（量增价不动）对下月收益的负向预测 | -ts_mean(ts_returns(close, 1), 10) * safe_div(ts_mean(volume, 10), ts_sum(volume, 60)) * safe_div(ts_mean(volume, 60), cap) | abandon | 0.946 | 35.4 | 0.0085 | 0.244 | 0.319 | 0.946 |
| s500-c1-r009 | 2 | 成交量相对自身基线的异常放大与短期反转 | -ts_mean(safe_div(volume, ts_median(volume, 40)), 5) * (1 + ts_zscore(safe_div(close, ts_mean(close, 5)), 20)) | optimize | 0.944 | 56.2 | 0.0099 | 0.018 | 0.642 | 0.944 |
| s500-c7-r003 | 0 | 异常成交量伴随的价格漂移：成交量相对基线的异常放大预测后续收益延续 | ts_zscore(volume, 20) * ts_returns(close, 1, 0) | optimize | 0.918 | 143.3 | 0.0047 | -0.257 | -0.208 | 0.733 |
| s500-c7-r003 | 2 | 成交量加权价格位置的波动率收敛：高振幅且放量股票未来震荡收益更低 | -1 * ts_ir(ts_returns(close, 1, 0), 20) * ts_mean(safe_div(volume, ts_mean(volume, 20)), 20) | optimize | 0.917 | 40.7 | 0.0095 | 0.073 | 0.010 | 0.917 |
| s500-c3-r008 | 2 | Short-horizon overreaction in illiquid names reverses more strongly | -1 * (ts_returns(close, 5) / (1 + abs(ts_returns(close, 5)))) * (2 / (1 + ts_zscore(safe_div(volume, cap), 20))) | optimize | 0.908 | 64.0 | 0.0073 | -0.073 | 0.883 | 0.908 |
| s500-c1-r003 | 1 | Volume-confirmed exhaustion of breakout momentum | -1 * ts_zscore(ts_returns(close, 21), 63) * ts_zscore(volume, 5) | optimize | 0.906 | 88.7 | 0.0052 | 0.149 | 0.434 | 0.631 |
| s500-c1-r004 | 0 | 量价背离：成交量相对基线抬升而价格盘中收在区间下沿，预示走弱 | -1 * ts_mean(safe_div(volume, ts_mean(volume, 60)) * safe_div(close - low, high - low), 10) | abandon | 0.901 | 37.1 | 0.0079 | 0.148 | -0.458 | 0.901 |
| s500-c3-r005 | 2 | 全市成交量分布凝聚度（成交额加权重心稳定性）对下月收益的预测 | safe_div(ts_mean(volume * close, 20), ts_std_dev(volume * close, 20)) * safe_div(ts_mean(close, 20), ts_std_dev(close, 20)) / cap | optimize | 0.860 | 12.2 | 0.0086 | -0.050 | -1.163 | 0.709 |
| s500-c1-r009 | 2 | 大盘指数成交量相对基线的异常放量与随后短期收益反转 | -(ts_zscore(volume, 20) - ts_zscore(safe_div(volume, close), 20)) | abandon | 0.860 | 76.9 | 0.0113 | 0.213 | 0.503 | 0.860 |
| s500-c1-r009 | 2 | 成交量相对自身基线的异常放大与短期反转 | -(ts_zscore(volume, 40) - ts_zscore(safe_div(volume, close), 40)) | abandon | 0.843 | 64.4 | 0.0093 | -0.110 | 0.186 | 0.843 |
| s500-c1-r003 | 2 | Volume-confirmed exhaustion of breakout momentum | -1 * safe_div(ts_returns(close, 21), ts_std_dev(ts_returns(close, 1), 63)) * safe_div(volume, ts_mean(volume, 63)) | optimize | 0.834 | 63.6 | 0.0087 | 0.063 | 0.261 | 0.834 |
| s500-c7-r003 | 2 | 异常成交量伴随的价格漂移：成交量相对基线的异常放大预测后续收益延续 | ts_zscore(volume, 60) * ts_returns(close, 1, 0) | optimize | 0.833 | 196.4 | 0.0046 | 0.133 | 0.074 | 0.833 |
| s500-c6-r003 | 1 | 异常成交量后的情绪回归：量能放大的价格走势更易反转 | -ts_zscore(ts_returns(close, 20, 0), 60) * ts_bollinger_position(safe_div(volume, cap), 60, 2.0) | accept | 0.821 | 66.4 | 0.0108 | -0.024 | -0.318 | 0.821 |
| s500-c3-r005 | 0 | 全市成交量分布凝聚度（成交额加权重心稳定性）对下月收益的预测 | safe_div(safe_div(safe_div(ts_mean(volume * close, 20), ts_std_dev(volume * close, 20)), cap), 1) | optimize | 0.816 | 11.9 | 0.0062 | -0.130 | -0.879 | 0.816 |
| s500-c5-r006 | 2 | 隔夜跳空的放量累积与短期回补 | 0 - ts_sum(safe_div(ts_delta(open, 1), close) * safe_div(volume, ts_mean(volume, 60)), 10) | abandon | 0.808 | 32.8 | 0.0050 | 0.246 | 0.314 | 0.792 |
| s500-c5-r006 | 1 | 隔夜跳空的放量累积与短期回补 | 0 - ts_sum(safe_div(ts_delta(open, 1), close) * safe_div(ts_mean(volume, 5), ts_mean(volume, 20)), 10) | optimize | 0.796 | 63.4 | 0.0062 | 0.113 | 0.262 | 0.796 |
| s500-c2-r007 | 1 | Size-scaled downside head risk: average volume-weighted daily loss magnitude relative to market cap | safe_div(abs(ts_min(ts_returns(close, 1), 120)) * safe_div(volume, cap), ts_std_dev(ts_returns(close, 1), 120) + 1e-08) | abandon | 0.795 | 35.1 | -0.0001 | 0.578 | 1.267 | 0.777 |
| s500-c6-r003 | 0 | 异常成交量后的情绪回归：量能放大的价格走势更易反转 | -1 * ts_zscore(ts_returns(close, 20, 0), 60) * safe_div(safe_div(ts_mean(volume, 20), ts_mean(volume, 60)), safe_div(cap, ts_mean(cap, 60))) | optimize | 0.779 | 43.4 | 0.0112 | 0.024 | -0.316 | 0.779 |
| s500-c5-r006 | 0 | 隔夜跳空的放量累积与短期回补 | 0 - ts_sum((safe_div(ts_delta(open, 1), close)) * safe_div(volume, ts_mean(volume, 20)), 10) | optimize | 0.761 | 55.6 | 0.0050 | 0.312 | 0.485 | 0.744 |
| 20261101-sysv1-campaign | 1 | Volume-confirmed 12-1 style momentum in SP500 constituents | safe_div(ts_mean(close, 126), ts_mean(close, 252)) * safe_div(ts_mean(volume, 21), ts_mean(cap, 21)) * safe_div(close, open) | abandon | 0.755 | 3.9 | -0.0022 | -0.059 | 1.340 | 0.727 |
| camp-c3-r004 | 1 | Volume-confirmed 12-1 style momentum in SP500 constituents | safe_div(ts_mean(close, 126), ts_mean(close, 252)) * safe_div(ts_mean(volume, 21), ts_mean(cap, 21)) * safe_div(close, open) | abandon | 0.755 | 3.9 | -0.0022 | -0.059 | 1.340 | 0.727 |
| s500-c3-r005 | 2 | 温和上涨日期占比（上涨天数比例相对温和程度）对下月收益的预测 | safe_div(ts_mean(close, 63), ts_max(close, 63)) * safe_div(ts_mean(volume, 60), cap) | abandon | 0.755 | 2.6 | -0.0013 | 0.532 | 1.085 | 0.715 |
| s500-c1-r009 | 1 | 成交量相对自身基线的异常放大与短期反转 | -ts_mean(safe_div(volume, ts_median(volume, 40)), 3) * (1 + ts_zscore(close, 40)) | optimize | 0.752 | 49.5 | 0.0063 | 0.244 | 0.166 | 0.752 |
| s500-c1-r001 | 5 | Index overextension reverses only in stressed-volatility states | -ts_bollinger_position(close, 20, 2.0) * safe_div(ts_std_dev(returns, 20) * safe_div(ts_range(high, 20), ts_range(low, 20)) * volume, ts_mean(volume, 60)) | optimize | 0.740 | 31.0 | 0.0131 | -0.009 | -0.521 | 0.740 |
| s500-c1-r009 | 1 | 大盘指数成交量相对基线的异常放量与随后短期收益反转 | -(safe_div(ts_mean(volume, 5), ts_mean(volume, 20)) * (1 + ts_zscore(close, 60))) | abandon | 0.740 | 38.5 | 0.0061 | 0.000 | 0.050 | 0.740 |
| s500-c1-r001 | 3 | Short-horizon close-strength reversal conditioned on elevated turnover | -ts_bollinger_position(safe_div(close - ts_min(low, 60), ts_max(high, 60) - ts_min(low, 60)), 20, 2.0) * safe_div(volume, ts_mean(volume, 60)) | abandon | 0.727 | 43.7 | 0.0059 | -0.069 | 0.194 | 0.727 |
| s500-c5-r007 | 1 | 量能萎缩下的趋势延续：单位成交量支撑的价格漂移 | safe_div(ts_mean(ts_returns(close, 1, 1), 60), ts_std_dev(ts_returns(close, 1, 1), 60)) * -1 * safe_div(ts_mean(volume, 5), ts_mean(volume, 60)) | optimize | 0.726 | 28.2 | 0.0039 | 0.276 | 0.075 | 0.726 |
| s500-c1-r001 | 5 | Short-horizon close-strength reversal conditioned on elevated turnover | -safe_div(close - ts_min(low, 60), ts_max(high, 60) - ts_min(low, 60)) * safe_div(ts_mean(volume, 5), ts_mean(volume, 60)) | abandon | 0.722 | 38.8 | 0.0058 | 0.143 | 0.236 | 0.722 |
| s500-c1-r001 | 4 | Index overextension reverses only in stressed-volatility states | -ts_bollinger_position(close, 20, 2.0) * safe_div(ts_std_dev(returns, 20) * ts_range(high, 20), ts_range(low, 20) * ts_mean(volume, 20)) * volume | optimize | 0.722 | 31.8 | 0.0131 | 0.016 | -0.629 | 0.722 |
| s500-c3-r005 | 1 | 全市成交量分布凝聚度（成交额加权重心稳定性）对下月收益的预测 | safe_div(ts_mean(volume * close, 20), ts_std_dev(volume * close, 20)) * safe_div(ts_mean(volume, 60), cap) | abandon | 0.704 | 8.3 | -0.0002 | 0.593 | 1.387 | 0.647 |
| s500-c4-r004 | 2 | Volatile breaks below a long-run index reference level precede further weakness | -1 * safe_div(close - ts_ema(close, 120), close * ts_std_dev(returns, 20)) * (1 + ts_zscore(ts_mean(volume, 20), 120)) | optimize | 0.701 | 29.3 | 0.0022 | 0.109 | 0.247 | 0.701 |
| 20261101-sysv1-campaign | 0 | Smaller-cap tilt within the S&P universe: lower market cap names carry a size premium after controlling for liquidity | -safe_div(ts_mean(cap, 21), ts_mean(volume, 252)) | abandon | 0.693 | 0.5 | -0.0024 | 0.243 | 1.788 | 0.596 |
| camp-c1-r004 | 0 | Smaller-cap tilt within the S&P universe: lower market cap names carry a size premium after controlling for liquidity | -safe_div(ts_mean(cap, 21), ts_mean(volume, 252)) | abandon | 0.693 | 0.5 | -0.0024 | 0.243 | 1.788 | 0.596 |
| s500-c6-r004 | 1 | 小市值高注意力股票的短期估值回归 | -ts_mean(cap, 60) * ts_zscore(volume * close, 60) * safe_div(volume * close, ts_median(volume * close, 60)) | abandon | 0.684 | 8.6 | 0.0011 | 0.367 | -0.223 | 0.599 |
| s500-c5-r005 | 0 | Compression-breakout: volatility contraction preceding directional expansion | safe_div(ts_std_dev(close, 20), ts_std_dev(close, 60)) * safe_div(close - ts_min(low, 20), ts_range(high, 20)) * ts_zscore(volume, 60) | abandon | 0.674 | 57.7 | 0.0030 | 0.469 | 1.348 | 0.583 |
| s500-c4-r004 | 1 | Dollar-volume illiquidity premium: names with high price impact per traded dollar underperform after liquidity shocks | safe_div(ts_mean(safe_div(abs(ts_returns(close, 1)), close * volume), 20), ts_median(safe_div(abs(ts_returns(close, 1)), close * volume), 20)) | abandon | 0.665 | 44.5 | 0.0027 | 0.272 | 0.231 | 0.504 |
| s500-c5-r002 | 0 | 收益方差与成交量方差的错配：关注度驱动的过反应修正 | -safe_div(ts_std_dev(ts_returns(close, 1), 21), ts_std_dev(ts_delta(volume, 1), 21)) | abandon | 0.658 | 10.2 | 0.0002 | 0.849 | 1.295 | 0.658 |
| s500-c5-r007 | 0 | 量能萎缩下的趋势延续：单位成交量支撑的价格漂移 | safe_div(ts_returns(close, 60, 1), ts_std_dev(ts_returns(close, 1, 1), 60)) * -1 * ts_zscore(ts_mean(volume, 5), 250) | optimize | 0.655 | 46.9 | 0.0052 | -0.121 | -0.518 | 0.655 |
| s500-c1-r003 | 0 | 成交额（金额流动性）的低水平与压缩：流动性风险溢价的横截面候选 | -(ts_mean(close * volume, 120) + (ts_mean(close * volume, 20) - ts_mean(close * volume, 120))) | abandon | 0.654 | 3.5 | 0.0056 | -0.203 | -1.265 | 0.447 |
| s500-c3-r002 | 1 | 急涨后放量创区间新高的透支反转 | 0 - safe_div(ts_returns(close, 20), ts_mean(volume, 60)) * ts_mean(volume, 5) | optimize | 0.651 | 36.2 | 0.0104 | 0.129 | -0.002 | 0.651 |
| s500-c1-r003 | 1 | 成交额（金额流动性）的低水平与压缩：流动性风险溢价的横截面候选 | -ts_median(close * volume, 60) | abandon | 0.651 | 1.6 | 0.0055 | -0.217 | -1.235 | 0.440 |
| s500-c1-r002 | 1 | 横截面高价日成交量反转：成交活跃（换手放大）的股票在随后两周内相对落后 | -1 * ts_ir(safe_div(safe_div(volume, cap), ts_mean(safe_div(volume, cap), 20)), 60) * safe_div(close, cap) | abandon | 0.638 | 1.8 | -0.0003 | 1.138 | 1.942 | 0.638 |
| s500-c1-r001 | 0 | Short-horizon close-strength reversal conditioned on elevated turnover | -safe_div(close - ts_min(low, 20), ts_max(high, 20) - ts_min(low, 20)) * (1.0 + ts_zscore(volume, 60)) | abandon | 0.637 | 116.1 | 0.0027 | 0.114 | 0.050 | 0.637 |
| s500-c6-r005 | 0 | 成交量早于价格的“异常换手”溢价：相对自身成交量中枢的抬升预示正向漂移 | safe_div(ts_mean(safe_div(volume, close), 5), ts_median(safe_div(volume, close), 60)) * safe_div(cap, cap) | abandon | 0.637 | 37.7 | 0.0018 | 0.337 | 0.717 | 0.585 |
| s500-c2-r002 | 0 | Trading-friction premium: absolute-return-per-dollar-volume illiquidity | ts_mean(safe_div(abs(ts_returns(close, 1)), close * volume), 60) | abandon | 0.634 | 2.3 | 0.0009 | -0.049 | -0.594 | 0.488 |
| camp-c2-r001 | 0 | 价格冲击成本代理：低流动性的横截面溢价 | ts_mean(safe_div(abs(ts_returns(close, 1)), volume * close), 60) | abandon | 0.634 | 2.3 | 0.0009 | -0.049 | -0.594 | 0.488 |
| 20261101-sysv1-campaign | 0 | 价格冲击成本代理：低流动性的横截面溢价 | ts_mean(safe_div(abs(ts_returns(close, 1)), volume * close), 60) | abandon | 0.634 | 2.3 | 0.0009 | -0.049 | -0.594 | 0.488 |
| s500-c6-r003 | 1 | Realized-return-to-volume (Amihud-style) illiquidity premium within the S&P 500 cross-section | ts_median(safe_div(abs(ts_returns(close, 1)), volume * close), 126) | abandon | 0.630 | 0.7 | 0.0014 | -0.055 | -0.832 | 0.592 |
| s500-c2-r002 | 1 | Trading-friction premium: absolute-return-per-dollar-volume illiquidity | ts_mean(safe_div(abs(ts_returns(close, 1)), volume * close), 120) | abandon | 0.629 | 0.6 | 0.0014 | -0.063 | -0.839 | 0.569 |
| s500-c6-r002 | 0 | Size-graded range compression: extreme volume-scaled cap deciles mean-revert | 0 - safe_div(safe_div(cap, ts_delta(cap, 60)), safe_div(ts_mean(volume, 60), ts_delta(volume, 60) + ts_mean(volume, 60))) | abandon | 0.623 | 45.2 | -0.0002 | 0.401 | 0.090 | 0.587 |
| s500-c6-r003 | 2 | Realized-return-to-volume (Amihud-style) illiquidity premium within the S&P 500 cross-section | ts_mean(safe_div(abs(ts_returns(close, 1)), close * volume), 63) | abandon | 0.622 | 2.2 | 0.0009 | -0.038 | -0.597 | 0.464 |
| s500-c6-r003 | 0 | Realized-return-to-volume (Amihud-style) illiquidity premium within the S&P 500 cross-section | ts_mean(safe_div(abs(ts_returns(close, 1)), volume * close), 63) | abandon | 0.622 | 2.2 | 0.0009 | -0.038 | -0.597 | 0.464 |
| camp-c2-r007 | 0 | 非流动性风险补偿：单位成交额的日价格冲击 | ts_mean(safe_div(abs(ts_returns(close, 1)), volume * close), 63) | abandon | 0.622 | 2.2 | 0.0009 | -0.038 | -0.597 | 0.464 |
| 20261101-sysv1-campaign | 0 | 非流动性风险补偿：单位成交额的日价格冲击 | ts_mean(safe_div(abs(ts_returns(close, 1)), volume * close), 63) | abandon | 0.622 | 2.2 | 0.0009 | -0.038 | -0.597 | 0.464 |
| s500-c6-r005 | 2 | 成交量早于价格的“异常换手”溢价：相对自身成交量中枢的抬升预示正向漂移 | ts_zscore(safe_div(ts_mean(safe_div(safe_div(volume, close), cap), 20), ts_median(safe_div(safe_div(volume, close), cap), 120)), 120) | optimize | 0.622 | 13.0 | 0.0029 | 0.175 | 0.889 | 0.583 |
| s500-c2-r002 | 3 | Trading-friction premium: absolute-return-per-dollar-volume illiquidity | safe_div(ts_mean(abs(ts_returns(close, 1)), 60), ts_mean(close * volume, 60)) | abandon | 0.621 | 2.4 | 0.0008 | -0.014 | -0.540 | 0.476 |
| s500-c3-r003 | 1 | 非流动性溢价：单位成交额带来的价格冲击越大，后续补偿收益越高 | ts_mean(safe_div(abs(ts_returns(close, 1, 1)), ts_mean(close * volume, 5)), 20) | abandon | 0.611 | 32.3 | 0.0039 | 0.291 | -0.217 | -0.192 |
| s500-c4-r008 | 1 | 流动性压力：单位成交额换手偏高（高波动低换手）的股票存在规模内收益溢价 | ts_mean(safe_div(safe_div(high - low, close) + abs(ts_returns(close, 1)), close * volume), 21) | abandon | 0.604 | 2.2 | 0.0008 | -0.098 | -0.641 | 0.483 |
_showing top 100 of 607 backtests by IS Sharpe; the full history is in `volume.json`_

## Summary

- backtests: 607, median IS Sharpe 0.153, p90 0.766
- best IS Sharpe 1.425: `-1 * safe_div(volume, ts_mean(volume, 20)) * ts_returns(close, 1)`
- share of expressions with OOS Sharpe > 0: 52.7% (n=598)
