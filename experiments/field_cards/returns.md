# Field card: `returns`

_updated 2026-11-28 11:04:35_

- in current panel vocabulary: **yes**

## EDA evidence

| source_field | dataset_id | semantic_role | factor_usage | unit | missing_fraction | blocking_reasons |
|---|---|---|---|---|---|---|
| DlyRet | ds_bd2eab70d3b9 | numeric_unknown | candidate_requires_confirmation | - | 0 | point_in_time_not_verified;earliest_availability_unknown;unit_unknown;not_approved_in_reviewed_config |
| DlyRetx | ds_bd2eab70d3b9 | numeric_unknown | candidate_requires_confirmation | - | 0 | point_in_time_not_verified;earliest_availability_unknown;unit_unknown;not_approved_in_reviewed_config |

## Backtest evidence (156)

| run_id | round | hypothesis | expression | decision | is_sharpe | is_turnover | is_rank_ic | oos_sharpe | holdout_sharpe | subuniverse_sharpe |
|---|---|---|---|---|---|---|---|---|---|---|
| s500-c1-r001 | 1 | Index overextension reverses only in stressed-volatility states | -ts_bollinger_position(close, 20, 2.0) * ts_std_dev(returns, 20) * ts_range(high, 20) * ts_range(low, 20) * safe_div(volume, ts_mean(volume, 20)) | abandon | 1.204 | 38.4 | 0.0167 | 0.687 | -0.256 | 1.204 |
| s500-c2-r005 | 0 | Index-level flow-driven overreaction: recent-move extremity against trailing volatility | -1 * (ts_mean(returns, 10) / (ts_std_dev(returns, 63) / 1)) * ts_mean(safe_div(close, close), 5) | abandon | 1.080 | 56.4 | 0.0118 | 0.147 | 0.318 | 1.080 |
| 20261031-systemv1_50 | 0 | 指数 ETF 短期超卖反转：极端收益的均值回归 | -1 * ts_zscore(ts_returns(close, 5), 60) + -1 * safe_div(ts_mean(returns, 5), ts_std_dev(returns, 60)) | optimize | 1.079 | 80.9 | 0.0143 | -0.112 | 0.435 | 1.079 |
| sysv1-h3 | 0 | 指数 ETF 短期超卖反转：极端收益的均值回归 | -1 * ts_zscore(ts_returns(close, 5), 60) + -1 * safe_div(ts_mean(returns, 5), ts_std_dev(returns, 60)) | optimize | 1.079 | 80.9 | 0.0143 | -0.112 | 0.435 | 1.079 |
| s500-c3-r004 | 2 | Index trend gap as a multi-week regime descriptor for equity risk exposure | safe_div(close, ts_mean(close, 126)) * safe_div(1.0, 1.0 + ts_zscore(returns, 126)) | abandon | 0.985 | 159.5 | 0.0133 | 0.633 | -0.968 | 0.985 |
| s500-c1-r005 | 1 | Index divergence regime: price far from trailing mean with wide dispersion precedes index weakness | -1 * safe_div(close - ts_mean(close, 21), ts_std_dev(close, 63)) * safe_div(ts_std_dev(returns, 21), ts_std_dev(returns, 63)) | optimize | 0.982 | 52.7 | 0.0070 | 0.482 | 0.898 | 0.981 |
| s500-c1-r005 | 2 | Index divergence regime: price far from trailing mean with wide dispersion precedes index weakness | -1 * safe_div(close - ts_mean(close, 21), ts_std_dev(close, 63)) * safe_div(ts_std_dev(returns, 21), ts_std_dev(returns, 251)) | optimize | 0.966 | 51.3 | 0.0070 | 0.508 | 0.893 | 0.950 |
| s500-c2-r005 | 1 | Index-level flow-driven overreaction: recent-move extremity against trailing volatility | -1 * ts_zscore(ts_returns(close, 10, 1), 63) * (1 + ts_zscore(ts_std_dev(returns, 21), 252)) | optimize | 0.893 | 36.6 | 0.0085 | 0.303 | 0.151 | 0.893 |
| s500-c2-r005 | 2 | Index-level flow-driven overreaction: recent-move extremity against trailing volatility | -1 * ts_bollinger_position(close, 63, 2.0) * (1 + ts_zscore(ts_std_dev(returns, 21), 252)) | optimize | 0.796 | 30.4 | 0.0074 | 0.709 | -0.155 | 0.796 |
| 20261101-sysv1-campaign | 0 | Skew and drawdown asymmetry: index returns after stretches of one-sided downside days | -safe_div(2 * ts_mean(abs(returns) + returns, 42), 2 * ts_mean(abs(returns) - returns, 42)) | abandon | 0.763 | 28.7 | 0.0056 | 0.276 | -0.265 | 0.763 |
| camp-c1-r004 | 1 | Skew and drawdown asymmetry: index returns after stretches of one-sided downside days | -safe_div(ts_mean(abs(returns) + returns, 42), ts_mean(abs(returns) - returns, 42)) | abandon | 0.763 | 28.7 | 0.0056 | 0.276 | -0.265 | 0.763 |
| camp-c1-r004 | 0 | Skew and drawdown asymmetry: index returns after stretches of one-sided downside days | -safe_div(2 * ts_mean(abs(returns) + returns, 42), 2 * ts_mean(abs(returns) - returns, 42)) | abandon | 0.763 | 28.7 | 0.0056 | 0.276 | -0.265 | 0.763 |
| 20261101-sysv1-campaign | 1 | Skew and drawdown asymmetry: index returns after stretches of one-sided downside days | -safe_div(ts_mean(abs(returns) + returns, 42), ts_mean(abs(returns) - returns, 42)) | abandon | 0.763 | 28.7 | 0.0056 | 0.276 | -0.265 | 0.763 |
| s500-c2-r001 | 0 | Residual-return downside semivariance implies negative forward index returns for the SPY time series | -1 * safe_div(ts_mean(returns - ts_mean(returns, 21), 20), ts_std_dev(returns, 252)) * safe_div(returns, ts_returns(close, 1, 1)) | abandon | 0.756 | 47.9 | 0.0099 | 0.177 | 0.329 | 0.756 |
| s500-c1-r001 | 5 | Index overextension reverses only in stressed-volatility states | -ts_bollinger_position(close, 20, 2.0) * safe_div(ts_std_dev(returns, 20) * safe_div(ts_range(high, 20), ts_range(low, 20)) * volume, ts_mean(volume, 60)) | optimize | 0.740 | 31.0 | 0.0131 | -0.009 | -0.521 | 0.740 |
| s500-c1-r001 | 4 | Index overextension reverses only in stressed-volatility states | -ts_bollinger_position(close, 20, 2.0) * safe_div(ts_std_dev(returns, 20) * ts_range(high, 20), ts_range(low, 20) * ts_mean(volume, 20)) * volume | optimize | 0.722 | 31.8 | 0.0131 | 0.016 | -0.629 | 0.722 |
| s500-c4-r004 | 2 | Volatile breaks below a long-run index reference level precede further weakness | -1 * safe_div(close - ts_ema(close, 120), close * ts_std_dev(returns, 20)) * (1 + ts_zscore(ts_mean(volume, 20), 120)) | optimize | 0.701 | 29.3 | 0.0022 | 0.109 | 0.247 | 0.701 |
| s500-c5-r004 | 3 | Volume-response asymmetry in SPY: how much the index moved per unit of dollar volume on down days predicts lower forward returns | -1 * ts_mean(safe_div(abs(returns) * close, volume * close), 21) | abandon | 0.669 | 7.1 | 0.0007 | 0.941 | 1.451 | 0.669 |
| s500-c1-r005 | 0 | Index divergence regime: price far from trailing mean with wide dispersion precedes index weakness | -1 * safe_div(abs(close - ts_mean(close, 21)), ts_std_dev(close, 63)) * safe_div(ts_std_dev(returns, 63), ts_std_dev(returns, 251)) | abandon | 0.661 | 65.1 | 0.0046 | -0.638 | 0.074 | 0.552 |
| s500-c1-r007 | 2 | 资金效率恶化：成交额-收益耦合强度抬升后的短期弱市倾向 | -ts_zscore(ts_mean(volume * returns, 20), 250) | optimize | 0.598 | 19.3 | 0.0070 | 0.402 | 0.336 | 0.598 |
| s500-c1-r007 | 1 | 资金效率恶化：成交额-收益耦合强度抬升后的短期弱市倾向 | -(ts_mean(returns * volume, 20) / ts_mean(abs(returns) * volume, 20)) | abandon | 0.527 | 32.7 | 0.0074 | 0.160 | -0.107 | 0.527 |
| s500-c1-r002 | 1 | 指数波动率状态反转：SPY 近期已实现波动率抬升后，市场前瞻收益趋于回稳而非继续恶化 | safe_div(ts_std_dev(returns, 20), ts_std_dev(returns, 120)) | abandon | 0.489 | 9.7 | 0.0009 | 0.707 | 0.920 | -0.118 |
| s500-c1-r005 | 0 | Index-level volatility shock overreaction: SPY realized-vol scaling predicts short-horizon index rebound | safe_div(ts_std_dev(returns, 5), ts_std_dev(returns, 63)) * safe_div(ts_mean(close, 5), ts_mean(close, 251)) | abandon | 0.486 | 30.1 | 0.0039 | 0.028 | -0.160 | -0.175 |
| s500-c6-r003 | 0 | Post-stress repair: index position near its own multi-month range low with elevated volume predicts higher forward index returns | -1 * ts_zscore(safe_div(ts_sum(returns, 252), safe_div(ts_mean(volume, 20), ts_mean(volume, 252))), 252) | abandon | 0.471 | 16.6 | -0.0023 | -0.128 | -0.740 | 0.471 |
| s500-c6-r007 | 0 | Volatility-State Compression of Forward Return | -safe_div((high - low) * ts_mean(volume, 5), ts_std_dev(ts_returns(returns, 1), 63) + ts_std_dev(ts_returns(close, 1), 5)) | optimize | 0.443 | 48.2 | 0.0102 | -0.118 | -0.563 | 0.369 |
| s500-c6-r002 | 1 | 市场状态门槛：个股反转信号只在指数波动偏高时生效（SPY状态过滤） | ts_percentage(ts_std_dev(returns, 21), 252, 0.9) | abandon | 0.429 | 9.5 | 0.0001 | 0.744 | -0.081 | -0.175 |
| s500-c2-r001 | 0 | 市场指数实现波动率处于自身高位时，随后短周期指数收益偏低（风险状态调节） | ts_zscore(ts_std_dev(returns, 60), 252) + 0 * ts_count_nans(returns, 252) | abandon | 0.410 | 5.5 | -0.0014 | -0.443 | 1.979 | 0.042 |
| s500-c2-r003 | 1 | 市场级波动状态与短期趋势延续：SPY 已实现波动相对其自身季度常态的扩张比 | safe_div(ts_mean(abs(returns), 5), ts_mean(abs(returns), 63)) | abandon | 0.388 | 20.2 | -0.0001 | 0.578 | -0.023 | -0.232 |
| s500-c2-r003 | 0 | 市场级波动状态与短期趋势延续：SPY 已实现波动相对其自身季度常态的扩张比 | safe_div(ts_mean(abs(returns), 10), ts_mean(abs(returns), 63)) | abandon | 0.388 | 20.2 | -0.0001 | 0.578 | -0.023 | -0.232 |
| camp-c3-r004 | 1 | Index time-series momentum conditioned on range position | ts_bollinger_position(close, 120, 2) * ts_returns(returns, 63) * safe_div(ts_max(high, 120), ts_min(low, 120)) | abandon | 0.388 | 150.3 | 0.0019 | 0.242 | 0.216 | 0.388 |
| 20261101-sysv1-campaign | 1 | Index time-series momentum conditioned on range position | ts_bollinger_position(close, 120, 2) * ts_returns(returns, 63) * safe_div(ts_max(high, 120), ts_min(low, 120)) | abandon | 0.388 | 150.3 | 0.0019 | 0.242 | 0.216 | 0.388 |
| s500-c1-r005 | 2 | Index-level volatility shock overreaction: SPY realized-vol scaling predicts short-horizon index rebound | safe_div(ts_std_dev(returns, 21), ts_std_dev(returns, 63)) * safe_div(abs(close - ts_mean(close, 21)), ts_std_dev(close, 21)) | abandon | 0.381 | 32.2 | 0.0017 | -0.024 | -1.135 | -0.205 |
| s500-c6-r007 | 4 | Volatility-State Compression of Forward Return | -ts_std_dev(returns, 5) * ts_zscore(safe_div(ts_range(safe_div(high - low, close), 21), ts_mean(volume, 21)), 63) | abandon | 0.369 | 43.9 | 0.0010 | 0.298 | -0.449 | 0.369 |
| s500-c2-r006 | 2 | Aggregate index volume shock relative to its own baseline as a market-level reversal signal | -(ts_zscore(safe_div(ts_mean(volume, 5), ts_mean(volume, 60)), 120) * ts_zscore(safe_div(close, ts_mean(close, 60)), 120) * ts_zscore(returns, 120)) | abandon | 0.368 | 176.5 | -0.0047 | -0.819 | -0.096 | 0.336 |
| s500-c6-r003 | 3 | Post-stress repair: index position near its own multi-month range low with elevated volume predicts higher forward index returns | -1 * ts_bollinger_position(ts_sum(returns, 60), 252, 2.0) * ts_zscore(safe_div(volume, ts_mean(volume, 120)), 252) | optimize | 0.362 | 112.9 | -0.0031 | -0.168 | -1.067 | 0.338 |
| s500-c3-r002 | 0 | 个体波动率相对市场波动的放大（横截面 beta 式风险传导）预示短期收益下修 | -1 * safe_div(ts_std_dev(returns, 5), ts_std_dev(returns, 63)) | abandon | 0.357 | 68.8 | 0.0030 | 0.310 | -0.223 | 0.357 |
| s500-c3-r001 | 1 | Index volatility regime conditioning for single-asset exposure | -1 * safe_div(ts_std_dev(returns, 5), ts_std_dev(returns, 60)) | abandon | 0.355 | 68.9 | 0.0028 | 0.291 | -0.258 | 0.355 |
| s500r-c7-r001 | 2 | 指数趋势/回撤状态作为市场择时的条件信号 | safe_div(ts_delta(close, 200), ts_mean(close, 200)) * safe_div(ts_sum(returns, 21), ts_std_dev(returns, 21)) | abandon | 0.349 | 6.3 | 0.0040 | -0.148 | 1.220 | 0.169 |
| 20261101-sysv1-campaign | 1 | Accumulated distribution carry over the window versus its own norm as a realized cash-flow clock | ts_zscore(ts_mean(safe_div(safe_div(returns, returns), safe_div(close, ts_mean(close, 60))), 60), 120) | abandon | 0.340 | 7.0 | 0.0021 | 0.341 | 0.803 | 0.270 |
| camp-c1-r001 | 1 | Accumulated distribution carry over the window versus its own norm as a realized cash-flow clock | ts_zscore(ts_mean(safe_div(safe_div(returns, returns), safe_div(close, ts_mean(close, 60))), 60), 120) | abandon | 0.340 | 7.0 | 0.0021 | 0.341 | 0.803 | 0.270 |
| s500-c5-r006 | 2 | 市场实现波动抬升作为风险厌恶状态调节变量 | safe_div(ts_std_dev(returns, 60), ts_std_dev(returns, 20)) | abandon | 0.339 | 31.6 | 0.0012 | -0.051 | 0.136 | -0.233 |
| s500-c6-r004 | 2 | 市场级已实现波动的风险补偿：指数区间波动放大后，后续市场收益倾向走弱 | -1 * safe_div(ts_std_dev(returns, 20), ts_mean(ts_std_dev(returns, 20), 120)) | abandon | 0.339 | 6.9 | 0.0033 | -0.079 | -1.558 | 0.339 |
| s500-c3-r004 | 1 | 指数波动率状态抬升：短期已实现波动率相对中期的标准化偏离与后续指数收益负相关 | -1 * safe_div(ts_std_dev(returns, 21), ts_std_dev(returns, 63)) | abandon | 0.334 | 9.1 | 0.0017 | 0.048 | -0.972 | 0.334 |
| s500-c3-r002 | 1 | 个体波动率相对市场波动的放大（横截面 beta 式风险传导）预示短期收益下修 | -1 * safe_div(ts_std_dev(returns, 20), ts_std_dev(returns, 63)) | abandon | 0.325 | 9.2 | 0.0017 | 0.036 | -0.955 | 0.325 |
| camp-c3-r003 | 1 | Unusually low recent realized index volatility precedes higher short-horizon index returns | 0 - ts_zscore(ts_mean(abs(returns), 5), 60) | abandon | 0.325 | 72.4 | 0.0036 | 0.049 | -0.605 | 0.325 |
| 20261101-sysv1-campaign | 1 | Unusually low recent realized index volatility precedes higher short-horizon index returns | 0 - ts_zscore(ts_mean(abs(returns), 5), 60) | abandon | 0.325 | 72.4 | 0.0036 | 0.049 | -0.605 | 0.325 |
| s500-c4-r006 | 0 | Volatility-scaled index exposure: inverse of SPY realized short-window variance | ts_scale(safe_div(1.0, ts_std_dev(returns, 20)), 20, 1.0) + 0.0 * ts_returns(returns, 1) + 0.0 * ts_mean(ts_returns(returns, 1), 20) | abandon | 0.322 | 40.8 | 0.0027 | -0.191 | -0.322 | 0.218 |
| s500-c1-r005 | 1 | Index-level volatility shock overreaction: SPY realized-vol scaling predicts short-horizon index rebound | safe_div(ts_std_dev(returns, 5), ts_std_dev(returns, 21)) * safe_div(close, ts_mean(close, 63)) | abandon | 0.317 | 32.0 | 0.0015 | 0.105 | -0.239 | -0.246 |
| s500-c2-r002 | 0 | Market-state regime: index trend scaled by realized volatility | safe_div(ts_returns(close, 60), ts_ir(returns, 60)) * safe_div(ts_mean(high - low, 20), ts_mean(high - low, 60)) | abandon | 0.316 | 40.5 | 0.0013 | 0.083 | 0.134 | 0.190 |
| s500-c5-r006 | 0 | 市场实现波动抬升作为风险厌恶状态调节变量 | 0 - safe_div(ts_std_dev(returns, 20), ts_std_dev(returns, 60)) | abandon | 0.310 | 9.4 | 0.0015 | 0.018 | -0.818 | 0.310 |
| s500-c6-r007 | 3 | Volatility-State Compression of Forward Return | -ts_std_dev(returns, 5) * (1 + safe_div(safe_div(high - low, close) * ts_mean(volume, 5), ts_mean(volume, 63))) | abandon | 0.307 | 56.1 | 0.0107 | 0.156 | -1.042 | 0.307 |
| s500-c6-r003 | 1 | Post-stress repair: index position near its own multi-month range low with elevated volume predicts higher forward index returns | -1 * ts_zscore(ts_min(returns, 60), 252) * ts_zscore(safe_div(volume, ts_mean(volume, 20)), 252) | abandon | 0.301 | 17.5 | 0.0019 | -0.088 | -0.902 | 0.301 |
| s500-c2-r001 | 1 | 市场指数实现波动率处于自身高位时，随后短周期指数收益偏低（风险状态调节） | -1 * ts_zscore(ts_std_dev(returns, 20), 252) | abandon | 0.299 | 23.3 | 0.0036 | 0.095 | -1.973 | 0.299 |
| s500r-c4-r001 | 0 | SPY realized-volatility regime as a conditional drag on forward index returns | ts_zscore(ts_std_dev(returns, 20), 120) * (1 + ts_zscore(volume, 60)) | optimize | 0.294 | 15.0 | -0.0010 | -0.052 | 0.049 | 0.102 |
| camp-c3-r002 | 1 | 指数波动率长期分位：市场状态的风险负载信号 | -1 * ts_bollinger_position(ts_std_dev(returns, 10), 250, 2) | abandon | 0.289 | 39.5 | 0.0035 | 0.490 | -2.138 | 0.289 |
| 20261101-sysv1-campaign | 1 | 指数波动率长期分位：市场状态的风险负载信号 | -1 * ts_bollinger_position(ts_std_dev(returns, 10), 250, 2) | abandon | 0.289 | 39.5 | 0.0035 | 0.490 | -2.138 | 0.289 |
| s500-c1-r004 | 1 | 指数波动状态：市场波动相对长期常态抬升后，近端收益倾向走弱 | -safe_div(ts_std_dev(returns, 21), ts_std_dev(returns, 252)) | abandon | 0.288 | 5.9 | 0.0031 | -0.270 | -1.778 | 0.288 |
| s500-c1-r004 | 2 | 指数波动状态：市场波动相对长期常态抬升后，近端收益倾向走弱 | -ts_zscore(ts_std_dev(returns, 21), 252) | optimize | 0.286 | 22.6 | 0.0037 | 0.105 | -1.721 | 0.286 |
| s500-c2-r008 | 0 | Compression-then-expansion: narrow index volatility band precedes a volatility-risk-premium return | -1 * ts_zscore(ts_std_dev(returns, 21), 252) | abandon | 0.286 | 22.6 | 0.0037 | 0.105 | -1.721 | 0.286 |
| s500-c1-r008 | 0 | 大盘方差风险溢价：SPY 短期已实现波动偏高预示后续低收益 | -1 * ts_zscore(ts_std_dev(returns, 21), 252) | abandon | 0.286 | 22.6 | 0.0037 | 0.105 | -1.721 | 0.286 |
| s500-c2-r007 | 2 | 指数波动收缩后延续：温和低波状态下的漂移 | (-1.0) * ts_zscore(ts_std_dev(returns, 20), 250) | abandon | 0.286 | 23.3 | 0.0035 | 0.119 | -2.111 | 0.286 |
| s500-c2-r007 | 0 | 指数波动收缩后延续：温和低波状态下的漂移 | 0.0 + (-1.0) * ts_zscore(ts_std_dev(returns, 20), 250) | abandon | 0.286 | 23.3 | 0.0035 | 0.119 | -2.111 | 0.286 |
| s500-c2-r007 | 1 | 指数波动收缩后延续：温和低波状态下的漂移 | (-1.0) * ts_zscore(ts_std_dev(returns, 20), 250) / (1.0 + abs(ts_zscore(ts_std_dev(returns, 20), 250))) | abandon | 0.286 | 23.3 | 0.0035 | 0.119 | -2.111 | 0.286 |
| s500-c7-r004 | 1 | Index stress regime: high realized dispersion plus elevated relative volume precedes weaker broad-market forward returns | - (ts_scale(ts_std_dev(returns, 20), 252) * ts_scale(safe_div(ts_mean(volume, 5), ts_mean(volume, 60)), 252)) | abandon | 0.285 | 8.2 | -0.0001 | -0.693 | -0.711 | 0.285 |
| s500r-c7-r001 | 0 | 指数趋势/回撤状态作为市场择时的条件信号 | safe_div(ts_delta(close, 200), ts_mean(close, 200)) * ts_sum(returns, 21) | abandon | 0.268 | 7.4 | 0.0018 | 0.036 | 0.720 | 0.162 |
| s500-c1-r007 | 0 | 资金效率恶化：成交额-收益耦合强度抬升后的短期弱市倾向 | -(ts_mean(returns * volume, 20) / ts_median(returns * volume, 250)) | abandon | 0.266 | 83.9 | 0.0012 | 0.505 | -0.580 | 0.266 |
| s500-c1-r002 | 0 | 指数波动率状态反转：SPY 近期已实现波动率抬升后，市场前瞻收益趋于回稳而非继续恶化 | ts_zscore(ts_std_dev(returns, 20), 120) | abandon | 0.266 | 11.0 | -0.0012 | -0.146 | 1.063 | 0.071 |
| s500r-c4-r001 | 1 | SPY realized-volatility regime as a conditional drag on forward index returns | ts_zscore(ts_std_dev(returns, 20), 120) * (1 + ts_std_dev(safe_div(volume, ts_mean(volume, 60)), 20)) | abandon | 0.266 | 11.0 | -0.0012 | -0.146 | 1.063 | 0.071 |
| s500-c7-r004 | 0 | Index stress regime: high realized dispersion plus elevated relative volume precedes weaker broad-market forward returns | - (ts_scale(ts_std_dev(returns, 20), 252) + ts_scale(safe_div(ts_mean(volume, 5), ts_mean(volume, 60)), 252)) | abandon | 0.264 | 60.6 | 0.0004 | 0.177 | 0.264 | 0.264 |
| s500r-c4-r001 | 2 | SPY realized-volatility regime as a conditional drag on forward index returns | (-1) * ts_zscore(ts_std_dev(returns, 20), 120) / (1 + abs(ts_zscore(volume, 60))) | optimize | 0.246 | 55.4 | 0.0038 | 0.265 | -0.287 | 0.246 |
| s500-c5-r004 | 0 | 指数级波动率抬升后的短期反转：SPY已实现波动偏高时未来收益偏低 | -1 * (ts_bollinger_width(returns, 20, 2.0) + safe_div(ts_range(high, 20) - ts_range(low, 20), ts_mean(close, 20))) | abandon | 0.245 | 19.8 | 0.0001 | -0.907 | 0.830 | 0.245 |
| s500-c3-r004 | 1 | Index trend gap as a multi-week regime descriptor for equity risk exposure | safe_div(close, ts_mean(close, 126)) * safe_div(returns, ts_mean(returns, 126)) | abandon | 0.243 | 202.1 | -0.0073 | -0.420 | -0.337 | 0.170 |
| s500r-c7-r001 | 1 | 指数趋势/回撤状态作为市场择时的条件信号 | safe_div(close - ts_mean(close, 200), ts_mean(close, 200)) * ts_sum(returns, 21) | abandon | 0.241 | 5.8 | -0.0018 | -0.366 | 1.782 | -0.056 |
| 20261101-sysv1-campaign | 0 | 指数波动率长期分位：市场状态的风险负载信号 | -1 * ts_zscore(ts_std_dev(returns, 10), 250) | abandon | 0.235 | 39.5 | 0.0030 | 0.598 | -1.519 | 0.235 |
| camp-c3-r002 | 0 | 指数波动率长期分位：市场状态的风险负载信号 | -1 * ts_zscore(ts_std_dev(returns, 10), 250) | abandon | 0.235 | 39.5 | 0.0030 | 0.598 | -1.519 | 0.235 |
| camp-c3-r004 | 0 | Index time-series momentum conditioned on range position | safe_div(close, ts_max(high, 120)) * safe_div(close, ts_min(low, 120)) * ts_returns(returns, 63) | abandon | 0.230 | 162.1 | 0.0008 | 0.259 | -0.103 | 0.230 |
| 20261101-sysv1-campaign | 0 | Index time-series momentum conditioned on range position | safe_div(close, ts_max(high, 120)) * safe_div(close, ts_min(low, 120)) * ts_returns(returns, 63) | abandon | 0.230 | 162.1 | 0.0008 | 0.259 | -0.103 | 0.230 |
| s500-c2-r003 | 4 | 市场级波动状态与短期趋势延续：SPY 已实现波动相对其自身季度常态的扩张比 | ts_mean(abs(returns), 10) - ts_mean(abs(returns), 63) | abandon | 0.229 | 28.9 | -0.0014 | -0.149 | 0.558 | 0.063 |
| s500-c1-r004 | 0 | 指数波动状态：市场波动相对长期常态抬升后，近端收益倾向走弱 | -safe_div(ts_std_dev(returns, 21), ts_mean(ts_std_dev(returns, 252), 21)) | abandon | 0.229 | 5.8 | 0.0030 | -0.291 | -1.715 | 0.229 |
| s500-c5-r004 | 4 | Volume-response asymmetry in SPY: how much the index moved per unit of dollar volume on down days predicts lower forward returns | -1 * ts_mean(safe_div(0.5 * (abs(returns) - returns), volume * close), 21) | abandon | 0.220 | 19.8 | -0.0001 | -0.873 | 0.824 | 0.220 |
| s500-c5-r004 | 0 | Volume-response asymmetry in SPY: how much the index moved per unit of dollar volume on down days predicts lower forward returns | -1 * ts_mean(abs(returns) / (close * volume), 21) | abandon | 0.220 | 19.8 | -0.0001 | -0.873 | 0.824 | 0.220 |
| s500-c6-r002 | 0 | 市场状态门槛：个股反转信号只在指数波动偏高时生效（SPY状态过滤） | -1 * ts_returns(returns, 5) * (1 + ts_zscore(ts_std_dev(returns, 21), 252)) | abandon | 0.219 | 11.7 | 0.0003 | 0.122 | 0.030 | 0.030 |
| s500-c3-r004 | 0 | 指数波动率状态抬升：短期已实现波动率相对中期的标准化偏离与后续指数收益负相关 | -1 * ts_zscore(ts_std_dev(returns, 21), 63) | abandon | 0.217 | 8.3 | 0.0013 | 0.133 | -0.589 | 0.217 |
| 20261101-sysv1-campaign | 1 | Index-level downside volatility asymmetry predicts weaker forward index returns | ts_std_dev(abs(returns), 60) - ts_std_dev(returns, 60) | abandon | 0.213 | 10.6 | 0.0107 | -0.220 | -1.319 | 0.213 |
| camp-c1-r003 | 1 | Index-level downside volatility asymmetry predicts weaker forward index returns | ts_std_dev(abs(returns), 60) - ts_std_dev(returns, 60) | abandon | 0.213 | 10.6 | 0.0107 | -0.220 | -1.319 | 0.213 |
| s500-c1-r008 | 1 | 大盘方差风险溢价：SPY 短期已实现波动偏高预示后续低收益 | -1 * safe_div(ts_std_dev(returns, 21), ts_std_dev(returns, 252)) | abandon | 0.185 | 62.3 | -0.0000 | 0.463 | 0.031 | 0.185 |
| s500-c2-r001 | 0 | 市场层波动 regime 水平与短期未来收益 | -ts_zscore(ts_std_dev(returns, 20), 60) | abandon | 0.180 | 8.7 | 0.0013 | 0.110 | -0.501 | 0.180 |
| 20261101-sysv1-campaign | 0 | Unusually low recent realized index volatility precedes higher short-horizon index returns | 0 - ts_zscore(ts_std_dev(returns, 10), 60) | abandon | 0.175 | 45.8 | 0.0018 | 0.217 | -1.217 | 0.175 |
| camp-c3-r003 | 0 | Unusually low recent realized index volatility precedes higher short-horizon index returns | 0 - ts_zscore(ts_std_dev(returns, 10), 60) | abandon | 0.175 | 45.8 | 0.0018 | 0.217 | -1.217 | 0.175 |
| s500-c3-r001 | 0 | Index volatility regime conditioning for single-asset exposure | -1 * safe_div(ts_std_dev(returns, 20), ts_std_dev(returns, 250)) | abandon | 0.175 | 62.1 | -0.0001 | 0.501 | 0.287 | 0.175 |
| s500-c5-r004 | 2 | 指数级波动率抬升后的短期反转：SPY已实现波动偏高时未来收益偏低 | -1 * (ts_zscore(ts_std_dev(returns, 10), 60) + safe_div(ts_range(high, 20) - ts_range(low, 20), ts_mean(close, 20))) | abandon | 0.173 | 45.8 | 0.0018 | 0.209 | -1.198 | 0.173 |
| s500-c2-r008 | 2 | Compression-then-expansion: narrow index volatility band precedes a volatility-risk-premium return | -1 * ts_zscore(ts_std_dev(returns, 63), 252) | abandon | 0.173 | 11.7 | 0.0016 | 0.451 | -1.786 | 0.173 |
| s500-c4-r004 | 1 | Volatile breaks below a long-run index reference level precede further weakness | (close - ts_ema(close, 120)) * safe_div(ts_mean(volume, 20), volume) / safe_div(ts_std_dev(returns, 20), ts_median(ts_std_dev(returns, 120), 60)) | optimize | 0.172 | 15.0 | 0.0021 | -0.397 | -0.117 | 0.172 |
| camp-c4-r001 | 0 | Index volatility term-structure stress: short-vol over long-vol predicts negative forward returns | -1 * safe_div(ts_std_dev(returns, 10), ts_std_dev(returns, 60)) | abandon | 0.172 | 42.6 | 0.0015 | 0.251 | -0.895 | 0.172 |
| 20261101-sysv1-campaign | 0 | SPY volatility-regime signal: expanding recent realized volatility predicts weaker forward market returns | -1 * safe_div(ts_std_dev(returns, 10), ts_std_dev(returns, 60)) | abandon | 0.172 | 42.6 | 0.0015 | 0.251 | -0.895 | 0.172 |
| camp-c4-r003 | 0 | SPY volatility-regime signal: expanding recent realized volatility predicts weaker forward market returns | -1 * safe_div(ts_std_dev(returns, 10), ts_std_dev(returns, 60)) | abandon | 0.172 | 42.6 | 0.0015 | 0.251 | -0.895 | 0.172 |
| camp-c4-r003 | 1 | SPY volatility-regime signal: expanding recent realized volatility predicts weaker forward market returns | -1 * (safe_div(ts_std_dev(returns, 10), ts_std_dev(returns, 60)) - 1) | abandon | 0.172 | 42.6 | 0.0015 | 0.251 | -0.895 | 0.172 |
| 20261101-sysv1-campaign | 1 | SPY volatility-regime signal: expanding recent realized volatility predicts weaker forward market returns | -1 * (safe_div(ts_std_dev(returns, 10), ts_std_dev(returns, 60)) - 1) | abandon | 0.172 | 42.6 | 0.0015 | 0.251 | -0.895 | 0.172 |
| s500-c5-r004 | 1 | 指数级波动率抬升后的短期反转：SPY已实现波动偏高时未来收益偏低 | -1 * ts_zscore(ts_std_dev(returns, 10), 60) - safe_div(ts_range(high, 10) - ts_range(low, 10), ts_mean(close, 10)) | abandon | 0.169 | 45.8 | 0.0018 | 0.207 | -1.190 | 0.169 |
| 20261101-sysv1-campaign | 0 | Index-level downside volatility asymmetry predicts weaker forward index returns | -1 * ts_std_dev(returns, 60) + ts_std_dev(returns * safe_div(returns, abs(returns)), 60) | abandon | 0.163 | 12.4 | 0.0102 | -0.206 | -1.324 | 0.163 |
_showing top 100 of 156 backtests by IS Sharpe; the full history is in `returns.json`_

## Summary

- backtests: 156, median IS Sharpe 0.255, p90 0.745
- best IS Sharpe 1.204: `-ts_bollinger_position(close, 20, 2.0) * ts_std_dev(returns, 20) * ts_range(high, 20) * ts_range(low, 20) * safe_div(volume, ts_mean(volume, 20))`
- share of expressions with OOS Sharpe > 0: 60.1% (n=138)
