# Field card: `volume`

_updated 2026-12-05 21:28:03_

- in current panel vocabulary: **yes**

## EDA evidence

| source_field | dataset_id | semantic_role | factor_usage | unit | missing_fraction | blocking_reasons |
|---|---|---|---|---|---|---|
| Adj_Volume | ds_86999418bce1 | volume | candidate_requires_confirmation | - | 0 | point_in_time_not_verified;earliest_availability_unknown;unit_unknown;not_approved_in_reviewed_config;full_selected_dataset_not_successfully_profiled |
| DlyVol | ds_bd2eab70d3b9 | volume | candidate_requires_confirmation | - | 0 | point_in_time_not_verified;earliest_availability_unknown;unit_unknown;not_approved_in_reviewed_config |

## Backtest evidence (828)

| run_id | round | hypothesis | expression | decision | is_sharpe | is_turnover | is_rank_ic | oos_sharpe | holdout_sharpe | subuniverse_sharpe |
|---|---|---|---|---|---|---|---|---|---|---|
| s500-c7-r002 | 1 | 1日收益反转在低换手证券上更强（换手条件化的短期反转） | safe_div(-ts_returns(close, 1), safe_div(volume, ts_mean(volume, 60))) | abandon | 1.494 | 100.8 | 0.0225 | 0.715 | 0.585 | 1.494 |
| s500-c7-r002 | 2 | 1日收益反转在低换手证券上更强（换手条件化的短期反转） | -ts_returns(close, 1) * safe_div(ts_mean(volume, 60), volume) | abandon | 1.494 | 100.8 | 0.0225 | 0.715 | 0.585 | 1.494 |
| s500-c4-r001 | 0 | 异常成交量后的短期折价：资金流冲击回补 | -1 * safe_div(volume, ts_mean(volume, 20)) * ts_returns(close, 1) | optimize | 1.425 | 94.6 | 0.0156 | 0.913 | 0.638 | 1.425 |
| s500-c1-r004 | 1 | 量价背离：成交量相对基线抬升而价格盘中收在区间下沿，预示走弱 | -1 * ts_mean(safe_div(volume, ts_mean(volume, 60)) * (safe_div(close - low, high - low) - 0.5), 10) | optimize | 1.413 | 47.6 | 0.0137 | -0.061 | -0.181 | 1.413 |
| s500-c2-r005 | 0 | ETF 高量下跌的抛压吸收：放量下跌后短期反弹 | safe_div(volume, ts_mean(volume, 20)) * (0 - ts_zscore(ts_returns(close, 1, 1), 60)) | abandon | 1.390 | 93.1 | 0.0158 | 0.839 | 0.652 | 1.390 |
| s500-c3-r001 | 0 | Short-horizon reversal conditioned on volume surge (overreaction correction) | -1 * (safe_div(close, ts_mean(close, 5)) - 1) * safe_div(ts_mean(volume, 5), ts_mean(volume, 60)) | optimize | 1.344 | 63.0 | 0.0129 | 0.208 | 0.709 | 1.344 |
| s500-c3-r008 | 0 | Short-horizon overreaction in illiquid names reverses more strongly | -1 * safe_div(ts_returns(close, 5), ts_mean(safe_div(volume, cap), 20)) | optimize | 1.300 | 47.0 | 0.0120 | 0.287 | 0.866 | 1.300 |
| s500-c2-r005 | 1 | ETF 高量下跌的抛压吸收：放量下跌后短期反弹 | 0 - safe_div(ts_mean(volume, 5), ts_mean(volume, 63)) * ts_zscore(ts_returns(close, 1, 1), 20) / ts_std_dev(ts_returns(close, 1, 1), 60) | abandon | 1.293 | 92.3 | 0.0135 | 0.887 | 0.716 | 1.293 |
| s500-c1-r002 | 2 | 换手激增叠加价格上涨：注意力驱动的散户买压衰减后回落 | -1.0 * safe_div(ts_mean(volume, 5), ts_mean(volume, 65)) * ts_returns(close, 5, 1) | abandon | 1.285 | 85.1 | 0.0117 | 0.277 | 0.745 | 1.285 |
| s500-c5-r005 | 3 | Compression-breakout: volatility contraction preceding directional expansion | safe_div(ts_std_dev(close, 20), ts_std_dev(close, 60)) * safe_div(close - low, high - low) * ts_zscore(volume, 20) | optimize | 1.285 | 126.9 | 0.0090 | 0.385 | 1.652 | 1.053 |
| s500-c2-r005 | 2 | ETF 高量下跌的抛压吸收：放量下跌后短期反弹 | 0 - safe_div(ts_mean(volume, 5), ts_mean(volume, 60)) * ts_zscore(ts_returns(close, 1, 1), 20) | abandon | 1.284 | 92.4 | 0.0135 | 0.884 | 0.715 | 1.284 |
| s500r-c7-r001 | 1 | 短期成交量冲击确认的价格反转 | -1 * ts_returns(close, 5) * abs(ts_zscore(safe_div(volume, ts_mean(volume, 20)), 20)) | optimize | 1.282 | 52.1 | 0.0115 | 0.065 | 0.771 | 1.282 |
| s500-c7-r006 | 2 | 量价背离：放量下跌后的短期反转不足 | -1 * ts_zscore((ts_returns(close, 1) - abs(ts_returns(close, 1))) * safe_div(volume, ts_mean(volume, 63)), 21) | abandon | 1.281 | 44.7 | 0.0103 | 0.158 | 0.627 | 1.281 |
| s500-c3-r001 | 1 | Short-horizon reversal under abnormal volume | -1 * ts_returns(close, 5) * ts_std_dev(ts_zscore(volume, 60), 5) | optimize | 1.280 | 85.1 | 0.0117 | 0.274 | 0.745 | 1.280 |
| s500-c4-r003 | 0 | Volume-confirmed price pressure: moves on abnormal volume reverse harder than quiet moves | 0 - (ts_returns(close, 5) * safe_div(ts_mean(volume, 5), ts_mean(volume, 60))) | optimize | 1.277 | 85.2 | 0.0117 | 0.257 | 0.744 | 1.277 |
| s500-c1-r002 | 0 | 换手激增叠加价格上涨：注意力驱动的散户买压衰减后回落 | -1.0 * safe_div(ts_mean(volume, 5), ts_mean(volume, 60)) * ts_returns(close, 5, 1) | optimize | 1.277 | 85.2 | 0.0117 | 0.257 | 0.744 | 1.277 |
| s500-c1-r001 | 0 | 放量下的短期反转：高成交量日的价格压力随后回补 | -1 * ts_returns(close, 5, 0) * safe_div(volume, ts_mean(volume, 60)) | optimize | 1.277 | 85.2 | 0.0117 | 0.257 | 0.744 | 1.277 |
| s500-c1-r001 | 2 | 放量下的短期反转：高成交量日的价格压力随后回补 | -1 * ts_returns(close, 5, 0) * safe_div(ts_mean(volume, 5), ts_mean(volume, 60)) | abandon | 1.277 | 85.2 | 0.0117 | 0.257 | 0.744 | 1.277 |
| s500r-c5-r001 | 1 | Abnormal-volume price pressure: short-horizon reversal after high-volume relative strength | -1 * ts_returns(close, 5) * safe_div(ts_mean(volume, 5), ts_mean(volume, 60)) | optimize | 1.277 | 85.2 | 0.0117 | 0.257 | 0.744 | 1.277 |
| s500-c3-r002 | 2 | 急涨后放量创区间新高的透支反转 | 0 - ts_returns(close, 5) * safe_div(ts_mean(volume, 5), ts_mean(volume, 60)) | optimize | 1.277 | 85.2 | 0.0117 | 0.257 | 0.744 | 1.277 |
| s500-c3-r002 | 0 | 相对成交量的异常放量后短期反转（交投拥挤度抬升预示未来收益回落） | -1 * safe_div(ts_mean(volume, 5), ts_median(volume, 63)) * ts_returns(close, 5) | abandon | 1.274 | 85.2 | 0.0117 | 0.267 | 0.744 | 1.274 |
| s500-c7-r004 | 2 | 流动性冲击强度：波动标准化收益 × 相对成交额放大的短期反转 | -1 * safe_div(ts_returns(close, 5) * ts_mean(volume, 5), ts_mean((high - low) / close, 21) * ts_mean(volume, 63)) | abandon | 1.274 | 85.2 | 0.0117 | 0.267 | 0.744 | 1.274 |
| s500-c7-r004 | 1 | 流动性冲击强度：波动标准化收益 × 相对成交额放大的短期反转 | -1 * safe_div(ts_returns(close, 5), ts_mean((high - low) / close, 21)) * safe_div(ts_mean(volume, 5), ts_mean(volume, 63)) | abandon | 1.274 | 85.2 | 0.0117 | 0.267 | 0.744 | 1.274 |
| s500-c1-r002 | 1 | 换手激增叠加价格上涨：注意力驱动的散户买压衰减后回落 | -1.0 * safe_div(ts_mean(volume, 5), ts_mean(volume, 60)) * ts_sum(ts_returns(close, 1, 1), 5) | abandon | 1.261 | 51.9 | 0.0113 | 0.063 | 0.789 | 1.261 |
| s500r-c4-r001 | 1 | Short-horizon reversal of crude close-to-close returns after volume-shock days | (-1) * ts_returns(close, 5, 1) * (1 + ts_std_dev(safe_div(volume, ts_mean(volume, 20)), 5)) | optimize | 1.247 | 52.2 | 0.0113 | 0.086 | 0.761 | 1.247 |
| s500-c2-r008 | 2 | Cross-sectional abnormal-volume price shock reversal | -1 * ts_returns(close, 5) * safe_div(ts_mean(volume, 5), ts_mean(volume, 20)) | optimize | 1.242 | 52.3 | 0.0113 | 0.094 | 0.755 | 1.242 |
| s500r-c4-r001 | 2 | Short-horizon reversal of crude close-to-close returns after volume-shock days | (-1) * ts_returns(close, 5, 1) * (1 + abs(ts_zscore(volume, 20))) | optimize | 1.242 | 52.3 | 0.0113 | 0.094 | 0.755 | 1.242 |
| s500-c4-r001 | 1 | 异常成交量后的短期折价：资金流冲击回补 | safe_div(volume, ts_mean(volume, 20)) * -1 * ts_returns(close, 5) | abandon | 1.242 | 52.3 | 0.0113 | 0.094 | 0.755 | 1.242 |
| s500-c2-r002 | 2 | Short-horizon overreaction: multi-day return reversal after volume-stretched days | -ts_returns(close, 5) * ts_extreme_ratio(volume, 20) * safe_div(high - low, close) | optimize | 1.242 | 52.3 | 0.0113 | 0.094 | 0.755 | 1.242 |
| s500-c2-r008 | 1 | Cross-sectional abnormal-volume price shock reversal | -1 * ts_returns(close, 5) * ts_ir(volume, 20) | optimize | 1.242 | 52.3 | 0.0113 | 0.094 | 0.755 | 1.242 |
| s500-c2-r002 | 0 | Short-horizon overreaction: multi-day return reversal after volume-stretched days | -(ts_returns(close, 5) * ts_extreme_ratio(volume, 20) * safe_div(high - low, ts_std_dev(ts_returns(close, 1), 20))) | abandon | 1.241 | 52.3 | 0.0113 | 0.093 | 0.758 | 1.241 |
| s500-c2-r002 | 1 | Short-horizon overreaction: multi-day return reversal after volume-stretched days | -(ts_returns(close, 5) * ts_extreme_ratio(volume, 20)) * safe_div(high - low, ts_std_dev(ts_returns(close, 1), 20)) | optimize | 1.241 | 52.3 | 0.0113 | 0.093 | 0.758 | 1.241 |
| s500-c7-r002 | 1 | Attention-Driven Volume Surge with Recent Price Strength as a Short-Horizon Reversal | -1 * safe_div(safe_div(volume, ts_mean(volume, 20)) * safe_div(ts_returns(close, 5), ts_std_dev(ts_returns(close, 5), 20)), ts_std_dev(volume, 20)) | optimize | 1.232 | 85.6 | 0.0114 | 0.278 | 0.720 | 1.232 |
| s500-c3-r003 | 0 | Residual size within the index as a liquidity-friction premium | -1 * safe_div(safe_div(ts_mean(volume, 21) * ts_mean(close, 21), ts_mean(cap, 21)), ts_mean(safe_div(volume, cap), 21)) | abandon | 1.221 | 0.9 | 0.0042 | 0.774 | 0.622 | 1.221 |
| s500-c4-r003 | 0 | Short-horizon overreaction reversal on elevated-volume extremes | 0 - ts_zscore(ts_returns(close, 5), 60) * ts_mean(safe_div(volume, ts_mean(volume, 20)), 5) | optimize | 1.210 | 51.4 | 0.0120 | -0.245 | 0.677 | 1.210 |
| s500-c7-r002 | 0 | 1日收益反转在低换手证券上更强（换手条件化的短期反转） | -ts_returns(close, 1) / (1 + ts_zscore(safe_div(volume, ts_mean(volume, 20)), 60)) | abandon | 1.205 | 98.5 | 0.0163 | 0.911 | 0.363 | 1.205 |
| s500-c1-r001 | 1 | Index overextension reverses only in stressed-volatility states | -ts_bollinger_position(close, 20, 2.0) * ts_std_dev(returns, 20) * ts_range(high, 20) * ts_range(low, 20) * safe_div(volume, ts_mean(volume, 20)) | abandon | 1.204 | 38.4 | 0.0167 | 0.687 | -0.256 | 1.204 |
| s500-c5-r003 | 0 | Short-horizon reversal conditioned on turnover intensity: low-participation losers recover within two weeks | -1 * safe_div(ts_returns(close, 10), safe_div(ts_mean(volume, 10), ts_mean(cap, 10))) | optimize | 1.169 | 50.2 | 0.0102 | 0.425 | 0.157 | 1.083 |
| s500-c4-r003 | 1 | Volume-confirmed price pressure: moves on abnormal volume reverse harder than quiet moves | 0 - (ts_ir(ts_returns(close, 1), 10) * safe_div(ts_mean(volume, 10), ts_mean(volume, 60))) | abandon | 1.165 | 57.8 | 0.0114 | 0.191 | 0.432 | 1.165 |
| s500-c2-r007 | 2 | 放量下跌后的短期反应不足：量价确认型反转 | ts_zscore((-1.0) * ts_returns(close, 5) * safe_div(ts_mean(volume, 5), ts_mean(volume, 60)), 120) | optimize | 1.163 | 47.7 | 0.0119 | -0.037 | 0.652 | 1.163 |
| s500-c6-r003 | 0 | 短期反转：极端收益后的过度反应修正 | -(ts_sum(ts_returns(close, 1, 0), 5)) * safe_div(ts_mean(volume, 20), cap) | abandon | 1.134 | 85.8 | 0.0114 | 0.191 | 0.675 | 1.134 |
| s500-c3-r005 | 1 | 横截面波动率异象：高特质波动率小盘股的长期收益落后 | -(ts_std_dev(ts_returns(close, 1), 63) * safe_div(ts_mean(cap, 63), ts_mean(volume, 63))) | accept | 1.131 | 3.9 | 0.0041 | 0.531 | 0.303 | 1.131 |
| s500-c2-r002 | 1 | 成交额调整的短期反转：高成交额冲击后的价格部分回吐 | -1.0 * ts_sum(ts_returns(close, 1) * safe_div(volume, ts_median(volume, 60)), 5) | abandon | 1.103 | 50.9 | 0.0102 | 0.036 | 0.929 | 1.103 |
| s500-c2-r002 | 2 | 成交额调整的短期反转：高成交额冲击后的价格部分回吐 | -1.0 * safe_div(ts_sum(ts_returns(close, 1) * volume, 5), ts_sum(volume, 5)) | abandon | 1.098 | 51.5 | 0.0101 | 0.067 | 0.931 | 1.098 |
| s500-c4-r004 | 1 | 成交量-价格分歧：成交量抬升但指数价格涨幅落后时，未来数日偏弱 | ts_zscore(safe_div(ts_mean(volume, 5), ts_mean(volume, 20)), 63) - safe_div(ts_returns(close, 10), ts_std_dev(ts_returns(close, 1), 63)) | accept | 1.083 | 56.0 | 0.0121 | 0.191 | 0.548 | 1.083 |
| s500-c6-r003 | 1 | 短期反转：极端收益后的过度反应修正 | -ts_sum(ts_returns(close, 1, 0), 5) * ts_bollinger_position(safe_div(ts_mean(volume, 20), cap), 60, 2.0) | abandon | 1.075 | 84.4 | 0.0105 | 0.206 | 0.682 | 1.075 |
| s500-c1-r001 | 1 | 放量下的短期反转：高成交量日的价格压力随后回补 | -1 * ts_returns(close, 5, 0) * (1 + ts_zscore(volume, 60)) | optimize | 1.074 | 59.6 | 0.0091 | 0.017 | 0.847 | 1.074 |
| s500-c5-r002 | 2 | 短期相对弱势股的超跌反弹（强制卖压回补） | -ts_zscore(ts_returns(close, 10), 60) * safe_div(ts_median(volume, 20), ts_mean(volume, 10)) | accept | 1.074 | 59.0 | 0.0130 | 0.021 | 0.293 | 1.074 |
| s500-c1-r010 | 1 | 日内区间位置与成交量共振的短期反弹：放量收在区间下沿的股票未来数周相对收益更高 | -1 * ts_mean(safe_div(close - low, high - low) * safe_div(volume, ts_mean(volume, 21)), 10) | accept | 1.053 | 40.9 | 0.0085 | 0.171 | -0.621 | 1.053 |
| s500-c1-r001 | 1 | Short-horizon close-strength reversal conditioned on elevated turnover | -ts_bollinger_position(safe_div(close - ts_min(low, 20), ts_max(high, 20) - ts_min(low, 20)), 20, 2.0) + ts_zscore(volume, 60) | optimize | 1.044 | 50.5 | 0.0059 | 0.247 | 1.413 | 0.971 |
| s500-c4-r003 | 1 | Short-horizon overreaction reversal on elevated-volume extremes | 0 - ts_zscore(ts_returns(close, 5), 20) * ts_mean(safe_div(volume, ts_mean(volume, 60)), 5) | optimize | 1.029 | 52.2 | 0.0086 | -0.119 | 0.869 | 1.029 |
| s500-c3-r001 | 2 | Short-horizon reversal conditioned on volume surge (overreaction correction) | -1 * (safe_div(close, ts_mean(close, 5)) - 1) * (1 + ts_zscore(safe_div(ts_mean(volume, 5), ts_mean(volume, 60)), 60)) | optimize | 1.001 | 66.3 | 0.0080 | 0.137 | 0.406 | 1.001 |
| s500-c7-r004 | 2 | 成交额与市值之比的短窗口相对放量：缩量上涨的延续性 | -1 * safe_div(ts_mean(safe_div(close * volume, cap), 10), ts_mean(safe_div(close * volume, cap), 63)) * ts_returns(close, 10) | optimize | 0.990 | 62.0 | 0.0078 | 0.519 | 0.520 | 0.970 |
| s500-c5-r002 | 0 | 短期相对弱势股的超跌反弹（强制卖压回补） | -(ts_returns(close, 10) * safe_div(ts_median(volume, 20), ts_mean(volume, 10))) | optimize | 0.989 | 58.5 | 0.0145 | 0.349 | 0.099 | 0.989 |
| s500r-c7-r001 | 0 | 短期成交量冲击确认的价格反转 | -1 * ts_returns(close, 5) * (1 + ts_zscore(volume, 20)) | optimize | 0.978 | 63.4 | 0.0077 | -0.030 | 0.820 | 0.978 |
| s500-c5-r002 | 1 | 短期相对弱势股的超跌反弹（强制卖压回补） | -(ts_returns(close, 10) * safe_div(ts_mean(volume, 20), ts_mean(volume, 10))) | optimize | 0.973 | 62.3 | 0.0076 | 0.501 | 0.548 | 0.969 |
| 20261101-sysv1-campaign | 0 | Cross-sectional volume-shock amplification of short-horizon reversal | -1 * ts_returns(close, 3) * safe_div(volume, ts_mean(volume, 20)) | optimize | 0.957 | 95.2 | 0.0171 | 0.356 | 0.339 | 0.957 |
| camp-c4-r001 | 0 | Cross-sectional volume-shock amplification of short-horizon reversal | -1 * ts_returns(close, 3) * safe_div(volume, ts_mean(volume, 20)) | optimize | 0.957 | 95.2 | 0.0171 | 0.356 | 0.339 | 0.957 |
| 20261101-sysv1-campaign | 1 | Cross-sectional volume-shock amplification of short-horizon reversal | -1 * safe_div(ts_returns(close, 3), safe_div(ts_mean(volume, 20), volume)) | optimize | 0.957 | 95.2 | 0.0171 | 0.356 | 0.339 | 0.957 |
| camp-c4-r001 | 1 | Cross-sectional volume-shock amplification of short-horizon reversal | -1 * safe_div(ts_returns(close, 3), safe_div(ts_mean(volume, 20), volume)) | optimize | 0.957 | 95.2 | 0.0171 | 0.356 | 0.339 | 0.957 |
| s500-c2-r002 | 0 | 成交额调整的短期反转：高成交额冲击后的价格部分回吐 | -1.0 * ts_sum(ts_returns(close, 5) * safe_div(volume, ts_median(volume, 60)), 5) | optimize | 0.955 | 39.0 | 0.0121 | 0.093 | 0.639 | 0.955 |
| sysv1-h6 | 0 | 放量急跌后的流动性冲击回补：高冲击强度股票短期反弹 | -1 * ts_returns(close, 5) * safe_div(ts_mean(volume, 5), ts_mean(volume, 60)) | optimize | 0.951 | 70.2 | 0.0153 | 0.077 | 0.437 | 0.951 |
| 20261101-sysv1-campaign | 0 | Short-horizon reversal amplified by elevated recent turnover | -1 * ts_returns(close, 5) * safe_div(ts_mean(volume, 5), ts_mean(volume, 60)) | optimize | 0.951 | 70.2 | 0.0153 | 0.077 | 0.437 | 0.951 |
| 20261031-systemv1_50 | 0 | 放量急跌后的流动性冲击回补：高冲击强度股票短期反弹 | -1 * ts_returns(close, 5) * safe_div(ts_mean(volume, 5), ts_mean(volume, 60)) | optimize | 0.951 | 70.2 | 0.0153 | 0.077 | 0.437 | 0.951 |
| camp-c1-r003 | 0 | Short-horizon reversal amplified by elevated recent turnover | -1 * ts_returns(close, 5) * safe_div(ts_mean(volume, 5), ts_mean(volume, 60)) | optimize | 0.951 | 70.2 | 0.0153 | 0.077 | 0.437 | 0.951 |
| sysv1-h7 | 0 | 相对成交量的短期脉冲式均值回归（噪声交易者过度反应） | -( -(safe_div(ts_mean(volume, 5), ts_mean(volume, 60))) * -(ts_delta(close, 5) / close) ) | optimize | 0.947 | 70.2 | 0.0152 | 0.078 | 0.442 | 0.947 |
| 20261031-systemv1_50 | 0 | 相对成交量的短期脉冲式均值回归（噪声交易者过度反应） | -( -(safe_div(ts_mean(volume, 5), ts_mean(volume, 60))) * -(ts_delta(close, 5) / close) ) | optimize | 0.947 | 70.2 | 0.0152 | 0.078 | 0.442 | 0.947 |
| s500-c3-r005 | 1 | 放量滞涨（量增价不动）对下月收益的负向预测 | -ts_mean(ts_returns(close, 1), 10) * safe_div(ts_mean(volume, 10), ts_sum(volume, 60)) * safe_div(ts_mean(volume, 60), cap) | abandon | 0.946 | 35.4 | 0.0085 | 0.244 | 0.319 | 0.946 |
| s500-c1-r009 | 2 | 成交量相对自身基线的异常放大与短期反转 | -ts_mean(safe_div(volume, ts_median(volume, 40)), 5) * (1 + ts_zscore(safe_div(close, ts_mean(close, 5)), 20)) | optimize | 0.944 | 56.2 | 0.0099 | 0.018 | 0.642 | 0.944 |
| s500-c7-r003 | 0 | 异常成交量伴随的价格漂移：成交量相对基线的异常放大预测后续收益延续 | ts_zscore(volume, 20) * ts_returns(close, 1, 0) | optimize | 0.918 | 143.3 | 0.0047 | -0.257 | -0.208 | 0.733 |
| s500-c7-r003 | 2 | 成交量加权价格位置的波动率收敛：高振幅且放量股票未来震荡收益更低 | -1 * ts_ir(ts_returns(close, 1, 0), 20) * ts_mean(safe_div(volume, ts_mean(volume, 20)), 20) | optimize | 0.917 | 40.7 | 0.0095 | 0.073 | 0.010 | 0.917 |
| s500-c3-r008 | 2 | Short-horizon overreaction in illiquid names reverses more strongly | -1 * (ts_returns(close, 5) / (1 + abs(ts_returns(close, 5)))) * (2 / (1 + ts_zscore(safe_div(volume, cap), 20))) | optimize | 0.908 | 64.0 | 0.0073 | -0.073 | 0.883 | 0.908 |
| s500-c1-r003 | 1 | Volume-confirmed exhaustion of breakout momentum | -1 * ts_zscore(ts_returns(close, 21), 63) * ts_zscore(volume, 5) | optimize | 0.906 | 88.7 | 0.0052 | 0.149 | 0.434 | 0.631 |
| s500-c1-r004 | 0 | 量价背离：成交量相对基线抬升而价格盘中收在区间下沿，预示走弱 | -1 * ts_mean(safe_div(volume, ts_mean(volume, 60)) * safe_div(close - low, high - low), 10) | abandon | 0.901 | 37.1 | 0.0079 | 0.148 | -0.458 | 0.901 |
| s500r-c4-r001 | 2 | Volume dry-up after a decline as selling-exhaustion confirmation | ts_returns(close, 5, 1) * ts_zscore(ts_mean(volume, 5), 60) * ts_returns(close, 20, 1) | optimize | 0.889 | 56.2 | 0.0060 | -0.073 | -1.113 | 0.889 |
| s500r-c7-r001 | 2 | 短期成交量冲击确认的价格反转 | -1 * ts_returns(close, 5) * (1 + ts_zscore(safe_div(volume, ts_mean(volume, 20)), 20)) | optimize | 0.871 | 62.4 | 0.0073 | -0.108 | 0.957 | 0.871 |
| s500-c4-r004 | 1 | 成交量动能：成交量相对自身近期均值的放大程度越高，随后收益越低 | safe_div(ts_mean(volume, 5) - ts_median(volume, 60), ts_std_dev(volume, 60)) + ts_returns(volume, 5) - ts_returns(close, 5) | optimize | 0.869 | 91.0 | 0.0044 | 0.515 | 1.444 | 0.700 |
| s500-c2-r003 | 2 | 中期动量（剔除近月）：跳过低换手反转区间的相对强势延续 | -safe_div(ts_delta(close, 21), close * ts_mean(volume, 21) / ts_mean(cap, 21)) | optimize | 0.866 | 34.1 | 0.0068 | 0.462 | 0.620 | 0.790 |
| s500-c3-r005 | 2 | 全市成交量分布凝聚度（成交额加权重心稳定性）对下月收益的预测 | safe_div(ts_mean(volume * close, 20), ts_std_dev(volume * close, 20)) * safe_div(ts_mean(close, 20), ts_std_dev(close, 20)) / cap | optimize | 0.860 | 12.2 | 0.0086 | -0.050 | -1.163 | 0.709 |
| s500-c1-r009 | 2 | 大盘指数成交量相对基线的异常放量与随后短期收益反转 | -(ts_zscore(volume, 20) - ts_zscore(safe_div(volume, close), 20)) | abandon | 0.860 | 76.9 | 0.0113 | 0.213 | 0.503 | 0.860 |
| s500-c4-r004 | 2 | 成交量-价格分歧：成交量抬升但指数价格涨幅落后时，未来数日偏弱 | safe_div(ts_mean(volume, 5), ts_mean(volume, 63)) - ts_returns(close, 5) | abandon | 0.856 | 29.8 | 0.0043 | 0.132 | 0.762 | 0.856 |
| s500-c1-r009 | 2 | 成交量相对自身基线的异常放大与短期反转 | -(ts_zscore(volume, 40) - ts_zscore(safe_div(volume, close), 40)) | abandon | 0.843 | 64.4 | 0.0093 | -0.110 | 0.186 | 0.843 |
| s500-c1-r003 | 2 | Volume-confirmed exhaustion of breakout momentum | -1 * safe_div(ts_returns(close, 21), ts_std_dev(ts_returns(close, 1), 63)) * safe_div(volume, ts_mean(volume, 63)) | optimize | 0.834 | 63.6 | 0.0087 | 0.063 | 0.261 | 0.834 |
| s500-c7-r003 | 2 | 异常成交量伴随的价格漂移：成交量相对基线的异常放大预测后续收益延续 | ts_zscore(volume, 60) * ts_returns(close, 1, 0) | optimize | 0.833 | 196.4 | 0.0046 | 0.133 | 0.074 | 0.833 |
| s500-c6-r003 | 1 | 异常成交量后的情绪回归：量能放大的价格走势更易反转 | -ts_zscore(ts_returns(close, 20, 0), 60) * ts_bollinger_position(safe_div(volume, cap), 60, 2.0) | accept | 0.821 | 66.4 | 0.0108 | -0.024 | -0.318 | 0.821 |
| s500-c3-r005 | 0 | 全市成交量分布凝聚度（成交额加权重心稳定性）对下月收益的预测 | safe_div(safe_div(safe_div(ts_mean(volume * close, 20), ts_std_dev(volume * close, 20)), cap), 1) | optimize | 0.816 | 11.9 | 0.0062 | -0.130 | -0.879 | 0.816 |
| s500-c4-r003 | 0 | Abnormal volume surge as attention/information-shock proxy | ts_zscore(volume, 60) | optimize | 0.812 | 112.6 | 0.0053 | 0.685 | 1.665 | 0.679 |
| s500-c5-r006 | 2 | 隔夜跳空的放量累积与短期回补 | 0 - ts_sum(safe_div(ts_delta(open, 1), close) * safe_div(volume, ts_mean(volume, 60)), 10) | abandon | 0.808 | 32.8 | 0.0050 | 0.246 | 0.314 | 0.792 |
| s500-c3-r003 | 1 | Abnormal Volume-Conditioned Reversal: Volume-Weighted Recent Return | -1 * ts_mean(ts_returns(close, 1) * (safe_div(volume, ts_mean(volume, 60))), 10) | optimize | 0.807 | 33.6 | 0.0075 | 0.216 | 0.246 | 0.807 |
| s500-c5-r006 | 1 | 隔夜跳空的放量累积与短期回补 | 0 - ts_sum(safe_div(ts_delta(open, 1), close) * safe_div(ts_mean(volume, 5), ts_mean(volume, 20)), 10) | optimize | 0.796 | 63.4 | 0.0062 | 0.113 | 0.262 | 0.796 |
| s500-c2-r007 | 1 | Size-scaled downside head risk: average volume-weighted daily loss magnitude relative to market cap | safe_div(abs(ts_min(ts_returns(close, 1), 120)) * safe_div(volume, cap), ts_std_dev(ts_returns(close, 1), 120) + 1e-08) | abandon | 0.795 | 35.1 | -0.0001 | 0.578 | 1.267 | 0.777 |
| s500-c6-r003 | 0 | 异常成交量后的情绪回归：量能放大的价格走势更易反转 | -1 * ts_zscore(ts_returns(close, 20, 0), 60) * safe_div(safe_div(ts_mean(volume, 20), ts_mean(volume, 60)), safe_div(cap, ts_mean(cap, 60))) | optimize | 0.779 | 43.4 | 0.0112 | 0.024 | -0.316 | 0.779 |
| s500-c5-r006 | 0 | 隔夜跳空的放量累积与短期回补 | 0 - ts_sum((safe_div(ts_delta(open, 1), close)) * safe_div(volume, ts_mean(volume, 20)), 10) | optimize | 0.761 | 55.6 | 0.0050 | 0.312 | 0.485 | 0.744 |
| camp-c3-r004 | 1 | Volume-confirmed 12-1 style momentum in SP500 constituents | safe_div(ts_mean(close, 126), ts_mean(close, 252)) * safe_div(ts_mean(volume, 21), ts_mean(cap, 21)) * safe_div(close, open) | abandon | 0.755 | 3.9 | -0.0022 | -0.059 | 1.340 | 0.727 |
| 20261101-sysv1-campaign | 1 | Volume-confirmed 12-1 style momentum in SP500 constituents | safe_div(ts_mean(close, 126), ts_mean(close, 252)) * safe_div(ts_mean(volume, 21), ts_mean(cap, 21)) * safe_div(close, open) | abandon | 0.755 | 3.9 | -0.0022 | -0.059 | 1.340 | 0.727 |
| s500-c3-r005 | 2 | 温和上涨日期占比（上涨天数比例相对温和程度）对下月收益的预测 | safe_div(ts_mean(close, 63), ts_max(close, 63)) * safe_div(ts_mean(volume, 60), cap) | abandon | 0.755 | 2.6 | -0.0013 | 0.532 | 1.085 | 0.715 |
| s500-c1-r009 | 1 | 成交量相对自身基线的异常放大与短期反转 | -ts_mean(safe_div(volume, ts_median(volume, 40)), 3) * (1 + ts_zscore(close, 40)) | optimize | 0.752 | 49.5 | 0.0063 | 0.244 | 0.166 | 0.752 |
| s500-c5-r001 | 3 | Index-level weak-volume drift: declining SPY turnover conditions negative medium-horizon index returns | -1 * (safe_div(ts_mean(volume, 60), ts_mean(volume, 252)) + ts_zscore(ts_returns(close, 20), 60)) | optimize | 0.741 | 41.1 | 0.0116 | 0.053 | -0.530 | 0.741 |
| s500-c1-r001 | 5 | Index overextension reverses only in stressed-volatility states | -ts_bollinger_position(close, 20, 2.0) * safe_div(ts_std_dev(returns, 20) * safe_div(ts_range(high, 20), ts_range(low, 20)) * volume, ts_mean(volume, 60)) | optimize | 0.740 | 31.0 | 0.0131 | -0.009 | -0.521 | 0.740 |
| s500-c1-r009 | 1 | 大盘指数成交量相对基线的异常放量与随后短期收益反转 | -(safe_div(ts_mean(volume, 5), ts_mean(volume, 20)) * (1 + ts_zscore(close, 60))) | abandon | 0.740 | 38.5 | 0.0061 | 0.000 | 0.050 | 0.740 |
_showing top 100 of 828 backtests by IS Sharpe; the full history is in `volume.json`_

## Summary

- backtests: 828, median IS Sharpe 0.188, p90 0.839
- best IS Sharpe 1.494: `safe_div(-ts_returns(close, 1), safe_div(volume, ts_mean(volume, 60)))`
- share of expressions with OOS Sharpe > 0: 53.6% (n=816)
