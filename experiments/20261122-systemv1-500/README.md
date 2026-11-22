# Published results: `systemv1-500`

- runs: `s500-c1-r001`, `s500-c1-r002`, `s500-c1-r003`, `s500-c1-r004`, `s500-c1-r005`, `s500-c1-r006`, `s500-c1-r007`, `s500-c2-r001`, `s500-c2-r002`, `s500-c2-r003`, `s500-c2-r004`, `s500-c2-r005`, `s500-c2-r006`, `s500-c2-r007`, `s500-c3-r001`, `s500-c3-r002`, `s500-c3-r003`, `s500-c3-r004`, `s500-c3-r005`, `s500-c3-r006`, `s500-c4-r001`, `s500-c4-r002`, `s500-c4-r003`, `s500-c4-r004`, `s500-c4-r005`, `s500-c4-r006`, `s500-c4-r007`, `s500-c5-r001`, `s500-c5-r002`, `s500-c5-r003`, `s500-c5-r004`, `s500-c5-r005`, `s500-c5-r006`, `s500-c6-r001`, `s500-c6-r002`, `s500-c6-r003`, `s500-c6-r004`, `s500-c6-r005`, `s500-c6-r006`, `s500-c6-r007`, `s500-c7-r001`, `s500-c7-r002`, `s500-c7-r003`, `s500-c7-r004`, `s500-c7-r005`, `s500-c7-r006`, `s500-c7-r007`
- evaluated expressions: 554 (525 unique canonical forms)
- display figures: 60 (every evaluated expression unless --top is set)
- data isolation: the optimisation loop and the reviewer saw in-sample only; OOS/holdout are display-only and were never fed back

## Summary

| run_id | expression | sharpe_is | turnover_is | rank_ic_is | sharpe_oos | sharpe_holdout | decision |
|---|---|---|---|---|---|---|---|
| s500-c7-r003 | -1 * ts_bollinger_position(safe_div(close - low, safe_div(high - low, 1)), 20, 2.0) | 2.21 | 94.64 | 0.02042 | 0.15 | 0.6288 | optimize |
| s500-c6-r005 | -1 * ts_zscore(ts_mean(safe_div(close - low, high - low), 5), 60) | 2.164 | 79.34 | 0.02096 | -0.03059 | 0.08762 | optimize |
| s500-c6-r005 | -1 * ts_mean(safe_div(close - low, high - low), 10) | 1.683 | 53.74 | 0.01493 | 0.1214 | -0.4495 | optimize |
| s500-c4-r002 | -1 * ts_mean(safe_div(close - low, high - low), 10) | 1.683 | 53.74 | 0.01493 | 0.1214 | -0.4495 | optimize |
| s500-c4-r001 | -1 * safe_div(volume, ts_mean(volume, 20)) * ts_returns(close, 1) | 1.425 | 94.65 | 0.01563 | 0.9132 | 0.6384 | optimize |
| s500-c5-r004 | -1 * safe_div(close - ts_min(close, 3), ts_mean(close, 10)) | 1.38 | 74.18 | 0.02025 | 0.4341 | -0.1104 | accept |
| s500-c4-r004 | -1 * ts_mean(safe_div(close - ts_min(low, 10), ts_max(high, 10) - ts_min(low, 10)), 3) | 1.333 | 44.42 | 0.01311 | 0.1008 | 0.3946 | optimize |
| s500-c6-r007 | -safe_div(ts_zscore(close, 10), ts_std_dev(ts_zscore(close, 10), 21)) | 1.322 | 42.61 | 0.01285 | 0.1148 | 0.5911 | accept |
| s500-c4-r004 | -1 * safe_div(close - ts_max(high, 20), ts_max(high, 20) - ts_min(low, 20)) | 1.304 | 86.31 | 0.00852 | 0.04816 | -0.1649 | optimize |
| s500-c5-r005 | safe_div(ts_std_dev(close, 20), ts_std_dev(close, 60)) * safe_div(close - low, high - low) * ts_zscore(volume, 20) | 1.285 | 126.9 | 0.008966 | 0.385 | 1.652 | optimize |
| s500-c7-r006 | -1 * ts_zscore((ts_returns(close, 1) - abs(ts_returns(close, 1))) * safe_div(volume, ts_mean(volume, 63)), 21) | 1.281 | 44.67 | 0.01028 | 0.1579 | 0.6273 | abandon |
| s500-c4-r001 | -1 * safe_div(ts_returns(close, 3), ts_std_dev(ts_returns(close, 1), 20)) | 1.281 | 66.28 | 0.01178 | 0.1979 | 0.5682 | optimize |
| s500-c4-r003 | 0 - (ts_returns(close, 5) * safe_div(ts_mean(volume, 5), ts_mean(volume, 60))) | 1.277 | 85.2 | 0.01171 | 0.2574 | 0.7443 | optimize |
| s500-c3-r002 | 0 - ts_returns(close, 5) * safe_div(ts_mean(volume, 5), ts_mean(volume, 60)) | 1.277 | 85.2 | 0.01171 | 0.2574 | 0.7443 | optimize |
| s500-c4-r001 | -1 * ts_sum(ts_returns(close, 1), 5) | 1.272 | 52.46 | 0.0113 | 0.08533 | 0.8013 | abandon |
| s500-c7-r001 | -1 * ts_sum(ts_returns(close, 1, 1), 5) | 1.272 | 52.46 | 0.0113 | 0.08533 | 0.8013 | abandon |
| s500-c3-r001 | -1 * ts_sum(ts_returns(close, 1, 0), 5) | 1.272 | 52.46 | 0.0113 | 0.08533 | 0.8013 | abandon |
| s500-c7-r007 | -1 * ts_mean(ts_returns(close, 1), 5) | 1.272 | 52.46 | 0.0113 | 0.08533 | 0.8013 | abandon |
| s500-c6-r003 | -1 * ts_sum(ts_returns(close, 1), 5) | 1.272 | 52.46 | 0.0113 | 0.08533 | 0.8013 | abandon |
| s500-c5-r003 | -1 * ts_sum(ts_returns(close, 1), 5) | 1.272 | 52.46 | 0.0113 | 0.08533 | 0.8013 | abandon |
| s500-c4-r007 | -1 * ts_mean(ts_delta(close, 1), 5) | 1.267 | 46.89 | 0.01401 | 0.3014 | 0.7739 | optimize |
| s500-c4-r003 | 0 - ts_bollinger_position(close, 10, 2.0) | 1.261 | 44 | 0.01276 | 0.1477 | 0.6313 | optimize |
| s500-c6-r003 | -1 * safe_div(ts_sum(ts_returns(close, 1), 5), ts_std_dev(ts_returns(close, 1), 21)) | 1.26 | 52.29 | 0.01127 | 0.09005 | 0.7761 | abandon |
| s500-c2-r003 | -ts_returns(close, 5, 1) | 1.254 | 52.43 | 0.0113 | 0.07731 | 0.7732 | optimize |
| s500-c4-r001 | -1 * ts_returns(close, 5) | 1.254 | 52.43 | 0.0113 | 0.07731 | 0.7732 | optimize |
| s500-c7-r007 | -1 * ts_returns(close, 5) | 1.254 | 52.43 | 0.0113 | 0.07731 | 0.7732 | optimize |
| s500-c4-r007 | -1 * ts_returns(close, 5) | 1.254 | 52.43 | 0.0113 | 0.07731 | 0.7732 | optimize |
| s500-c2-r003 | 0 - ts_returns(close, 5, 1) | 1.254 | 52.43 | 0.0113 | 0.07731 | 0.7732 | optimize |
| s500-c1-r005 | -1 * ts_returns(close, 5) | 1.254 | 52.43 | 0.0113 | 0.07731 | 0.7732 | optimize |
| s500-c5-r004 | -1 * ts_returns(close, 5) | 1.254 | 52.43 | 0.0113 | 0.07731 | 0.7732 | abandon |
| s500-c7-r003 | -1 * ts_returns(close, 5, 0) | 1.254 | 52.43 | 0.0113 | 0.07731 | 0.7732 | optimize |
| s500-c7-r002 | -1 * ts_returns(close, 5) | 1.254 | 52.43 | 0.0113 | 0.07731 | 0.7732 | optimize |
| s500-c4-r003 | 0 - ts_zscore(close, 10) | 1.252 | 44.01 | 0.01266 | 0.1468 | 0.6074 | optimize |
| s500-c6-r007 | -ts_zscore(close, 10) | 1.252 | 44.01 | 0.01266 | 0.1468 | 0.6074 | accept |
| s500-c4-r001 | safe_div(volume, ts_mean(volume, 20)) * -1 * ts_returns(close, 5) | 1.242 | 52.29 | 0.01127 | 0.09377 | 0.7552 | abandon |
| s500-c2-r002 | -ts_returns(close, 5) * ts_extreme_ratio(volume, 20) * safe_div(high - low, close) | 1.242 | 52.29 | 0.01127 | 0.09377 | 0.7552 | optimize |
| s500-c2-r002 | -(ts_returns(close, 5) * ts_extreme_ratio(volume, 20)) * safe_div(high - low, ts_std_dev(ts_returns(close, 1), 20)) | 1.241 | 52.27 | 0.01127 | 0.09251 | 0.7581 | optimize |
| s500-c2-r002 | -(ts_returns(close, 5) * ts_extreme_ratio(volume, 20) * safe_div(high - low, ts_std_dev(ts_returns(close, 1), 20))) | 1.241 | 52.27 | 0.01127 | 0.09251 | 0.7581 | abandon |
| s500-c4-r006 | -1.0 * safe_div(ts_returns(close, 5), ts_std_dev(ts_returns(close, 1), 20)) | 1.241 | 52.27 | 0.01127 | 0.09251 | 0.7581 | abandon |
| s500-c2-r005 | ts_mean(ts_returns(open, 1, 1) - ts_returns(close, 1, 1), 21) / (1 + ts_std_dev(ts_returns(open, 1, 1) - ts_returns(close, 1, 1), 63)) | 1.226 | 95.33 | 0.01582 | 0.6044 | 1.472 | abandon |
| s500-c3-r003 | -1 * safe_div(safe_div(ts_mean(volume, 21) * ts_mean(close, 21), ts_mean(cap, 21)), ts_mean(safe_div(volume, cap), 21)) | 1.221 | 0.8851 | 0.004159 | 0.7744 | 0.6219 | abandon |
| s500-c3-r003 | -1 * safe_div(ts_mean(safe_div(high - low, close), 5), ts_mean(safe_div(high - low, close), 120)) * ts_returns(close, 5) | 1.217 | 84.33 | 0.01125 | 0.2828 | 0.7066 | optimize |
| s500-c2-r005 | ts_mean(ts_returns(open, 1, 1) - ts_returns(close, 1, 1), 63) | 1.215 | 90.84 | 0.01297 | -0.04424 | 0.9141 | abandon |
| s500-c1-r005 | -1 * ts_mean(close, 5) / ts_mean(close, 6) + 1 | 1.212 | 58.49 | 0.009306 | 0.08582 | 0.9127 | optimize |
| s500-c7-r002 | 1 - safe_div(close - ts_min(low, 63), ts_max(high, 63) - ts_min(low, 63)) | 1.208 | 73.75 | 0.007824 | 0.1937 | 0.483 | abandon |
| s500-c7-r004 | 1 - ts_scale(safe_div(close - ts_min(low, 20), ts_max(high, 20) - ts_min(low, 20)), 20) | 1.174 | 38.01 | 0.01167 | 0.1465 | 0.5481 | accept |
| s500-c7-r004 | - ts_scale(safe_div(close - ts_min(low, 20), ts_max(high, 20) - ts_min(low, 20)), 20) | 1.174 | 38.01 | 0.01167 | 0.1465 | 0.5481 | optimize |
| s500-c4-r004 | -1 * safe_div(close - ts_min(low, 10), ts_max(high, 10) - ts_min(low, 10)) * (1 - ts_returns(close, 5)) | 1.168 | 38.48 | 0.01094 | 0.1147 | 0.6083 | abandon |
| s500-c4-r003 | 0 - (ts_ir(ts_returns(close, 1), 10) * safe_div(ts_mean(volume, 10), ts_mean(volume, 60))) | 1.165 | 57.77 | 0.01139 | 0.1913 | 0.4323 | abandon |
| s500-c6-r003 | -1 * ts_mean(ts_sum(ts_returns(close, 1), 3), 5) | 1.157 | 44.95 | 0.009784 | 0.1687 | 0.6501 | abandon |
| s500-c6-r004 | -safe_div(ts_range(high, 20), ts_median(close, 20)) * safe_div(close - ts_min(low, 20), ts_range(high, 20)) | 1.148 | 43.38 | 0.01984 | 0.3654 | -0.5108 | optimize |
| s500-c1-r001 | -1 * (safe_div(close - ts_ema(close, 20), ts_std_dev(close, 20)) + safe_div(high - low, ts_mean(high - low, 20))) | 1.143 | 75.44 | 0.009331 | 0.3137 | 0.4302 | optimize |
| s500-c7-r003 | -1 * ts_mean(safe_div(close - low, safe_div(high - low, 1)), 20) | 1.137 | 33.67 | 0.01041 | 0.08096 | -0.3902 | optimize |
| s500-c4-r002 | -1 * ts_mean(safe_div(close - low, high - low), 20) | 1.137 | 33.67 | 0.01041 | 0.08096 | -0.3902 | optimize |
| s500-c6-r007 | -ts_zscore(ts_delta(close, 5), 21) | 1.09 | 52.46 | 0.009327 | -0.06064 | 0.9122 | accept |
| s500-c2-r005 | -1 * (ts_mean(returns, 10) / (ts_std_dev(returns, 63) / 1)) * ts_mean(safe_div(close, close), 5) | 1.08 | 56.39 | 0.01181 | 0.1468 | 0.3182 | abandon |
| s500-c5-r002 | -ts_zscore(ts_returns(close, 10), 60) * safe_div(ts_median(volume, 20), ts_mean(volume, 10)) | 1.074 | 59.05 | 0.01299 | 0.02129 | 0.2927 | accept |
| s500-c4-r007 | -1 * ts_bollinger_position(safe_div(close - ts_min(low, 60), ts_max(high, 60) - ts_min(low, 60)), 10, 2.0) | 1.067 | 45.5 | 0.0115 | 0.2306 | 0.806 | optimize |
| s500-c3-r001 | -1 * ts_zscore(safe_div(close - ts_min(low, 20), ts_max(high, 20) - ts_min(low, 20)), 20) | 1.053 | 37.29 | 0.01056 | 0.209 | 0.7689 | optimize |
| s500-c2-r006 | -ts_zscore(close * cap - ts_mean(close * cap, 63), 126) | 1.016 | 30.27 | 0.01419 | 0.06978 | 0.1947 | accept |
| s500-c5-r002 | -(ts_returns(close, 10) * safe_div(ts_median(volume, 20), ts_mean(volume, 10))) | 0.989 | 58.52 | 0.01451 | 0.3487 | 0.09864 | optimize |
| s500-c1-r001 | -1 * ts_zscore(safe_div(high - low, ts_mean(high - low, 20)), 60) | 0.9883 | 161.3 | 0.006511 | -0.1624 | -0.2051 | optimize |
| s500-c1-r001 | -1 * (ts_zscore(close, 20) + safe_div(high - low, ts_mean(close, 20))) | 0.9876 | 30.32 | 0.009991 | -0.04448 | 0.3245 | optimize |
| s500-c5-r002 | -(ts_returns(close, 10) * safe_div(ts_mean(volume, 20), ts_mean(volume, 10))) | 0.9734 | 62.35 | 0.007634 | 0.5009 | 0.5477 | optimize |
| s500-c5-r003 | -1 * ts_sum(ts_returns(close, 1), 10) | 0.972 | 51.21 | 0.01441 | 0.2829 | 0.1205 | optimize |
| s500-c3-r001 | -1 * ts_sum(ts_returns(close, 1, 0), 10) | 0.972 | 51.21 | 0.01441 | 0.2829 | 0.1205 | optimize |
| s500-c7-r003 | -1 * ts_returns(close, 10, 0) | 0.9697 | 62.45 | 0.007643 | 0.4786 | 0.5448 | optimize |
| s500-c5-r004 | -1 * ts_returns(close, 10) | 0.9697 | 62.45 | 0.007643 | 0.4786 | 0.5448 | accept |
| s500-c1-r003 | -1 * ts_returns(close, 10) | 0.9697 | 62.45 | 0.007643 | 0.4786 | 0.5448 | optimize |
| s500-c7-r007 | -1 * ts_returns(close, 10) | 0.9697 | 62.45 | 0.007643 | 0.4786 | 0.5448 | optimize |
| s500-c1-r005 | -1 * ts_zscore(ts_mean(cap, 5), 20) | 0.9622 | 29.83 | 0.008681 | 0.04621 | 0.3347 | optimize |
| s500-c2-r001 | ts_returns(close, 252) - ts_returns(close, 21) - ts_zscore(cap, 21) | 0.9603 | 27.45 | 0.01216 | -0.01781 | 0.9457 | abandon |
| s500-c1-r001 | -1 * (ts_zscore(close, 40) + ts_bollinger_percent(close, 40) - 0.5 + safe_div(high - low, ts_mean(high - low, 20))) | 0.9493 | 55.61 | 0.009837 | 0.03967 | 0.2052 | optimize |
| s500-c3-r005 | -ts_mean(ts_returns(close, 1), 10) * safe_div(ts_mean(volume, 10), ts_sum(volume, 60)) * safe_div(ts_mean(volume, 60), cap) | 0.9464 | 35.44 | 0.008508 | 0.2436 | 0.3187 | abandon |
| s500-c1-r003 | -1 * ts_zscore(ts_returns(close, 21), 252) | 0.943 | 38.37 | 0.01306 | 0.3051 | 0.315 | accept |
| s500-c3-r003 | -1 * safe_div(close - ts_min(low, 252), ts_max(high, 252)) * ts_returns(high - low, 21) | 0.9286 | 150.3 | 0.006747 | -0.2041 | 0.157 | optimize |
| s500-c7-r003 | ts_zscore(volume, 20) * ts_returns(close, 1, 0) | 0.9183 | 143.3 | 0.004733 | -0.2566 | -0.2083 | optimize |
| s500-c7-r003 | -1 * ts_ir(ts_returns(close, 1, 0), 20) * ts_mean(safe_div(volume, ts_mean(volume, 20)), 20) | 0.917 | 40.68 | 0.009543 | 0.07253 | 0.01021 | optimize |
| s500-c1-r005 | -1 * safe_div(cap - ts_mean(cap, 21), ts_mean(cap, 21)) | 0.9152 | 53.77 | 0.00785 | 0.397 | 0.7501 | abandon |
| s500-c1-r003 | -1 * ts_zscore(ts_returns(close, 21), 63) * ts_zscore(volume, 5) | 0.9057 | 88.74 | 0.00517 | 0.1487 | 0.434 | optimize |
| s500-c7-r005 | -ts_zscore(cap, 63) * (0.5 - abs(ts_bollinger_percent(safe_div(cap, close), 63, 2.0) - 0.5)) | 0.9056 | 45.55 | 0.005269 | 1.131 | 0.8078 | optimize |
| s500-c4-r007 | -1 * ts_mean(ts_delta(close, 10), 5) | 0.8971 | 25.27 | 0.009441 | 0.3003 | 0.393 | optimize |
| s500-c2-r005 | -1 * ts_zscore(ts_returns(close, 10, 1), 63) * (1 + ts_zscore(ts_std_dev(returns, 21), 252)) | 0.8927 | 36.56 | 0.008488 | 0.3031 | 0.1505 | optimize |
| s500-c4-r003 | 0 - safe_div(close - ts_min(low, 40), ts_max(high, 40) - ts_min(low, 40)) | 0.8744 | 43.48 | 0.01016 | 0.1318 | 0.174 | optimize |
| s500-c4-r007 | -1 * safe_div(close - ts_min(low, 40), ts_max(high, 40) - ts_min(low, 40)) | 0.8744 | 43.48 | 0.01016 | 0.1318 | 0.174 | optimize |
| s500-c4-r003 | 0 - ts_ir(ts_returns(close, 1), 20) | 0.8721 | 41.43 | 0.009331 | 0.07965 | -0.007284 | optimize |
| s500-c1-r001 | -1 * ts_zscore(high - low, 20) | 0.8617 | 164.1 | 0.006094 | -0.06081 | -0.2994 | optimize |
| s500-c3-r005 | safe_div(ts_mean(volume * close, 20), ts_std_dev(volume * close, 20)) * safe_div(ts_mean(close, 20), ts_std_dev(close, 20)) / cap | 0.8601 | 12.19 | 0.008568 | -0.05028 | -1.163 | optimize |
| s500-c7-r001 | safe_div(ts_mean(close, 20), close) | 0.8553 | 43.23 | 0.01455 | 0.1955 | 0.4683 | optimize |
| s500-c2-r006 | -ts_zscore(ts_returns(close, 21) * safe_div(cap, ts_mean(cap, 63)), 126) | 0.8401 | 39.69 | 0.01236 | 0.1045 | 0.1501 | optimize |
| s500-c5-r002 | -ts_zscore(cap, 60) | 0.8359 | 33.49 | 0.007271 | 0.1268 | 0.1393 | abandon |
| s500-c1-r003 | -1 * safe_div(ts_returns(close, 21), ts_std_dev(ts_returns(close, 1), 63)) * safe_div(volume, ts_mean(volume, 63)) | 0.8338 | 63.55 | 0.008746 | 0.06262 | 0.2613 | optimize |
| s500-c7-r003 | ts_zscore(volume, 60) * ts_returns(close, 1, 0) | 0.8328 | 196.4 | 0.004624 | 0.1328 | 0.07372 | optimize |
| s500-c7-r004 | - ts_scale(safe_div(cap, ts_mean(cap, 252)), 126) | 0.8308 | 21.41 | 0.009576 | 0.2872 | 0.6364 | optimize |
| s500-c4-r005 | -safe_div(ts_returns(close, 21), ts_std_dev(ts_returns(close, 1), 120)) | 0.8282 | 38.72 | 0.009209 | 0.2226 | 0.1428 | optimize |
| s500-c1-r001 | -1 * (ts_zscore(high - low, 20) + safe_div(high - low, ts_std_dev(high - low, 20))) | 0.8271 | 151.6 | 0.005569 | -0.3051 | -0.09863 | optimize |
| s500-c1-r003 | -1 * ts_zscore(ts_returns(close, 21), 63) | 0.8271 | 42.64 | 0.0117 | 0.1304 | -0.1039 | optimize |
| s500-c4-r005 | -safe_div(ts_returns(close, 21), ts_std_dev(ts_returns(close, 1), 21)) | 0.8242 | 40.37 | 0.00878 | 0.1333 | 0.201 | optimize |
| s500-c3-r005 | safe_div(safe_div(safe_div(ts_mean(volume * close, 20), ts_std_dev(volume * close, 20)), cap), 1) | 0.8159 | 11.86 | 0.006172 | -0.1298 | -0.8787 | optimize |
| s500-c5-r006 | 0 - ts_sum(safe_div(ts_delta(open, 1), close) * safe_div(volume, ts_mean(volume, 60)), 10) | 0.8083 | 32.85 | 0.004998 | 0.2463 | 0.3145 | abandon |
| s500-c2-r006 | -ts_mean(safe_div(ts_returns(close, 1) * cap, ts_mean(cap, 126)) - ts_mean(ts_returns(close, 1), 126), 21) | 0.7987 | 38.35 | 0.01428 | 0.1923 | 0.2487 | optimize |
| s500-c2-r005 | -1 * ts_bollinger_position(close, 63, 2.0) * (1 + ts_zscore(ts_std_dev(returns, 21), 252)) | 0.7962 | 30.39 | 0.007357 | 0.709 | -0.1553 | optimize |
| s500-c5-r006 | 0 - ts_sum(safe_div(ts_delta(open, 1), close) * safe_div(ts_mean(volume, 5), ts_mean(volume, 20)), 10) | 0.7962 | 63.45 | 0.006156 | 0.1128 | 0.2617 | optimize |
| s500-c7-r002 | -1 * ts_zscore(safe_div(close - ts_min(low, 63), ts_max(high, 63) - ts_min(low, 63)), 126) | 0.7956 | 34.82 | 0.01204 | 0.1255 | 0.6035 | optimize |
| s500-c2-r007 | safe_div(abs(ts_min(ts_returns(close, 1), 120)) * safe_div(volume, cap), ts_std_dev(ts_returns(close, 1), 120) + 1e-08) | 0.7953 | 35.06 | -5.19e-05 | 0.5776 | 1.267 | abandon |
| s500-c1-r003 | -1 * safe_div(close - ts_min(low, 63), ts_max(high, 63) - ts_min(low, 63)) | 0.794 | 29.32 | 0.004807 | 0.2519 | 0.2193 | abandon |
| s500-c1-r007 | -1 * safe_div(ts_returns(close, 20, 1), ts_mean(abs(ts_returns(close, 1, 1)), 20)) | 0.791 | 40.38 | 0.008704 | 0.07565 | -0.09286 | optimize |
| s500-c5-r006 | 0 - ts_sum((safe_div(ts_delta(open, 1), close)) * safe_div(volume, ts_mean(volume, 20)), 10) | 0.7607 | 55.61 | 0.005046 | 0.3121 | 0.4848 | optimize |
| s500-c3-r005 | safe_div(ts_mean(close, 63), ts_max(close, 63)) * safe_div(ts_mean(volume, 60), cap) | 0.7549 | 2.599 | -0.001303 | 0.5316 | 1.085 | abandon |
| s500-c1-r005 | -1 * safe_div(ts_av_diff(safe_div(high - low, close), 5), ts_mean(safe_div(high - low, close), 60)) | 0.7493 | 171.2 | 0.004225 | 0.05183 | -0.006736 | optimize |
| s500-c4-r007 | -1 * ts_ir(ts_returns(close, 1), 42) | 0.7436 | 28.63 | 0.005775 | 0.2443 | -0.1892 | abandon |
| s500-c5-r005 | ts_returns(open, 1) - ts_returns(close, 1) | 0.7325 | 140.8 | 0.01147 | 1.024 | 0.3433 | abandon |
| s500-c4-r007 | -1 * ts_mean(safe_div(close - ts_min(low, 40), ts_max(high, 40) - ts_min(low, 40)), 5) | 0.7193 | 19.33 | 0.005841 | 0.04456 | 0.1066 | optimize |
| s500-c7-r004 | - ts_scale(ts_returns(cap, 126), 252) | 0.7165 | 18.2 | 0.004148 | 0.3216 | 0.4423 | abandon |
| s500-c3-r005 | safe_div(ts_mean(volume * close, 20), ts_std_dev(volume * close, 20)) * safe_div(ts_mean(volume, 60), cap) | 0.7041 | 8.338 | -2.48e-04 | 0.593 | 1.387 | abandon |
| s500-c4-r002 | -1 * safe_div(ts_median(close, 20), ts_scale(ts_median(close, 20), 60)) | 0.7014 | 15.04 | 0.003907 | 0.4846 | 0.8899 | optimize |
| s500-c5-r002 | -safe_div(cap, ts_mean(cap, 60)) | 0.6972 | 27.14 | 0.009173 | 0.2707 | -0.04007 | abandon |
| s500-c6-r004 | -ts_mean(cap, 60) * ts_zscore(volume * close, 60) * safe_div(volume * close, ts_median(volume * close, 60)) | 0.6836 | 8.616 | 0.001056 | 0.3674 | -0.2233 | abandon |
| s500-c1-r005 | ts_zscore(-1 * safe_div(ts_av_diff(safe_div(high - low, close), 5), ts_mean(safe_div(high - low, close), 60)), 60) | 0.6763 | 169.1 | 0.004219 | -0.12 | 0.001345 | abandon |
| s500-c5-r005 | safe_div(ts_std_dev(close, 20), ts_std_dev(close, 60)) * safe_div(close - ts_min(low, 20), ts_range(high, 20)) * ts_zscore(volume, 60) | 0.6738 | 57.73 | 0.002993 | 0.4691 | 1.348 | abandon |
| s500-c3-r002 | 0 - safe_div(ts_returns(close, 20), ts_mean(volume, 60)) * ts_mean(volume, 5) | 0.6515 | 36.16 | 0.01041 | 0.1293 | -0.001766 | optimize |
| s500-c2-r001 | ts_returns(close, 252) - ts_returns(close, 21) - ts_zscore(cap, 252) | 0.6396 | 18.4 | 2.03e-04 | 0.1742 | 0.5697 | abandon |
| s500-c1-r002 | -1 * ts_ir(safe_div(safe_div(volume, cap), ts_mean(safe_div(volume, cap), 20)), 60) * safe_div(close, cap) | 0.6375 | 1.776 | -3.07e-04 | 1.138 | 1.942 | abandon |
| s500-c3-r001 | -1 * ts_mean(safe_div(close - ts_min(low, 20), ts_max(high, 20) - ts_min(low, 20)), 10) | 0.6368 | 17.77 | 0.005994 | 0.006414 | -0.09797 | abandon |
| s500-c6-r005 | safe_div(ts_mean(safe_div(volume, close), 5), ts_median(safe_div(volume, close), 60)) * safe_div(cap, cap) | 0.6367 | 37.65 | 0.001823 | 0.337 | 0.7174 | abandon |
| s500-c2-r002 | ts_mean(safe_div(abs(ts_returns(close, 1)), close * volume), 60) | 0.634 | 2.316 | 9.42e-04 | -0.04872 | -0.5944 | abandon |
| s500-c6-r003 | ts_median(safe_div(abs(ts_returns(close, 1)), volume * close), 126) | 0.63 | 0.6972 | 0.001439 | -0.05497 | -0.8322 | abandon |
| s500-c2-r002 | ts_mean(safe_div(abs(ts_returns(close, 1)), volume * close), 120) | 0.6292 | 0.5833 | 0.001395 | -0.06312 | -0.8394 | abandon |
| s500-c6-r003 | ts_mean(safe_div(abs(ts_returns(close, 1)), volume * close), 63) | 0.6217 | 2.22 | 9.32e-04 | -0.03818 | -0.5969 | abandon |
| s500-c6-r003 | ts_mean(safe_div(abs(ts_returns(close, 1)), close * volume), 63) | 0.6217 | 2.22 | 9.32e-04 | -0.03818 | -0.5969 | abandon |
| s500-c6-r005 | ts_zscore(safe_div(ts_mean(safe_div(safe_div(volume, close), cap), 20), ts_median(safe_div(safe_div(volume, close), cap), 120)), 120) | 0.6216 | 13.05 | 0.002867 | 0.175 | 0.8891 | optimize |
| s500-c2-r002 | safe_div(ts_mean(abs(ts_returns(close, 1)), 60), ts_mean(close * volume, 60)) | 0.6215 | 2.427 | 8.19e-04 | -0.01431 | -0.5396 | abandon |
| s500-c1-r007 | -1 * ts_returns(close, 20, 1) | 0.6195 | 40.43 | 0.01031 | 0.2169 | -0.2413 | optimize |
| s500-c7-r002 | -1 * ts_returns(close, 20) | 0.6195 | 40.43 | 0.01031 | 0.2169 | -0.2413 | optimize |
| s500-c6-r002 | -1 * ts_ir(ts_returns(close, 1), 63) | 0.6172 | 22.17 | 6.10e-04 | 0.4253 | 0.1002 | abandon |
| s500-c7-r005 | -ts_bollinger_percent(close, 63, 2.0) * ts_zscore(ts_mean(safe_div(high - low, close), 21), 63) | 0.6166 | 37.98 | 0.004689 | 1.377 | 0.5709 | abandon |
| s500-c1-r006 | ts_ir(ts_returns(close, 1, 1), 63) * ts_extreme_ratio(ts_returns(close, 1, 1), 63) | 0.6128 | 27.06 | -5.26e-04 | 0.3929 | 0.0756 | abandon |
| s500-c3-r004 | -1 * ts_zscore(safe_div(high - low, low), 60) | 0.6089 | 160.3 | 0.004681 | -0.2166 | -0.2769 | optimize |
| s500-c6-r002 | -1 * ts_returns(close, 60) * (1 + ts_zscore(ts_std_dev(ts_returns(close, 1), 60), 252)) | 0.6024 | 26.58 | 0.003218 | 0.7465 | 0.5118 | abandon |
| s500-c3-r003 | -1 * safe_div(ts_std_dev(cap, 252), ts_std_dev(safe_div(volume * close, cap), 252)) | 0.5954 | 0.7338 | -0.001692 | -0.4626 | -0.5664 | abandon |
| s500-c1-r005 | -1 * safe_div(safe_div(ts_mean(volume, 20), ts_mean(volume, 250)), ts_mean(safe_div(cap, close), 20)) | 0.5952 | 4.292 | 3.46e-04 | 1.163 | 2.043 | abandon |
| s500-c5-r005 | -1 * ts_zscore(volume, 20) * safe_div(cap, close * cap) | 0.5915 | 17.58 | 0.001055 | 0.4262 | 0.1237 | abandon |
| s500-c2-r001 | safe_div(ts_returns(close, 252), abs(ts_returns(close, 21))) * (0.25 + ts_zscore(cap, 60)) | 0.5849 | 6.115 | 0.006549 | -0.2388 | -0.6324 | abandon |
| s500-c4-r004 | -1 * safe_div(ts_returns(cap, 20), ts_std_dev(ts_returns(cap, 250), 250)) * safe_div(close, close) | 0.5847 | 32.6 | 0.007819 | 0.1167 | -0.07877 | optimize |
| s500-c2-r007 | ts_mean(abs(ts_min(ts_returns(close, 1), 1)) * safe_div(volume, cap), 120) | 0.5769 | 0.6915 | -0.005703 | -0.1015 | 1.491 | abandon |
| s500-c6-r002 | -1 * ts_returns(close, 60) * (2 + ts_zscore(ts_std_dev(ts_returns(close, 1), 60), 252)) | 0.5735 | 28.04 | 0.001779 | 0.584 | 0.2628 | abandon |
| s500-c1-r006 | safe_div(ts_mean(ts_returns(close, 5, 1), 63), ts_std_dev(ts_returns(close, 5, 1), 63)) * ts_ir(ts_returns(close, 1, 1), 63) | 0.5678 | 85.09 | 0.00146 | -0.002107 | -0.5153 | optimize |
| s500-c4-r004 | ts_mean(safe_div(close - low, high - low), 20) * safe_div(open, open) | 0.564 | 9.564 | 6.59e-04 | 0.8785 | 0.1319 | abandon |
| s500-c1-r003 | -1 * (safe_div(close - ts_min(low, 126), ts_max(high, 126) - ts_min(low, 126)) - 0.5) | 0.563 | 20.73 | -0.001207 | 0.1526 | 0.2807 | abandon |
| s500-c6-r007 | -(safe_div(close, ts_max(close, 250)) - 1) - safe_div(high, ts_mean(close, 21)) | 0.5604 | 20.43 | -0.001595 | 0.2667 | 0.5109 | abandon |
| s500-c6-r002 | -1 * ts_returns(close, 126) * ts_zscore(volume, 126) | 0.549 | 95.88 | 0.004769 | -0.6782 | 0.07278 | abandon |
| s500-c1-r007 | -1 * ts_returns(close, 10, 1) * ts_zscore(ts_std_dev(ts_returns(close, 10, 1), 20), 60) | 0.5477 | 56.53 | 0.003346 | 0.3844 | 0.4843 | optimize |
| s500-c4-r003 | 0 - safe_div(ts_min_max_diff(close, 20, 0.5) - ts_min(low, 20), ts_max(high, 20) - ts_min(low, 20)) | 0.5476 | 31.92 | 0.00179 | -0.395 | -0.2086 | abandon |
| s500-c1-r004 | -1 * ts_zscore(cap, 252) | 0.5325 | 15.04 | -0.003954 | 0.1529 | -0.1663 | optimize |
| s500-c2-r004 | -ts_sum(ts_returns(open, 1), 20) * safe_div(1, 1 + abs(ts_sum(ts_returns(close, 1), 20))) | 0.5242 | 39.09 | 0.007713 | 0.1202 | -0.1844 | optimize |
| s500-c1-r004 | ts_mean(safe_div(high - low, close), 21) * safe_div(ts_mean(volume, 21), ts_mean(volume, 126)) | 0.521 | 19.48 | 0.0017 | -0.2855 | -0.09766 | abandon |
| s500-c1-r004 | safe_div(ts_mean(volume, 21), ts_mean(volume, 126)) * ts_mean(safe_div(high - low, close), 21) | 0.521 | 19.48 | 0.0017 | -0.2855 | -0.09766 | abandon |
| s500-c3-r005 | ts_ir(ts_returns(close, 1), 63) * safe_div(ts_mean(volume, 10), ts_sum(volume, 60)) * safe_div(ts_mean(volume, 60), cap) | 0.5198 | 6.239 | 0.002885 | -0.2316 | -0.2762 | abandon |
| s500-c6-r004 | -safe_div(safe_div(close - ts_min(low, 20), ts_max(high, 20) - ts_min(low, 20)), safe_div(ts_range(high, 20), ts_median(close, 20))) | 0.5184 | 56.91 | 0.008099 | 0.225 | -0.1549 | optimize |
| s500-c7-r005 | -ts_std_dev(ts_returns(close, 1) - ts_returns(cap, 1), 63) | 0.5177 | 6.743 | -8.80e-04 | -0.3865 | 0.4655 | abandon |
| s500-c5-r005 | ts_mean(safe_div(close - low, high - low), 10) | 0.5144 | 9.652 | 5.23e-04 | 0.6847 | 0.3476 | abandon |
| s500-c1-r004 | ts_mean(safe_div(close - low, high - low), 10) | 0.5144 | 9.652 | 5.23e-04 | 0.6847 | 0.3476 | abandon |
| s500-c7-r007 | -1 * ts_zscore(safe_div(high - low, close), 60) | 0.514 | 160.3 | 0.004029 | -0.2436 | -0.3142 | abandon |
| s500-c6-r004 | -safe_div(1, ts_mean(cap, 60)) * ts_zscore(volume * close, 60) | 0.5109 | 11.44 | -9.03e-04 | 0.02351 | -0.5517 | abandon |
| s500-c6-r003 | safe_div(close, ts_max(close, 252)) | 0.5097 | 30.47 | 0.002762 | 0.142 | -0.2975 | abandon |
| s500-c3-r002 | ts_bollinger_position(safe_div(high - low, close), 21, 2.0) | 0.5089 | 8.948 | 5.24e-05 | 1.008 | 0.5653 | abandon |
| s500-c4-r004 | ts_mean(safe_div(close - low, high - low) * (1 + safe_div(close - open, close + open)), 20) | 0.5078 | 9.282 | 5.41e-04 | 0.8785 | 0.1319 | abandon |
| s500-c6-r003 | ts_mean(safe_div(close - low, high - low), 5) | 0.5069 | 9.684 | -3.06e-04 | 0.6316 | 0.07038 | abandon |
| s500-c7-r001 | ts_mean(safe_div(close - low, high - low), 5) | 0.5069 | 9.684 | -3.06e-04 | 0.6316 | 0.07038 | abandon |
| s500-c6-r004 | safe_div(ts_mean(volume, 5), ts_mean(volume, 60)) | 0.5062 | 39.17 | 0.001843 | 0.1765 | 0.8889 | abandon |
| s500-c5-r006 | safe_div(ts_mean(volume, 5), ts_mean(volume, 60)) | 0.5062 | 39.17 | 0.001843 | 0.1765 | 0.8889 | abandon |
| s500-c4-r005 | -ts_mean(safe_div(high - low, close), 60) * safe_div(cap, ts_mean(cap, 120)) | 0.5013 | 8.725 | 0.01354 | -0.01088 | -1.253 | optimize |
| s500-c5-r003 | -1 * safe_div(close - ts_mean(close, 252), ts_std_dev(close, 252)) | 0.4986 | 15.37 | -0.00443 | 0.1194 | -0.1697 | abandon |
| s500-c2-r007 | -1 * ts_delta(ts_mean(ts_returns(close, 1) * safe_div(volume, cap), 60), 60) | 0.4986 | 5.628 | 0.003598 | 0.192 | 1.076 | abandon |
| s500-c3-r003 | -1 * safe_div(close - ts_min(low, 252), ts_max(high, 252) - ts_min(low, 252)) | 0.4976 | 9.719 | 0.006957 | 1.061 | -1.382 | abandon |
| s500-c3-r003 | -1 * safe_div(close - ts_min(low, 252) * 0 - ts_min(low, 252), ts_max(high, 252) - ts_min(low, 252)) | 0.4976 | 9.719 | 0.006957 | 1.061 | -1.382 | abandon |
| s500-c2-r007 | -1 * ts_mean(ts_returns(close, 1) * safe_div(volume, cap), 60) | 0.4941 | 19.01 | 0.001519 | 0.4265 | 0.06018 | abandon |
| s500-c2-r003 | (ts_mean(volume, 5) / ts_mean(volume, 63)) - 1 | 0.4936 | 28.85 | 0.001333 | 0.03791 | 0.5363 | abandon |
| s500-c5-r005 | safe_div(ts_range(high, 20) * ts_percentage(close, 20), ts_range(low, 60) * ts_median(volume, 20)) | 0.4899 | 31.74 | 6.45e-04 | -0.7565 | 0.1676 | abandon |
| s500-c1-r005 | safe_div(ts_median(ts_mean(close, 5), 10) - ts_min(low, 60), ts_max(high, 60) - ts_min(low, 60)) | 0.4899 | 31.74 | 6.45e-04 | -0.7565 | 0.1676 | abandon |
| s500-c3-r005 | safe_div(ts_mean(close, 10), ts_max(close, 60)) | 0.4899 | 31.74 | 6.45e-04 | -0.7565 | 0.1676 | abandon |
| s500-c2-r002 | safe_div(ts_mean(safe_div(high - low, close), 10), ts_mean(safe_div(high - low, close), 60)) | 0.4899 | 31.74 | 6.45e-04 | -0.7565 | 0.1676 | abandon |
| s500-c3-r005 | safe_div(close, ts_max(close, 60)) | 0.4899 | 31.74 | 6.45e-04 | -0.7565 | 0.1676 | abandon |
| s500-c4-r004 | safe_div(ts_std_dev(ts_returns(close, 1), 20), ts_std_dev(ts_returns(close, 1), 120)) * abs(ts_ir(ts_returns(close, 1), 20)) | 0.4887 | 9.653 | 9.31e-04 | 0.7067 | 0.9198 | abandon |
| s500-c4-r004 | safe_div(ts_std_dev(ts_returns(close, 1), 20), ts_std_dev(ts_returns(close, 1), 120)) | 0.4887 | 9.653 | 9.31e-04 | 0.7067 | 0.9198 | abandon |
| s500-c4-r003 | 0 - (ts_returns(close, 3) * safe_div(ts_mean(volume, 5) - ts_mean(volume, 60), ts_std_dev(volume, 60))) | 0.487 | 100 | 0.001907 | 0.1404 | 0.5557 | abandon |
| s500-c5-r003 | -1 * safe_div(close - ts_mean(close, 126), ts_mean(close, 126)) | 0.4816 | 22.41 | -0.00352 | 0.3526 | 0.2987 | abandon |
| s500-c5-r005 | ts_mean(safe_div(close - low, high - high + high - low), 20) | 0.4723 | 9.524 | 3.14e-04 | 0.8785 | 0.1319 | abandon |
| s500-c5-r006 | ts_mean(safe_div(high - low, safe_div(high + low, 2)), 20) | 0.4723 | 9.524 | 3.14e-04 | 0.8785 | 0.1319 | abandon |
| s500-c5-r002 | safe_div(ts_mean(close - low, 20), ts_mean(high - low, 20)) | 0.4723 | 9.524 | 3.14e-04 | 0.8785 | 0.1319 | abandon |
| s500-c5-r002 | ts_mean(safe_div(close - low, high - low), 20) | 0.4723 | 9.524 | 3.14e-04 | 0.8785 | 0.1319 | abandon |
| s500-c5-r005 | ts_mean(safe_div(close - low, high - low), 20) - ts_std_dev(safe_div(close - low, high - low), 20) | 0.4711 | 8.636 | 5.59e-04 | 0.665 | -0.1741 | abandon |
| s500-c6-r004 | (-safe_div(cap, ts_median(cap, 60))) * ts_zscore(volume * close, 60) | 0.4703 | 125.8 | -0.003085 | -0.2234 | -0.5077 | abandon |
| s500-c1-r001 | -1 * safe_div(safe_div(ts_mean(volume, 5), ts_mean(volume, 60)), abs(ts_returns(close, 10))) | 0.4689 | 45.33 | -0.007029 | 0.1977 | 0.585 | abandon |
| s500-c3-r003 | safe_div(ts_mean(safe_div(high - low, close), 5), ts_mean(safe_div(high - low, close), 120)) | 0.4688 | 9.65 | 0.001016 | 0.8051 | 0.7248 | abandon |
| s500-c6-r005 | -1 * safe_div(ts_mean(safe_div(high - low, close), 60), ts_std_dev(safe_div(high - low, close), 60)) * safe_div(cap, cap) | 0.4679 | 5.034 | 0.001418 | -0.9837 | 0.6168 | abandon |
| s500-c2-r001 | -ts_zscore(safe_div(safe_div(high - low, close), ts_mean(safe_div(high - low, close), 20)), 20) | 0.4642 | 159.7 | 0.00341 | -0.08903 | -0.5579 | optimize |
| s500-c3-r006 | -1 * safe_div(ts_ir(safe_div(high - low, close), 10), ts_mean(safe_div(volume, ts_mean(volume, 60)), 10)) | 0.4575 | 15.69 | -1.76e-04 | -0.4841 | 0.4592 | abandon |
| s500-c4-r003 | 0 - ts_mean(safe_div(close - ts_min(low, 20), ts_max(high, 20) - ts_min(low, 20)), 20) | 0.4563 | 11.63 | 0.001193 | 0.09103 | -0.05336 | optimize |
| s500-c2-r001 | -ts_zscore(safe_div(high - low, close), 20) | 0.4498 | 164.3 | 0.003807 | -0.1897 | -0.5234 | abandon |
| s500-c7-r007 | -1 * ts_zscore(safe_div(high - low, close), 20) | 0.4498 | 164.3 | 0.003807 | -0.1897 | -0.5234 | abandon |
| s500-c1-r004 | -1 * ts_zscore(close, 120) * ts_av_diff(close, 60) | 0.4434 | 18.25 | 0.005256 | 0.08917 | -0.9662 | optimize |
| s500-c6-r007 | -safe_div((high - low) * ts_mean(volume, 5), ts_std_dev(ts_returns(returns, 1), 63) + ts_std_dev(ts_returns(close, 1), 5)) | 0.4431 | 48.2 | 0.01024 | -0.1182 | -0.5633 | optimize |
| s500-c5-r004 | safe_div(close - ts_min(low, 120), ts_max(high, 120) - ts_min(low, 120)) - ts_bollinger_position(close, 20, 2.0) | 0.4425 | 22.77 | 0.0111 | -0.1093 | -0.2385 | optimize |
| s500-c1-r005 | -1 * safe_div(safe_div(ts_mean(safe_div(volume, cap), 20), ts_mean(safe_div(volume, cap), 250)), safe_div(cap, close)) | 0.4418 | 4.345 | 0.001125 | 0.9976 | 2.004 | abandon |
| s500-c6-r002 | -1 * ts_returns(close, 60) * ts_zscore(ts_std_dev(ts_returns(close, 1), 60), 252) | 0.4414 | 23.11 | 0.001856 | 0.586 | 0.1871 | abandon |
| s500-c6-r002 | -1 * ts_bollinger_position(close, 252, 2.0) | 0.4393 | 14.8 | -0.004873 | 0.09291 | -0.1667 | abandon |
| s500-c6-r001 | ts_mean(safe_div(volume * close, cap), 21) * (1 + ts_returns(close, 21)) | 0.4357 | 9.586 | 2.13e-04 | 1.167 | 0.1512 | abandon |
| s500-c3-r006 | -1 * safe_div(ts_std_dev(safe_div(high - low, close), 10), ts_mean(safe_div(volume, ts_mean(volume, 60)), 10)) | 0.4351 | 34.75 | 0.01022 | 0.4511 | -1.302 | abandon |
| s500-c7-r005 | (0.5 - ts_bollinger_percent(safe_div(high - low, close), 126, 1.0)) * ts_returns(close, 10) | 0.4342 | 127.3 | 0.002973 | -0.2043 | 0.3022 | abandon |
| s500-c7-r005 | (0.5 - ts_bollinger_percent(safe_div(high - low, close), 126, 2.0)) * ts_returns(close, 10) | 0.4342 | 127.3 | 0.002973 | -0.2043 | 0.3022 | abandon |
| s500-c6-r006 | -1 * ts_bollinger_position(ts_mean(safe_div(high - low, close), 10), 60, 2) | 0.431 | 42.61 | 2.30e-04 | -0.2086 | 0.6547 | abandon |
| s500-c6-r006 | -1 * ts_bollinger_position(ts_mean(safe_div(high - low, close), 10), 60, 2) * ts_bollinger_width(ts_mean(safe_div(high - low, close), 10), 60, 2) | 0.431 | 42.61 | 2.30e-04 | -0.2086 | 0.6547 | abandon |
| s500-c6-r002 | ts_percentage(ts_std_dev(returns, 21), 252, 0.9) | 0.429 | 9.471 | 7.30e-05 | 0.7439 | -0.08103 | abandon |
| s500-c5-r006 | ts_max_diff(close, 250) | 0.4289 | 1.183 | 0.01357 | 0.1528 | 0.5579 | abandon |
| s500-c6-r003 | ts_mean(safe_div(close - low, high - low), 21) | 0.4244 | 9.518 | 4.82e-04 | 0.8359 | 0.05952 | abandon |
| s500-c7-r006 | -1 * ts_mean((ts_returns(close, 1) - abs(ts_returns(close, 1))) * safe_div(volume, ts_mean(volume, 63)), 21) | 0.4188 | 9.474 | 7.42e-04 | 1.044 | 0.8824 | abandon |
| s500-c6-r003 | ts_mean(ts_median(safe_div(close - low, high - low), 5), 10) | 0.418 | 9.688 | 1.54e-04 | 0.6137 | 0.5533 | abandon |
| s500-c3-r005 | safe_div(close, ts_max(close, 60)) + ts_mean(safe_div(close, ts_max(close, 60)), 63) | 0.4177 | 9.624 | 8.18e-04 | 0.6932 | 0.9402 | abandon |
| s500-c6-r001 | 0 - ts_mean(safe_div(high - low, close), 21) * safe_div(cap, ts_mean(cap, 21)) | 0.4173 | 13.32 | 0.01416 | 0.0114 | -1.245 | optimize |
| s500-c6-r003 | ts_mean(safe_div(close, ts_max(close, 252)), 21) | 0.4141 | 9.454 | -3.19e-05 | 0.7418 | -0.1171 | abandon |
| s500-c7-r004 | ts_scale(safe_div(ts_mean(close, 20), ts_mean(cap, 20)), 60) * safe_div(ts_mean(volume, 5), ts_mean(volume, 20)) | 0.4119 | 11.59 | 0.003768 | 0.9212 | -0.1909 | abandon |
| s500-c2-r006 | -(ts_mean(safe_div(volume, cap), 21) - ts_mean(safe_div(volume, cap), 252)) | 0.4096 | 3.062 | 0.006519 | 0.3631 | 0.03538 | optimize |
| s500-c1-r007 | -1 * ts_mean(safe_div(abs(ts_returns(close, 1, 1)), ts_zscore(volume, 20)), 10) | 0.409 | 28.68 | -3.80e-04 | 0.2977 | -1.175 | abandon |
| s500-c6-r006 | -1 * ts_delta(ts_mean(ts_zscore(close, 60), 20), 20) | 0.3984 | 13.18 | 0.006428 | -0.183 | -0.5933 | optimize |
| s500-c5-r006 | safe_div(close, ts_max(close, 250)) | 0.398 | 9.184 | 0.001179 | 0.8653 | 1.207 | abandon |
| s500-c5-r006 | safe_div(close, ts_mean(close, 250)) | 0.398 | 9.184 | 0.001179 | 0.8653 | 1.207 | abandon |
| s500-c7-r005 | -(ts_returns(close, 10) * ts_zscore(ts_mean(volume, 10), 63)) | 0.3937 | 59.42 | 0.003211 | 0.5829 | -0.0131 | optimize |
| s500-c5-r002 | -safe_div(cap, ts_median(cap, 200)) | 0.3933 | 12.81 | -0.003629 | 0.04819 | -0.4045 | abandon |
| s500-c1-r003 | -1 * ts_zscore(ts_returns(close, 21), 252) * ts_zscore(ts_mean(volume, 5), 252) | 0.3896 | 50.73 | 0.002605 | -0.007438 | 0.144 | abandon |
| s500-c2-r006 | ts_mean(safe_div(abs(ts_returns(close, 1)), close * volume), 5) / ts_mean(safe_div(abs(ts_returns(close, 1)), close * volume), 63) | 0.3884 | 20.17 | -1.31e-04 | 0.5777 | -0.02301 | abandon |
| s500-c7-r002 | ts_ema(close, 231) - ts_mean(close, 252) | 0.3749 | 1.952 | 0.008463 | -0.06683 | 0.5963 | abandon |
| s500-c7-r005 | -ts_std_dev(ts_returns(close, 1) - ts_returns(cap, 1), 126) | 0.3744 | 4.413 | -2.47e-04 | -0.3352 | 0.3724 | abandon |
| s500-c7-r001 | safe_div(ts_ema(close, 20), ts_ema(close, 50)) | 0.3695 | 20.4 | 0.001607 | 0.03609 | -0.6064 | abandon |
| s500-c5-r004 | safe_div(close - ts_min(low, 20), ts_max(high, 120) - ts_min(low, 120)) | 0.3695 | 8.997 | -6.22e-04 | 1.076 | 0.3725 | abandon |
| s500-c3-r003 | ts_zscore(safe_div(ts_mean(safe_div(high - low, close), 5), ts_mean(safe_div(high - low, close), 120)), 120) | 0.3689 | 17.15 | 0.001317 | 0.1668 | -0.09769 | abandon |
| s500-c6-r007 | -ts_std_dev(returns, 5) * ts_zscore(safe_div(ts_range(safe_div(high - low, close), 21), ts_mean(volume, 21)), 63) | 0.3685 | 43.93 | 0.001013 | 0.2975 | -0.4493 | abandon |
| s500-c6-r002 | -1 * safe_div(close, ts_mean(close, 252)) | 0.3673 | 10.97 | -0.005963 | 0.03965 | -0.2684 | abandon |
| s500-c6-r002 | -1 * safe_div(close, ts_mean(close, 252) + abs(close) - abs(close)) | 0.3673 | 10.97 | -0.005963 | 0.03965 | -0.2684 | abandon |
| s500-c7-r005 | -ts_zscore(ts_delta(safe_div(cap, close), 63), 126) | 0.3657 | 5.02 | 1.43e-04 | 0.08121 | -0.6511 | abandon |
| s500-c6-r004 | ts_zscore(0.5 * ts_std_dev(ts_returns(close, 1), 20) + 0.5 * ts_mean(safe_div(high - low, close), 20), 60) | 0.3613 | 11.97 | -1.96e-04 | -0.05312 | 0.08506 | abandon |
| s500-c1-r004 | safe_div(ts_mean(high - low, 10), ts_mean(close, 10)) * safe_div(ts_mean(volume, 10), ts_mean(volume, 63)) | 0.3603 | 20.17 | -2.17e-04 | 0.2319 | -0.02952 | abandon |
| s500-c1-r004 | ts_mean(safe_div(high - low, close), 10) * safe_div(ts_mean(volume, 10), ts_mean(volume, 63)) | 0.3603 | 20.17 | -2.17e-04 | 0.2319 | -0.02952 | abandon |
| s500-c2-r004 | 100 * safe_div(ts_median(safe_div(high - low, close), 21), ts_median(safe_div(high - low, close), 63)) | 0.3603 | 20.17 | -2.17e-04 | 0.2319 | -0.02952 | abandon |
| s500-c6-r001 | ts_mean(safe_div(volume * close, cap), 63) | 0.3603 | 20.17 | -2.17e-04 | 0.2319 | -0.02952 | abandon |
| s500-c3-r002 | 0 - safe_div(ts_median(safe_div(high - low, close), 20), ts_median(safe_div(high - low, close), 120)) | 0.3603 | 6.867 | 0.002951 | 0.08899 | -1.109 | abandon |
| s500-c1-r002 | safe_div(ts_delta(close, 126), close) - safe_div(ts_delta(cap, 126), cap) | 0.3594 | 2.512 | 0.002957 | 0.9866 | -0.6098 | abandon |
| s500-c3-r005 | -ts_bollinger_position(safe_div(high - low, close), 60, 2) | 0.3545 | 158.1 | 0.00401 | -0.2576 | -0.7447 | optimize |
| s500-c2-r006 | ts_mean(safe_div((open - close) * ts_returns(close, 1), abs(open - close) * abs(ts_returns(close, 1))), 21) | 0.3541 | 4.04 | 0.005529 | 0.009708 | 1.081 | abandon |
| s500-c4-r002 | -1 * safe_div(ts_mean(abs(ts_returns(close, 1)), 60), abs(ts_sum(ts_returns(close, 1), 60))) | 0.3513 | 5.566 | 0.001626 | 0.2386 | 0.0656 | abandon |
| s500-c3-r004 | -1 * ts_zscore(ts_mean(cap, 21), 63) | 0.3476 | 9.446 | 5.57e-04 | 0.3857 | -0.03623 | abandon |
| s500-c3-r003 | ts_zscore(ts_returns(close, 5), 60) * ts_zscore(safe_div(ts_mean(volume, 5), ts_mean(volume, 60)), 60) | 0.3393 | 79.69 | 0.002393 | -0.1627 | -0.1766 | abandon |
| s500-c4-r002 | safe_div(ts_mean(abs(ts_returns(close, 1)), 60), abs(ts_sum(ts_returns(close, 1), 60))) | 0.3391 | 31.58 | 0.001225 | -0.05102 | 0.1362 | abandon |
| s500-c5-r006 | safe_div(ts_std_dev(returns, 60), ts_std_dev(returns, 20)) | 0.3391 | 31.58 | 0.001225 | -0.05102 | 0.1362 | abandon |
| s500-c6-r006 | -1 * ts_delta(ts_mean(ts_zscore(ts_mean(close, 5), 60), 20), 20) | 0.3344 | 12.67 | 0.005621 | -0.1779 | -0.6396 | abandon |
| s500-c7-r002 | -1 * safe_div(ts_std_dev(ts_returns(close, 1), 21), ts_std_dev(ts_returns(close, 1), 126)) | 0.3334 | 6.926 | 0.002731 | -0.01175 | -1.367 | abandon |
| s500-c2-r006 | ts_mean((open - close) * ts_returns(close, 1), 21) / ts_std_dev((open - close) * ts_returns(close, 1), 21) | 0.3333 | 11.66 | -3.92e-05 | 0.3358 | 1.324 | abandon |
| s500-c3-r002 | ts_zscore(safe_div(high - low, close), 63) | 0.3261 | 35.67 | -7.17e-04 | 0.04223 | 0.4795 | abandon |
| s500-c3-r006 | -1 * safe_div(ts_mean(safe_div(high - low, close), 10), ts_median(safe_div(volume, ts_mean(volume, 60)), 10)) | 0.3251 | 23.32 | 0.01227 | -0.03029 | -1.304 | abandon |
| s500-c4-r007 | -1 * ts_ir(ts_returns(close, 1), 126) | 0.3237 | 22.14 | -0.004757 | 0.123 | -0.073 | abandon |
| s500-c4-r007 | -1 * safe_div(ts_mean(ts_returns(close, 1), 126), ts_std_dev(ts_returns(close, 1), 126)) | 0.3237 | 22.14 | -0.004757 | 0.123 | -0.073 | abandon |
| s500-c6-r003 | -1 * ts_ir(ts_returns(close, 1), 126) | 0.3237 | 22.14 | -0.004757 | 0.123 | -0.073 | abandon |
| s500-c1-r002 | 0 - safe_div(safe_div(ts_sum(ts_returns(close, 1), 126), ts_std_dev(ts_returns(close, 1), 126)), safe_div(cap, ts_std_dev(cap, 126))) | 0.3237 | 22.14 | -0.004757 | 0.123 | -0.073 | abandon |
| s500-c1-r004 | -1 * safe_div(ts_mean(close, 5) - ts_mean(close, 120), ts_mean(close, 120)) * ts_delta(ts_mean(close, 120), 60) | 0.3235 | 7.241 | -0.00112 | 0.5719 | -0.6082 | abandon |
| s500-c1-r006 | ts_zscore(safe_div(volume, cap), 20) * safe_div(ts_returns(close, 5, 1), abs(ts_returns(close, 5, 1))) | 0.3234 | 80.43 | 0.001107 | 0.4849 | -0.35 | abandon |
| s500-c7-r002 | ts_returns(close, 252) - ts_returns(close, 21) | 0.3222 | 8.949 | 0.0137 | -0.02249 | 0.7724 | abandon |
| s500-c4-r006 | ts_scale(safe_div(1.0, ts_std_dev(returns, 20)), 20, 1.0) + 0.0 * ts_returns(returns, 1) + 0.0 * ts_mean(ts_returns(returns, 1), 20) | 0.322 | 40.81 | 0.002667 | -0.1915 | -0.3216 | abandon |
| s500-c7-r001 | -1 * safe_div(ts_ema(close, 20), ts_ema(close, 50)) | 0.3218 | 7.206 | -0.00119 | 0.1722 | -0.01772 | abandon |
| s500-c2-r006 | ts_mean(safe_div(open - close, close) * ts_returns(close, 1), 21) | 0.3165 | 46.23 | 4.44e-05 | -0.03694 | 0.9326 | abandon |
| s500-c3-r006 | -1 * ts_zscore(safe_div(high - low, close) * volume, 60) | 0.3159 | 142.5 | -7.05e-04 | -0.566 | -0.4672 | abandon |
| s500-c2-r002 | safe_div(ts_returns(close, 60), ts_ir(returns, 60)) * safe_div(ts_mean(high - low, 20), ts_mean(high - low, 60)) | 0.3159 | 40.47 | 0.001344 | 0.08253 | 0.134 | abandon |
| s500-c3-r002 | ts_zscore(safe_div(high - low, close), 21) | 0.3113 | 33.83 | -4.38e-04 | 0.268 | 0.6917 | abandon |
| s500-c5-r006 | 0 - safe_div(ts_std_dev(returns, 20), ts_std_dev(returns, 60)) | 0.3098 | 9.351 | 0.001507 | 0.01786 | -0.8185 | abandon |
| s500-c6-r007 | -ts_std_dev(returns, 5) * (1 + safe_div(safe_div(high - low, close) * ts_mean(volume, 5), ts_mean(volume, 63))) | 0.307 | 56.12 | 0.01074 | 0.156 | -1.042 | abandon |
| s500-c1-r002 | -1 * ts_zscore(ts_std_dev(ts_returns(close, 1), 63), 126) - safe_div(ts_min_diff(close, 63), ts_mean(close, 63)) | 0.3028 | 15.48 | 0.004349 | 0.1214 | -1.593 | abandon |
| s500-c6-r002 | -1 * safe_div(ts_sum(ts_zscore(volume, 63), 126), 126) * (1 + abs(ts_returns(close, 126))) | 0.302 | 3.245 | 0.003333 | -0.06524 | -0.3728 | abandon |
| s500-c6-r003 | -1 * ts_mean(safe_div(volume, ts_mean(volume, 60)), 20) | 0.2983 | 64.7 | 4.27e-04 | 0.3204 | 0.2213 | abandon |
| s500-c4-r007 | -1 * safe_div(ts_range(high - low, 30), ts_mean(close, 30)) * safe_div(ts_mean(volume, 30), ts_mean(volume, 120)) | 0.2956 | 13.15 | 0.008307 | 0.7943 | -1.111 | abandon |
| s500-c2-r004 | -safe_div(ts_sum(safe_div(open, close) - 1, 20), ts_sum(ts_returns(close, 1), 20)) | 0.2915 | 25.65 | 0.001136 | 0.07163 | 0.2639 | abandon |
| s500-c7-r006 | ts_ir(close, 126) * ts_bollinger_percent(cap, 252, 2.0) | 0.2869 | 4.251 | 0.007487 | -0.1851 | 0.2416 | abandon |
| s500-c6-r002 | -1 * ts_zscore(ts_std_dev(ts_returns(close, 1), 21), 252) | 0.2864 | 22.62 | 0.00374 | 0.1047 | -1.721 | abandon |
| s500-c3-r001 | -1 * ts_zscore(ts_std_dev(ts_returns(close, 1, 0), 21), 252) | 0.2864 | 22.62 | 0.00374 | 0.1047 | -1.721 | abandon |
| s500-c3-r004 | -1 * ts_zscore(ts_std_dev(ts_returns(close, 1), 21), 252) | 0.2864 | 22.62 | 0.00374 | 0.1047 | -1.721 | abandon |
| s500-c6-r001 | 0 - safe_div(ts_mean(safe_div(high - low, close), 63), abs(ts_returns(close, 63))) | 0.286 | 5.207 | 0.001263 | 0.6054 | 0.2029 | abandon |
| s500-c7-r004 | - (ts_scale(ts_std_dev(returns, 20), 252) * ts_scale(safe_div(ts_mean(volume, 5), ts_mean(volume, 60)), 252)) | 0.2853 | 8.223 | -1.48e-04 | -0.6933 | -0.7111 | abandon |
| s500-c6-r004 | ts_zscore(0.5 * ts_std_dev(ts_returns(close, 5), 20) + 0.5 * ts_mean(safe_div(high - low, close), 20), 60) | 0.2852 | 12.21 | -7.04e-04 | 0.431 | 0.38 | abandon |
| s500-c4-r002 | -1 * ts_scale(ts_median(close, 20), 60) | 0.2847 | 10.87 | -0.002136 | 0.3228 | 0.03091 | abandon |
| s500-c1-r006 | ts_zscore(safe_div(ts_mean(safe_div(volume, cap), 5), ts_mean(safe_div(volume, cap), 60)), 60) * ts_returns(close, 5, 1) | 0.2789 | 86.1 | 0.003999 | 0.3053 | -1.025 | abandon |
| s500-c2-r007 | ts_mean(ts_returns(close, 1) * safe_div(volume, ts_mean(volume, 60)), 60) - ts_mean(safe_div(volume, ts_mean(volume, 60)), 60) | 0.2768 | 64.18 | 3.65e-04 | 0.3435 | 0.3559 | abandon |
| s500-c6-r007 | -(ts_std_dev(ts_returns(close, 1), 60) + ts_mean(ts_range(safe_div(high - low, close), 60), 60)) | 0.2768 | 64.18 | 3.65e-04 | 0.3435 | 0.3559 | abandon |
| s500-c5-r003 | -1 * safe_div(ts_mean(volume, 20), ts_mean(volume, 120)) | 0.2766 | 64.09 | 2.38e-04 | 0.3607 | 0.396 | abandon |
| s500-c3-r004 | -1 * safe_div(ts_mean(volume, 5), ts_median(volume, 120)) | 0.2766 | 64.09 | 2.38e-04 | 0.3607 | 0.396 | abandon |
| s500-c4-r005 | -ts_mean(safe_div(high - low, close), 60) - 0.001 * safe_div(cap, ts_mean(cap, 120)) | 0.2766 | 64.09 | 2.38e-04 | 0.3607 | 0.396 | abandon |
| s500-c3-r001 | -1 * ts_mean(safe_div(ts_min(close, 20) - ts_min(low, 20), ts_max(high, 20) - ts_min(low, 20)), 5) | 0.2754 | 17.78 | 5.48e-04 | 0.2353 | -0.2809 | abandon |
| s500-c6-r001 | 0 - ts_mean(safe_div(high - low, close) * safe_div(cap, ts_mean(cap, 21)), 21) | 0.2753 | 11.33 | 0.01269 | -0.03783 | -1.214 | abandon |
| s500-c6-r001 | 0 - ts_mean(safe_div(safe_div(high - low, close) * cap, ts_mean(cap, 21)), 21) | 0.2753 | 11.33 | 0.01269 | -0.03783 | -1.214 | abandon |
| s500-c5-r003 | -1 * ts_std_dev(ts_returns(close, 1), 126) | 0.2746 | 63.95 | 2.88e-04 | 0.454 | 0.2227 | abandon |
| s500-c1-r003 | -1 * ts_std_dev(ts_returns(close, 1), 126) | 0.2746 | 63.95 | 2.88e-04 | 0.454 | 0.2227 | abandon |
| s500-c6-r003 | -1 * ts_std_dev(ts_returns(close, 1), 126) | 0.2746 | 63.95 | 2.88e-04 | 0.454 | 0.2227 | abandon |
| s500-c6-r004 | -1 * (0.5 * ts_std_dev(ts_returns(close, 20), 20) + 0.5 * ts_mean(safe_div(high - low, close), 20)) | 0.2688 | 7.7 | 0.01141 | -0.07329 | -1.236 | abandon |
| s500-c1-r005 | safe_div(close - ts_min(low, 60), ts_max(high, 60) - ts_min(low, 60)) * safe_div(ts_mean(close, 5), ts_max(high, 60)) | 0.2658 | 9.33 | 3.29e-04 | 0.01146 | 0.2358 | abandon |
| s500-c5-r004 | safe_div(close - ts_min(low, 60), ts_max(high, 60) - ts_min(low, 60)) | 0.2658 | 9.33 | 3.29e-04 | 0.01146 | 0.2358 | abandon |
| s500-c1-r005 | safe_div(close - ts_min(low, 60), ts_max(high, 60) - ts_min(low, 60)) | 0.2658 | 9.33 | 3.29e-04 | 0.01146 | 0.2358 | abandon |
| s500-c2-r004 | ts_mean((high - low) / close, 21) - ts_mean((high - low) / close, 63) | 0.2648 | 7.215 | 6.56e-04 | -0.5041 | 0.2608 | abandon |
| s500-c7-r004 | - (ts_scale(ts_std_dev(returns, 20), 252) + ts_scale(safe_div(ts_mean(volume, 5), ts_mean(volume, 60)), 252)) | 0.2638 | 60.56 | 4.14e-04 | 0.1774 | 0.2643 | abandon |
| s500-c6-r001 | 0 - safe_div(ts_mean(safe_div(high - low, close), 21), 0.05 + abs(ts_returns(close, 21))) | 0.2625 | 7.463 | 0.006348 | -0.05693 | -0.5669 | abandon |
| s500-c5-r001 | -1 * safe_div(ts_mean(safe_div(high - low, close), 21), ts_mean(safe_div(high - low, close), 126)) | 0.2599 | 19.51 | -1.89e-04 | -0.9761 | 0.8475 | abandon |
| s500-c2-r005 | -1 * (ts_percentage(safe_div(high - low, close), 21, 0.5) + ts_std_dev(safe_div(high - low, close), 126)) | 0.2599 | 19.51 | -1.89e-04 | -0.9761 | 0.8475 | abandon |
| s500-c5-r003 | ts_delta(close, 147) / ts_mean(close, 147) - ts_delta(close, 21) / ts_mean(close, 21) | 0.2592 | 16.74 | 0.01076 | -0.07694 | 0.5671 | abandon |
| s500-c4-r003 | 0 - ts_std_dev(ts_returns(close, 5), 120) | 0.2568 | 19.52 | -2.40e-04 | -0.985 | 0.8814 | abandon |
| s500-c1-r002 | -1 * (safe_div(ts_max(close, 63), ts_mean(close, 63)) - 1) - ts_std_dev(ts_returns(close, 1), 63) | 0.2515 | 10.6 | 0.01199 | -0.1584 | -1.439 | abandon |
| s500-c2-r002 | safe_div(ts_mean(safe_div(high - low, close), 10), ts_mean(safe_div(high - low, close), 120)) - 1 | 0.2501 | 20.91 | -0.002036 | 0.07734 | 0.7093 | abandon |
| s500-c1-r006 | ts_mean(safe_div(close, open) - 1, 10) - ts_mean(safe_div(open, ts_delta(close, 1) + close) - 1, 10) | 0.2499 | 8.765 | -9.50e-04 | -0.06957 | 0.3274 | abandon |
| s500-c4-r007 | -1 * ts_std_dev(ts_returns(close, 1), 42) | 0.2485 | 19.83 | -1.22e-04 | -0.9676 | 0.7539 | abandon |
| s500-c5-r006 | 0 - ts_median(safe_div(high - low, ts_mean(safe_div(high + low, 2), 20)), 20) | 0.2467 | 14.16 | 0.01223 | -0.1256 | -1.201 | abandon |
| s500-c7-r007 | -1 * ts_mean(safe_div(volume * close, cap), 60) | 0.2458 | 4.148 | 0.007534 | 0.2661 | -1.204 | abandon |
| s500-c7-r006 | -1 * safe_div(ts_mean(safe_div(high - low, close), 10), ts_mean(safe_div(high - low, close), 63)) | 0.2457 | 64.96 | 1.52e-04 | 0.3932 | 0.08245 | abandon |
| s500-c5-r001 | -1 * safe_div(ts_mean(close * volume, 63), cap) | 0.2457 | 64.96 | 1.52e-04 | 0.3932 | 0.08245 | abandon |
| s500-c2-r003 | 0 - safe_div(ts_mean(volume, 5), ts_mean(volume, 63)) | 0.2457 | 64.96 | 1.52e-04 | 0.3932 | 0.08245 | abandon |
| s500-c7-r006 | -1 * ts_bollinger_width(safe_div(high - low, close), 21, 2.0) | 0.2453 | 19.82 | 6.89e-05 | -0.9071 | 0.8296 | abandon |
| s500-c7-r001 | -1 * ts_std_dev(ts_returns(close, 1, 1), 20) | 0.2453 | 19.82 | 6.89e-05 | -0.9071 | 0.8296 | abandon |
| s500-c2-r003 | 0 - safe_div(ts_mean(close, 21) - ts_min(low, 21), ts_max(high, 21) - ts_min(low, 21)) | 0.2453 | 19.82 | 6.89e-05 | -0.9071 | 0.8296 | abandon |
| s500-c2-r003 | -(ts_mean(close, 21) - ts_min(low, 21)) / (ts_max(high, 21) - ts_min(low, 21)) | 0.2453 | 19.82 | 6.89e-05 | -0.9071 | 0.8296 | abandon |
| s500-c5-r004 | -1 * (ts_bollinger_width(returns, 20, 2.0) + safe_div(ts_range(high, 20) - ts_range(low, 20), ts_mean(close, 20))) | 0.2453 | 19.82 | 6.89e-05 | -0.9071 | 0.8296 | abandon |
| s500-c2-r007 | -1 * ts_mean(ts_zscore(ts_returns(cap, 1), 120) * ts_zscore(safe_div(volume, ts_std_dev(close, 60)), 120), 120) | 0.242 | 3.462 | 0.001904 | 0.1203 | 0.3608 | abandon |
| s500-c5-r002 | -ts_mean(safe_div(open - ts_delta(close, 1), ts_mean(high - low, 20)), 3) | 0.2417 | 20.4 | 0.002163 | 0.03064 | 0.2892 | abandon |
| s500-c1-r005 | -1 * safe_div(ts_mean(cap, 5), cap) | 0.2414 | 7.976 | -5.97e-04 | -0.1899 | -0.08665 | abandon |
| s500-c4-r004 | safe_div(ts_ir(ts_returns(close, 1), 20), ts_ir(ts_returns(close, 1), 120)) | 0.2413 | 167.1 | -0.001345 | -0.309 | 2.441 | abandon |
| s500-c4-r007 | -1 * safe_div(ts_range(high - low, 20), ts_mean(close, 20)) * safe_div(ts_mean(volume, 20), ts_mean(volume, 250)) | 0.2389 | 16.68 | 0.008157 | 0.4601 | -0.8009 | abandon |
| s500-c3-r004 | -1 * ts_std_dev(ts_returns(close, 1), 21) | 0.2376 | 16.47 | 0.01223 | -0.1334 | -1.265 | abandon |
| s500-c6-r003 | -1 * ts_mean(safe_div(volume, ts_median(volume, 63)), 10) | 0.2374 | 19.71 | -3.39e-04 | -0.9876 | 0.7466 | abandon |
| s500-c4-r001 | -1 * ts_std_dev(ts_returns(close, 1), 60) | 0.2364 | 19.74 | -2.77e-04 | -0.8658 | 0.738 | abandon |
| s500-c3-r001 | -1 * ts_std_dev(ts_returns(close, 1, 0), 60) | 0.2364 | 19.74 | -2.77e-04 | -0.8658 | 0.738 | abandon |
| s500-c4-r003 | 0 - ts_std_dev(ts_returns(close, 1), 60) | 0.2364 | 19.74 | -2.77e-04 | -0.8658 | 0.738 | abandon |
| s500-c6-r007 | -(ts_std_dev(ts_returns(close, 1), 60) + ts_mean(safe_div(high - low, close), 60)) | 0.2364 | 19.74 | -2.77e-04 | -0.8658 | 0.738 | abandon |
| s500-c4-r003 | 0 - safe_div(ts_std_dev(ts_returns(close, 1), 60), ts_mean(abs(ts_returns(close, 1)), 60)) | 0.2364 | 19.74 | -2.77e-04 | -0.8658 | 0.738 | abandon |
| s500-c6-r001 | 0 - safe_div(ts_mean(safe_div(high - low, close), 21), 0.05 + ts_std_dev(ts_returns(close, 1), 21)) | 0.2363 | 3.025 | 0.01095 | -0.07981 | -1.232 | abandon |
| s500-c7-r007 | -1 * ts_mean(safe_div(volume * close, cap), 20) | 0.2333 | 4.058 | 0.007082 | 0.2454 | -1.162 | abandon |
| s500-c1-r007 | -1 * ts_mean(safe_div(abs(ts_returns(close, 1, 1)), abs(ts_zscore(volume, 20))), 20) | 0.2323 | 9.044 | 0.00613 | 0.2357 | -0.3066 | abandon |
| s500-c1-r003 | -1 * ts_std_dev(ts_returns(close, 1), 63) | 0.2315 | 19.72 | -3.17e-04 | -0.9085 | 0.5859 | abandon |
| s500-c6-r003 | -1 * ts_std_dev(ts_returns(close, 1), 63) | 0.2315 | 19.72 | -3.17e-04 | -0.9085 | 0.5859 | abandon |
| s500-c1-r007 | -1 * ts_std_dev(ts_returns(close, 1, 1), 63) | 0.2315 | 19.72 | -3.17e-04 | -0.9085 | 0.5859 | abandon |
| s500-c5-r003 | -1 * ts_std_dev(ts_returns(close, 1), 63) | 0.2315 | 19.72 | -3.17e-04 | -0.9085 | 0.5859 | abandon |
| s500-c7-r005 | -ts_std_dev(ts_returns(close, 1), 63) / ts_std_dev(ts_returns(cap, 1), 63) | 0.2315 | 19.72 | -3.17e-04 | -0.9085 | 0.5859 | abandon |
| s500-c1-r002 | safe_div(ts_max_diff(close, 63), ts_mean(close, 63)) - ts_std_dev(ts_returns(close, 1), 63) | 0.2315 | 19.72 | -3.17e-04 | -0.9085 | 0.5859 | abandon |
| s500-c1-r007 | -1 * ts_mean(ts_returns(close, 1, 1) * ts_returns(close, 1, 1), 63) | 0.2315 | 19.72 | -3.17e-04 | -0.9085 | 0.5859 | abandon |
| s500-c5-r003 | -1 * safe_div(ts_delta(close, 126), ts_mean(close, 126)) | 0.2279 | 13.73 | -0.006696 | -4.35e-04 | -0.3678 | abandon |
| s500-c4-r006 | ts_sum(ts_returns(close, 1) * ts_zscore(safe_div(volume, ts_mean(volume, 20)), 20), 20) | 0.226 | 27.97 | -0.00405 | -0.2936 | 0.3088 | abandon |
| s500-c7-r003 | -1 * ts_std_dev(ts_returns(close, 1, 0), 20) * ts_mean(safe_div(volume, ts_mean(volume, 20)), 20) | 0.2252 | 9.028 | 0.0107 | -0.1937 | -1.234 | abandon |
| s500-c2-r004 | ts_median(safe_div(high - low, close), 21) - ts_median(safe_div(high - low, close), 63) | 0.2248 | 7.819 | 3.20e-04 | -0.1483 | 0.4944 | abandon |
| s500-c5-r006 | 0 - ts_mean(safe_div(high - low, low), 20) | 0.2248 | 19.83 | -7.65e-05 | -0.9252 | 0.8833 | abandon |
| s500-c7-r001 | -1 * safe_div(ts_mean(volume, 5), ts_mean(volume, 20)) | 0.2248 | 19.83 | -7.65e-05 | -0.9252 | 0.8833 | abandon |
| s500-c6-r005 | -1 * ts_mean(safe_div(high - low, close), 20) * safe_div(cap, cap) | 0.2248 | 19.83 | -7.65e-05 | -0.9252 | 0.8833 | abandon |
| s500-c3-r002 | 0 - ts_median(safe_div(high - low, close), 20) | 0.2248 | 19.83 | -7.65e-05 | -0.9252 | 0.8833 | abandon |
| s500-c6-r004 | -safe_div(ts_mean(volume, 5), ts_mean(volume, 20)) | 0.2248 | 19.83 | -7.65e-05 | -0.9252 | 0.8833 | abandon |
| s500-c7-r007 | safe_div(ts_mean(close, 126), ts_mean(close, 147)) - 1 | 0.2245 | 2.933 | 0.01061 | -0.04592 | 1.05 | abandon |
| s500-c4-r004 | -1 * safe_div(ts_mean(close * volume, 5) - ts_mean(close * volume, 60), ts_std_dev(close * volume, 60)) | 0.224 | 9.927 | -8.38e-04 | 0.5352 | -0.09962 | abandon |
| s500-c3-r006 | ts_ir(ts_median(ts_returns(close, 1), 60), 20) | 0.222 | 3.721 | 0.01071 | -0.4395 | -0.2771 | abandon |
| s500-c3-r001 | -1 * ts_zscore(safe_div(ts_std_dev(ts_returns(close, 1, 0), 21), ts_std_dev(ts_returns(close, 1, 0), 252)), 63) | 0.2216 | 7.887 | 0.001153 | -0.0049 | -0.551 | abandon |
| s500-c6-r002 | -1 * ts_returns(returns, 5) * (1 + ts_zscore(ts_std_dev(returns, 21), 252)) | 0.2189 | 11.65 | 3.12e-04 | 0.122 | 0.03036 | abandon |
| s500-c3-r004 | -1 * ts_zscore(ts_std_dev(ts_returns(close, 1), 21), 63) | 0.217 | 8.348 | 0.001348 | 0.133 | -0.5895 | abandon |
| s500-c5-r002 | -ts_mean(safe_div(open - ts_delta(close, 1), ts_std_dev(high - low, 20)), 5) | 0.2158 | 19.73 | -3.22e-04 | -0.9127 | 0.9307 | abandon |
| s500-c5-r002 | -ts_mean(safe_div(open - ts_delta(close, 1), ts_mean(high - low, 20)), 5) | 0.2158 | 19.73 | -3.22e-04 | -0.9127 | 0.9307 | abandon |
| s500-c1-r001 | -1 * safe_div(safe_div(ts_mean(volume, 5), ts_mean(volume, 20)), ts_std_dev(ts_returns(close, 5), 20)) | 0.2153 | 19.84 | -2.88e-04 | -0.8766 | 0.9433 | abandon |
| s500-c3-r002 | 0 - ts_mean(safe_div(high - low, close), 60) | 0.2152 | 5.357 | 0.01225 | -0.04695 | -1.348 | abandon |
| s500-c6-r006 | -1 * ts_zscore(ts_mean(safe_div(volume, ts_mean(volume, 60)), 15), 60) * ts_delta(ts_sum(ts_returns(close, 1), 15), 15) | 0.2114 | 13.68 | 0.001472 | -0.003885 | 1.629 | abandon |
| s500-c1-r001 | -1 * safe_div(safe_div(volume, ts_mean(volume, 20)), abs(ts_returns(close, 5))) | 0.2109 | 19.77 | -2.12e-04 | -0.9412 | 0.8542 | abandon |
| s500-c4-r001 | -1 * ts_bollinger_width(close, 60, 2.0) | 0.2098 | 7.605 | 0.01011 | -0.1417 | -1.715 | abandon |
| s500-c4-r004 | -1 * safe_div(ts_returns(cap, 20), ts_mean(ts_returns(cap, 250), 20)) * safe_div(cap, close) | 0.2083 | 55.92 | -0.001101 | -1.279 | 0.731 | abandon |
| s500-c1-r005 | -1 * ts_mean(safe_div(volume, cap), 20) / ts_mean(safe_div(volume, cap), 250) / ts_mean(close, 250) * ts_mean(close, 250) | 0.2074 | 4.271 | 0.007782 | 0.002155 | 0.344 | abandon |
| s500-c7-r006 | -1 * safe_div(ts_mean(safe_div(volume * close, cap), 21), ts_mean(safe_div(volume * close, cap), 252)) | 0.2041 | 62.28 | 8.89e-06 | 0.5213 | 0.04841 | abandon |
| s500-c7-r006 | -1 * safe_div(ts_ema(safe_div(volume * close, cap), 21), ts_ema(safe_div(volume * close, cap), 252)) | 0.2041 | 62.28 | 8.89e-06 | 0.5213 | 0.04841 | abandon |
| s500-c1-r002 | -1 * ts_bollinger_position(safe_div(open, close) - 1, 20, 2.0) | 0.2021 | 12.2 | -0.00515 | -0.3912 | 0.128 | abandon |
| s500-c4-r007 | -1 * safe_div(ts_mean(high - low, 20), ts_mean(close, 20)) * safe_div(ts_mean(volume, 20), ts_mean(volume, 60)) | 0.2006 | 7.596 | 0.01024 | -0.06237 | -1.126 | abandon |
| s500-c3-r005 | -1 * ts_mean(safe_div(high - low, close), 5) * ts_mean(safe_div(high - low, close), 60) | 0.2004 | 22.18 | 0.01223 | 0.003886 | -1.39 | optimize |
| s500-c6-r001 | ts_mean(safe_div(volume * close, cap), 63) * (0.5 + ts_returns(close, 63)) | 0.1921 | 7.332 | 0.002656 | 0.2043 | 0.3232 | abandon |
| s500-c6-r007 | -safe_div(close, ts_max(high, 250)) + safe_div(close, ts_max(close, 63)) - 1 | 0.1897 | 62.21 | -2.86e-06 | 0.4979 | 0.1965 | abandon |
| s500-c7-r007 | -1 * safe_div(ts_mean(safe_div(high - low, close), 5), ts_mean(safe_div(high - low, close), 60)) | 0.1879 | 64.98 | 2.03e-04 | 0.472 | 0.3401 | abandon |
| s500-c5-r003 | -1 * safe_div(ts_mean(volume, 5), ts_mean(volume, 60)) | 0.1879 | 64.98 | 2.03e-04 | 0.472 | 0.3401 | abandon |
| s500-c5-r006 | 0 - safe_div(ts_mean(volume, 10), ts_mean(volume, 60)) | 0.1879 | 64.98 | 2.03e-04 | 0.472 | 0.3401 | abandon |
| s500-c4-r007 | -1 * safe_div(ts_mean(volume, 5), ts_mean(volume, 60)) | 0.1879 | 64.98 | 2.03e-04 | 0.472 | 0.3401 | abandon |
| s500-c1-r005 | -1 * safe_div(ts_mean(safe_div(high - low, close), 5), ts_mean(safe_div(high - low, close), 60)) | 0.1879 | 64.98 | 2.03e-04 | 0.472 | 0.3401 | abandon |
| s500-c4-r002 | -1 * ts_mean(safe_div(volume, cap), 60) | 0.1879 | 64.98 | 2.03e-04 | 0.472 | 0.3401 | abandon |
| s500-c4-r002 | -1 * safe_div(ts_range(close, 60), ts_mean(close, 60) * abs(ts_zscore(close, 60)) + ts_mean(close, 60)) | 0.1879 | 64.98 | 2.03e-04 | 0.472 | 0.3401 | abandon |
| s500-c3-r005 | 0 - safe_div(ts_mean(safe_div(high - low, close), 5), ts_mean(safe_div(high - low, close), 60)) | 0.1879 | 64.98 | 2.03e-04 | 0.472 | 0.3401 | abandon |
| s500-c3-r004 | -1 * safe_div(ts_mean(volume, 5), ts_median(volume, 60)) | 0.1879 | 64.98 | 2.03e-04 | 0.472 | 0.3401 | abandon |
| s500-c4-r002 | -1 * safe_div(ts_mean(volume, 60), ts_median(cap, 60)) | 0.1879 | 64.98 | 2.03e-04 | 0.472 | 0.3401 | abandon |
| s500-c3-r005 | -1 * safe_div(safe_div(safe_div(ts_max(close, 60), ts_mean(close, 60)) * safe_div(ts_mean(volume, 10), ts_mean(volume, 60)), cap), 1) | 0.1879 | 64.98 | 2.03e-04 | 0.472 | 0.3401 | abandon |
| s500-c3-r004 | -1 * safe_div(ts_mean(safe_div(high - low, low), 5), ts_median(safe_div(high - low, low), 60)) | 0.1879 | 64.98 | 2.03e-04 | 0.472 | 0.3401 | abandon |
| s500-c3-r006 | -1 * safe_div(ts_mean(safe_div(high - low, close) * volume, 5), ts_mean(safe_div(high - low, close) * volume, 60)) | 0.1879 | 64.98 | 2.03e-04 | 0.472 | 0.3401 | abandon |
| s500-c5-r002 | -(safe_div(ts_mean(volume, 3), ts_median(volume, 60))) | 0.1879 | 64.98 | 2.03e-04 | 0.472 | 0.3401 | abandon |
| s500-c5-r002 | -(safe_div(ts_mean(volume, 20), ts_mean(cap, 60))) | 0.1879 | 64.98 | 2.03e-04 | 0.472 | 0.3401 | abandon |
| s500-c5-r004 | -1 * safe_div(ts_mean(volume, 5), ts_median(volume, 60)) | 0.1879 | 64.98 | 2.03e-04 | 0.472 | 0.3401 | abandon |
| s500-c5-r006 | 0 - safe_div(ts_mean(volume, 5), ts_mean(volume, 60)) | 0.1879 | 64.98 | 2.03e-04 | 0.472 | 0.3401 | abandon |
| s500-c1-r005 | -1 * safe_div(safe_div(ts_mean(volume, 3), ts_mean(volume, 60)), safe_div(cap, ts_mean(cap, 60))) | 0.1879 | 64.98 | 2.03e-04 | 0.472 | 0.3401 | abandon |
| s500-c5-r004 | ts_returns(close, 126) - ts_returns(close, 21) | 0.1874 | 18.54 | 0.009896 | 0.04102 | 0.7305 | abandon |
| s500-c5-r003 | ts_returns(close, 126) - ts_returns(close, 21) | 0.1874 | 18.54 | 0.009896 | 0.04102 | 0.7305 | abandon |
| s500-c7-r006 | ts_returns(close, 126, 1) * ts_bollinger_position(cap, 252, 2.0) | 0.1857 | 3.336 | 0.0111 | -0.2006 | 0.1713 | abandon |
| s500-c6-r006 | ts_returns(close, 5) - safe_div(ts_mean(volume, 5), ts_mean(volume, 60)) | 0.1823 | 19.75 | -4.01e-04 | -0.985 | 0.638 | abandon |
| s500-c2-r001 | -ts_zscore(ts_std_dev(returns, 20), 60) | 0.18 | 8.656 | 0.001266 | 0.11 | -0.5011 | abandon |
| s500-c7-r003 | -1 * ts_ir(close, 20) * ts_mean(safe_div(volume, ts_mean(volume, 20)), 20) | 0.1768 | 19.81 | -4.50e-04 | -0.8658 | 0.6775 | abandon |
| s500-c2-r007 | ts_sum(ts_returns(close, 1) * safe_div(volume, cap), 120) - 2 * ts_sum(ts_returns(close, 1) * safe_div(volume, cap), 20) | 0.1763 | 7.239 | 0.003838 | 0.4479 | 0.3637 | abandon |
| s500-c1-r002 | safe_div(ts_delta(close, 126), close) + safe_div(ts_delta(cap, 126), cap) | 0.1759 | 2.686 | 0.01006 | -0.1604 | 0.4909 | optimize |
| s500-c5-r004 | -1 * (ts_zscore(ts_std_dev(returns, 10), 60) + safe_div(ts_range(high, 20) - ts_range(low, 20), ts_mean(close, 20))) | 0.1731 | 45.82 | 0.001812 | 0.2087 | -1.198 | abandon |
| s500-c3-r001 | -1 * ts_zscore(ts_std_dev(ts_returns(close, 1, 0), 63), 252) | 0.173 | 11.67 | 0.001614 | 0.4508 | -1.786 | abandon |
| s500-c3-r004 | safe_div(close - ts_min(low, 63), ts_max(high, 63) - ts_min(low, 63)) | 0.1714 | 9.294 | 2.48e-04 | 0.2716 | 0.6339 | abandon |
| s500-c5-r004 | -1 * ts_zscore(ts_std_dev(returns, 10), 60) - safe_div(ts_range(high, 10) - ts_range(low, 10), ts_mean(close, 10)) | 0.1688 | 45.8 | 0.001806 | 0.2072 | -1.19 | abandon |
| s500-c2-r006 | ts_zscore(ts_mean(safe_div(abs(ts_returns(close, 1)), close*volume), 5), 63) | 0.1675 | 19.03 | -7.69e-04 | -0.1277 | 0.1647 | abandon |
| s500-c4-r005 | safe_div(ts_returns(close, 120), ts_std_dev(ts_returns(close, 1), 120)) * safe_div(cap, ts_mean(cap, 120)) | 0.1665 | 2.55 | 0.01173 | 8.02e-04 | 0.4157 | abandon |
| s500-c7-r006 | ts_returns(close, 126, 1) * (1 - ts_bollinger_position(cap, 252, 1.0)) | 0.1617 | 3.291 | 0.00606 | 0.018 | 0.1026 | abandon |
| s500-c7-r002 | -1 * safe_div(ts_mean(ts_returns(close, 1), 5), ts_mean(ts_zscore(volume, 63), 5)) | 0.1612 | 81.31 | 2.83e-04 | 0.08433 | -0.03973 | abandon |
| s500-c7-r004 | ts_scale(ts_returns(close, 20), 20) * safe_div(ts_mean(volume, 5), ts_mean(volume, 20)) * safe_div(ts_scale(cap, 252), ts_scale(cap, 20)) | 0.1555 | 15.87 | 0.007422 | -0.1876 | -1.087 | abandon |
| s500-c7-r002 | -1 * ts_zscore(ts_std_dev(ts_returns(close, 1), 21), 126) | 0.1511 | 26.92 | 0.002927 | 0.08933 | -0.2614 | abandon |
| s500-c7-r002 | -1 * safe_div(ts_returns(close, 5), ts_mean(ts_zscore(volume, 63), 5)) | 0.1499 | 9.717 | 8.03e-04 | 0.8078 | -1.641 | abandon |
| s500-c4-r004 | ts_mean(safe_div(close - low, high - low) * safe_div(close - open, high - low), 20) | 0.1493 | 12.07 | 0.001826 | 0.4446 | 0.3025 | abandon |
| s500-c7-r005 | -(ts_mean(safe_div(close - low, high - low), 21) * ts_zscore(ts_mean(safe_div(high - low, close), 21), 63)) | 0.1487 | 20.94 | 0.001558 | 0.1624 | -0.3934 | abandon |
| s500-c5-r004 | ts_returns(close, 63) - ts_returns(close, 10) | 0.1481 | 4.532 | 0.007253 | -0.1031 | 0.2683 | abandon |
| s500-c4-r004 | -1 * safe_div(ts_mean(safe_div(ts_returns(cap, 5), ts_returns(close, 5)), 20), ts_mean(safe_div(ts_returns(cap, 250), ts_returns(close, 250)), 20)) | 0.1472 | 14.24 | -0.001869 | -0.2773 | 0.9208 | abandon |
| s500-c5-r003 | safe_div(ts_mean(close, 126), ts_mean(close, 21)) - 1 | 0.1442 | 4.339 | -0.006694 | 0.1204 | -0.02354 | abandon |
| s500-c2-r007 | -1 * ts_mean(ts_zscore(close, 60) * ts_zscore(safe_div(volume, cap), 60), 60) | 0.1403 | 9.168 | -0.001942 | 0.3781 | 0.8506 | abandon |
| s500-c5-r003 | ts_sum(ts_returns(close, 1) * ts_zscore(volume, 60), 20) | 0.1386 | 27.31 | -0.003417 | -0.261 | 0.07075 | abandon |
| s500-c3-r001 | safe_div(ts_sum(ts_returns(close, 1, 0), 65) - ts_sum(ts_returns(close, 1, 0), 5), 60) | 0.1345 | 4.227 | 0.00626 | -0.08206 | 0.2769 | abandon |
| s500-c6-r003 | safe_div(close - ts_min(close, 126), ts_max(close, 126) - ts_min(close, 126)) | 0.1337 | 6.454 | 0.009647 | -0.01019 | 0.239 | abandon |
| s500-c2-r002 | ts_returns(close, 60) * safe_div(ts_mean(safe_div(volume, cap), 20), ts_mean(safe_div(volume, cap), 250)) | 0.1332 | 4.201 | 0.004976 | -0.2558 | -0.09846 | abandon |
| s500-c4-r006 | ts_sum(ts_returns(close, 1), 63) - ts_sum(ts_returns(close, 1), 5) + 0.0 * ts_zscore(ts_mean(close, 1), 63) | 0.13 | 4.321 | 0.006124 | -0.1055 | 0.2662 | abandon |
| s500-c6-r006 | ts_sum(ts_returns(close, 1), 5) * (safe_div(ts_mean(volume, 5), ts_mean(volume, 60)) - 1) | 0.1294 | 32.96 | -5.31e-04 | -0.3848 | -0.5402 | abandon |
| s500-c7-r004 | ts_scale(safe_div(ts_median(cap, 60), ts_median(volume * close, 60)), 126) | 0.1233 | 3.442 | 0.002366 | 0.35 | 0.417 | abandon |
| s500-c3-r003 | -1 * ts_zscore(ts_mean(cap, 21), 252) + ts_zscore(ts_mean(safe_div(volume * close, cap), 21), 252) | 0.1204 | 8.801 | -0.008341 | 0.01987 | -0.3332 | abandon |
| s500-c2-r004 | safe_div(ts_delta(open, 20), ts_delta(close, 20)) | 0.1178 | 9.717 | -8.06e-05 | -0.1584 | 0.9295 | abandon |
| s500-c7-r005 | -safe_div(ts_returns(close, 10), ts_std_dev(ts_returns(close, 10), 63)) * ts_zscore(safe_div(ts_mean(volume, 10), ts_mean(volume, 63)), 63) | 0.1158 | 14.08 | 0.001239 | -0.02137 | 0.5911 | abandon |
| s500-c7-r005 | -ts_returns(close, 10) * ts_zscore(safe_div(ts_mean(volume, 10), ts_mean(volume, 63)), 63) | 0.1158 | 14.08 | 0.001239 | -0.02137 | 0.5911 | abandon |
| s500-c4-r005 | safe_div(ts_returns(ts_mean(close, 5), 120), ts_std_dev(ts_returns(close, 1), 120)) * (0.5 + 0.5 * safe_div(cap, ts_mean(cap, 120))) | 0.1137 | 3.071 | 0.01102 | -0.3004 | 0.1378 | abandon |
| s500-c5-r001 | ts_returns(close, 21) * ts_zscore(safe_div(ts_mean(volume, 21), ts_mean(volume, 126)), 252) | 0.1103 | 15.08 | 0.001321 | -0.8019 | -0.47 | abandon |
| s500-c5-r005 | -1 * safe_div(volume - ts_mean(volume, 20), safe_div(cap, close)) | 0.09493 | 128.6 | -0.008203 | 0.4225 | -0.7801 | abandon |
| s500-c2-r006 | -ts_zscore(safe_div(ts_mean(volume, 21), cap), 252) | 0.09435 | 4.25 | 0.006986 | 0.2232 | 0.5136 | abandon |
| s500-c2-r007 | ts_returns(close, 60) * safe_div(ts_range(ts_returns(close, 1), 60), ts_std_dev(ts_returns(close, 1), 60)) | 0.09419 | 4.252 | 0.005751 | -0.1656 | 0.2975 | abandon |
| s500-c1-r003 | -1 * safe_div(ts_max(high, 63) - close, ts_max(high, 63) - ts_min(low, 63)) | 0.09295 | 8.428 | -5.72e-07 | -0.3152 | -0.2883 | abandon |
| s500-c7-r007 | -1 * (ts_delta(close, 126) - ts_delta(close, 5)) | 0.09289 | 13.69 | -0.008522 | 0.2817 | -0.3416 | abandon |
| s500-c1-r007 | -1 * ts_returns(close, 10, 1) * ts_zscore(ts_std_dev(ts_returns(close, 1, 1), 10), 60) | 0.08632 | 8.595 | 0.00219 | -0.195 | 0.1851 | abandon |
| s500-c2-r002 | ts_returns(close, 60) * ts_zscore(safe_div(volume, cap), 250) | 0.08577 | 6.877 | -4.90e-05 | -0.4388 | -1.41 | abandon |
| s500-c4-r001 | ts_zscore(safe_div(volume, ts_mean(volume, 20)), 20) * -1 * ts_returns(close, 3) | 0.08473 | 13.36 | 0.004335 | 0.06822 | 0.1317 | abandon |
| s500-c2-r005 | ts_returns(close, 63, 1) * (1 + ts_zscore(ts_mean(safe_div(volume, cap), 21), 252)) | 0.07712 | 4.871 | 0.003412 | -0.3192 | -0.8188 | abandon |
| s500-c7-r006 | -1 * ts_zscore(ts_mean(safe_div(high - low, close), 10), 63) | 0.07631 | 28.09 | 0.002087 | 0.04367 | -0.7833 | abandon |
| s500-c7-r004 | ts_scale(safe_div(1, safe_div(ts_mean(volume, 60) * ts_mean(close, 60), ts_mean(cap, 60))), 126) | 0.0738 | 3.642 | 0.002006 | 0.3397 | -0.1097 | abandon |
| s500-c5-r001 | -1 * ts_zscore(ts_mean(safe_div(high - low, close), 21), 252) | 0.07306 | 4.677 | 0.001989 | 0.01937 | -1.161 | abandon |
| s500-c2-r005 | -1 * ts_zscore(ts_mean(safe_div(high - low, close), 21), 252) | 0.07306 | 4.677 | 0.001989 | 0.01937 | -1.161 | abandon |
| s500-c7-r004 | - (ts_zscore(ts_std_dev(returns, 20), 252) + ts_zscore(safe_div(ts_mean(volume, 20), ts_mean(volume, 60)), 252)) | 0.07303 | 6.85 | 0.001369 | 0.1961 | -1.19 | abandon |
| s500-c5-r004 | ts_returns(close, 63) | 0.07061 | 4.085 | 0.005953 | -0.147 | 0.2939 | abandon |
| s500-c4-r002 | -1 * ts_scale(ts_median(close, 20), 252) | 0.07032 | 2.371 | -0.01316 | 0.1198 | -0.2195 | abandon |
| s500-c2-r007 | ts_sum(ts_returns(close, 1) * safe_div(volume, cap), 60) - 2 * ts_sum(ts_returns(close, 1) * safe_div(volume, cap), 20) | 0.06792 | 16.5 | -2.74e-04 | 0.02181 | 1.208 | abandon |
| s500-c1-r007 | ts_zscore(ts_std_dev(ts_mean(ts_returns(close, 1, 1), 10), 20), 60) | 0.06634 | 18.58 | -0.001752 | -0.02189 | -0.2274 | abandon |
| s500-c3-r001 | safe_div(ts_delta(close, 65), ts_delta(close, 5)) | 0.06358 | 202 | -0.005355 | 0.13 | 0.3346 | abandon |
| s500-c2-r007 | ts_returns(close, 90) * safe_div(ts_mean(safe_div(volume, cap), 60), ts_mean(safe_div(volume, cap), 60)) | 0.0632 | 3.316 | 0.007491 | -0.05059 | 0.5644 | abandon |
| s500-c2-r004 | ts_mean(cap, 20) / ts_mean(cap, 120) - 1 | 0.06176 | 3.234 | 0.007901 | -0.169 | 0.3051 | abandon |
| s500-c2-r004 | safe_div(ts_mean(cap, 20), ts_mean(cap, 120)) - 1 | 0.06176 | 3.234 | 0.007901 | -0.169 | 0.3051 | abandon |
| s500-c2-r004 | -ts_mean(ts_returns(close, 1), 5) * (0 - safe_div(ts_mean(ts_returns(close, 1), 60), ts_std_dev(ts_returns(close, 1), 60))) | 0.05719 | 11.25 | -0.004527 | -0.2305 | 1.161 | abandon |
| s500-c2-r005 | -1 * ts_zscore(ts_mean(ts_range(safe_div(high - low, close), 21), 21), 252) | 0.05704 | 5.254 | 7.79e-04 | 0.4493 | -0.7554 | abandon |
| s500-c1-r006 | ts_sum(safe_div(close, open), 10) - ts_sum(safe_div(open, close), 10) | 0.05624 | 8.688 | -0.002013 | 0.00292 | 0.7234 | abandon |
| s500-c1-r006 | ts_mean(safe_div(close, open) - 1, 10) - ts_mean(safe_div(open, close) - 1, 10) | 0.05624 | 8.688 | -0.002013 | 0.00292 | 0.7234 | abandon |
| s500-c3-r005 | safe_div(ts_delta(close, 63), cap) * safe_div(ts_mean(volume, 60), ts_max(volume, 60)) | 0.04712 | 4.161 | 0.006101 | -0.3697 | -0.1883 | abandon |
| s500-c2-r006 | ts_zscore(safe_div(abs(ts_returns(close, 1)), safe_div(close * volume, ts_median(close * volume, 63))), 63) | 0.04685 | 19.45 | -0.00133 | -0.07914 | 0.8888 | abandon |
| s500-c5-r002 | -ts_zscore(ts_mean(safe_div(volume, cap), 20), 120) | 0.04566 | 5.598 | 0.004385 | 0.2524 | 0.1275 | abandon |
| s500-c2-r001 | -ts_zscore(ts_mean(safe_div(high - low, close), 5), 20) | 0.04368 | 70.03 | 0.001685 | 0.1821 | -1.067 | abandon |
| s500-c3-r004 | -1 * ts_zscore(ts_mean(cap, 21), 252) | 0.04174 | 3.694 | -0.009908 | 0.1273 | -0.289 | abandon |
| s500-c7-r005 | -ts_mean(safe_div(close - low, high - low), 63) * ts_zscore(ts_mean(safe_div(high - low, close), 21), 126) | 0.04128 | 5.739 | 0.002478 | 0.09828 | -0.6707 | abandon |
| s500-c1-r004 | -1 * safe_div(ts_mean(close, 5), ts_mean(close, 120)) * ts_delta(ts_mean(close, 120), 60) | 0.03474 | 2.636 | -0.01098 | -0.04683 | -0.4735 | abandon |
| s500-c3-r001 | -1 * ts_zscore(ts_std_dev(ts_returns(close, 1, 0), 126), 252) | 0.03385 | 9.201 | 6.15e-04 | 0.1776 | -1.538 | abandon |
| s500-c2-r003 | 0 - ts_zscore(ts_mean(safe_div(high - low, close), 5), 21) | 0.02999 | 69.53 | 0.001662 | 0.2002 | -0.9877 | abandon |
| s500-c2-r003 | 0 - ts_zscore(ts_mean((high - low) / close, 5), 21) | 0.02999 | 69.53 | 0.001662 | 0.2002 | -0.9877 | abandon |
| s500-c6-r007 | ts_returns(close, 60) * (0.5 + 0.5 * ts_zscore(volume, 60)) | 0.02676 | 5.57 | 0.00495 | -0.3053 | 0.2426 | abandon |
| s500-c3-r002 | 0 - ts_returns(close, 10) * ts_zscore(safe_div(ts_mean(volume, 5), ts_mean(volume, 60)), 60) | 0.01723 | 15.74 | 0.001478 | -0.4832 | 0.4591 | abandon |
| s500-c6-r007 | ts_returns(close, 60) * (1 + ts_zscore(safe_div(volume, ts_mean(volume, 60)), 21)) | 0.009123 | 5.985 | 0.004484 | -0.2041 | 0.1779 | abandon |
| s500-c2-r007 | safe_div(ts_returns(close, 90), ts_sum(abs(ts_returns(close, 1)), 90) + ts_max(abs(ts_returns(close, 1)), 90)) | 0.005704 | 3.723 | 0.00871 | -0.212 | -0.2477 | abandon |
| s500-c7-r004 | ts_scale(safe_div(close - ts_min(low, 60), ts_max(high, 60) - ts_min(low, 60)), 252) | 6.35e-04 | 8.12 | -0.001414 | 0.5435 | -0.2898 | abandon |
| s500-c5-r002 | -ts_zscore(ts_mean(safe_div(volume, cap), 20), 60) | -0.002566 | 7.492 | 0.00235 | 0.1284 | -0.1633 | abandon |
| s500-c1-r001 | ts_zscore(ts_ema(safe_div(cap, ts_mean(close * volume, 20)), 20), 120) | -0.005548 | 5.092 | 6.09e-04 | 0.3851 | -0.3144 | abandon |
| s500-c3-r002 | safe_div(ts_sum(volume * ts_returns(close, 1), 120), ts_sum(volume * abs(ts_returns(close, 1)), 120)) | -0.007767 | 2.758 | 0.005004 | -0.03204 | 0.3535 | abandon |
| s500-c7-r006 | -1 * ts_zscore(safe_div(volume * close, cap), 252) | -0.008562 | 8.032 | 0.001915 | 0.2391 | -0.09908 | abandon |
| s500-c4-r007 | -1 * ts_mean(ts_ir(ts_returns(close, 1), 126), 63) | -0.01569 | 2.26 | -0.01232 | 0.004598 | -0.6117 | abandon |
| s500-c5-r002 | -(safe_div(ts_mean(volume, 3), ts_median(volume, 60)) - 1) | -0.0203 | 9.232 | 9.41e-04 | 0.6697 | -0.3601 | abandon |
| s500-c4-r002 | -1 * ts_zscore(ts_mean(safe_div(volume, cap), 60), 120) | -0.02444 | 3.741 | 0.006118 | 0.1517 | 0.3897 | abandon |
| s500-c1-r002 | -1 * ts_zscore(safe_div(safe_div(volume, cap), ts_mean(safe_div(volume, cap), 20)), 60) * safe_div(close, cap) | -0.0384 | 27.6 | -0.001806 | -0.09126 | -0.8984 | abandon |
| s500-c5-r001 | -1 * ts_zscore(safe_div(ts_mean(close * volume, 63), cap), 252) | -0.04196 | 3.224 | 0.001464 | 0.009609 | 0.1073 | abandon |
| s500-c1-r006 | ts_ir(ts_returns(close, 1, 1), 63) | -0.04235 | 4.088 | 0.007161 | -0.2248 | -0.2299 | abandon |
| s500-c5-r001 | ts_returns(close, 21) * ts_zscore(safe_div(ts_mean(volume, 21), ts_mean(volume, 126)), 126) | -0.04734 | 15.39 | 1.64e-04 | -0.5629 | -0.6005 | abandon |
| s500-c2-r002 | safe_div(ts_returns(close, 60), ts_std_dev(returns, 60)) * safe_div(ts_mean(high - low, 10), ts_mean(high - low, 20)) | -0.04892 | 4.696 | 0.006405 | -0.2685 | -0.5579 | abandon |
| s500-c2-r007 | safe_div(ts_returns(close, 60), ts_std_dev(ts_returns(close, 1), 60)) | -0.04892 | 4.696 | 0.006405 | -0.2685 | -0.5579 | abandon |
| s500-c5-r001 | ts_returns(close, 21) * ts_zscore(ts_mean(volume, 21), 126) | -0.05053 | 7 | -4.03e-04 | -0.8356 | -0.08716 | abandon |
| s500-c3-r006 | ts_ir(ts_returns(close, 1), 60) | -0.05481 | 4.221 | 0.006887 | -0.2534 | -0.2328 | abandon |
| s500-c2-r005 | ts_returns(close, 126, 1) * ts_delta(ts_zscore(ts_mean(safe_div(volume, cap), 21), 252), 21) | -0.05843 | 24.02 | -4.12e-04 | -0.1975 | -1.345 | abandon |
| s500-c2-r002 | ts_returns(close, 60) * ts_zscore(safe_div(ts_mean(safe_div(volume, cap), 20), ts_mean(safe_div(volume, cap), 250)), 120) | -0.06252 | 7.003 | 7.62e-04 | -0.1735 | -1.194 | abandon |
| s500-c7-r004 | ts_scale(safe_div(ts_mean(cap, 60), ts_median(safe_div(volume, 1) * close, 60)), 60) | -0.06468 | 6.251 | 0.001244 | 0.1739 | 0.08426 | abandon |
| s500-c1-r001 | ts_zscore(safe_div(cap, ts_mean(close * volume, 60)), 120) | -0.06535 | 4.213 | -1.44e-04 | 0.03418 | -0.596 | abandon |
| s500-c2-r007 | ts_mean(ts_returns(close, 1) * safe_div(volume, ts_mean(volume, 60)), 20) | -0.07836 | 12.26 | -0.004954 | -0.37 | 1.169 | abandon |
| s500-c2-r006 | -(ts_zscore(ts_mean(safe_div(volume, cap), 21), 252) - ts_mean(ts_zscore(safe_div(volume, cap), 252), 63)) | -0.07927 | 5.455 | 0.004169 | 0.1022 | 0.09708 | abandon |
| s500-c6-r006 | ts_delta(ts_mean(ts_zscore(close, 60), 20), 20) | -0.08054 | 13.65 | -0.004187 | 0.3269 | 0.1389 | abandon |
| s500-c2-r004 | ts_mean(ts_returns(cap, 5), 20) - ts_mean(ts_returns(cap, 5), 120) | -0.08959 | 11.33 | -0.004131 | 0.006718 | -0.295 | abandon |
| s500-c6-r002 | -1 * ts_zscore(volume, 126) * (1 + abs(ts_returns(close, 126))) | -0.09531 | 9.673 | 8.80e-04 | 0.5279 | -0.2544 | abandon |
| s500-c6-r006 | ts_returns(close, 15) - ts_zscore(ts_mean(volume, 15), 60) | -0.09621 | 8.619 | 0.00112 | -0.0563 | 0.05942 | abandon |
| s500-c2-r005 | ts_returns(close, 126, 1) * ts_delta(ts_zscore(ts_mean(safe_div(volume * close, cap), 21), 252), 21) | -0.1042 | 13.43 | -0.002141 | -0.6195 | -0.8481 | abandon |
| s500-c5-r003 | ts_sum(ts_returns(close, 1) * ts_zscore(volume, 20) * ts_zscore(volume, 20), 60) | -0.1053 | 5.412 | -0.002564 | -0.174 | 0.401 | abandon |
| s500-c3-r001 | -1 * ts_zscore(safe_div(ts_mean(safe_div(volume, cap), 5), ts_mean(safe_div(volume, cap), 60)), 60) | -0.1077 | 11.47 | -7.21e-04 | -0.3112 | -0.1676 | abandon |
| s500-c3-r005 | -1 * safe_div(ts_mean(volume, 10), cap) * (1 - safe_div(close, ts_max(close, 60))) | -0.1133 | 9.038 | 0.001788 | -0.552 | -0.0868 | abandon |
| s500-c5-r004 | safe_div(ts_mean(close, 60) - ts_max(high, 60), ts_max(high, 60) - ts_min(low, 60)) * (safe_div(volume, ts_mean(volume, 60)) - 1) | -0.1191 | 124.7 | -0.006294 | 0.1775 | -0.3904 | abandon |
| s500-c5-r005 | ts_mean(safe_div(open - ts_delta(close, 1), ts_delta(close, 1)), 3) | -0.1197 | 62.55 | -0.00142 | -0.463 | 0.6535 | abandon |
| s500-c7-r007 | -1 * (safe_div(ts_mean(volume, 5), ts_mean(volume, 60)) - ts_median(safe_div(ts_mean(volume, 5), ts_mean(volume, 60)), 60)) | -0.1251 | 15.91 | -6.98e-04 | 0.1033 | -0.06168 | abandon |
| s500-c3-r002 | ts_zscore(safe_div(volume * ts_returns(close, 1), ts_mean(volume, 60)), 120) | -0.1266 | 179.5 | -0.01552 | -0.4977 | -0.003586 | abandon |
| s500-c2-r001 | -ts_zscore(safe_div(volume, ts_median(volume, 60)), 60) * safe_div(ts_std_dev(cap, 60), ts_mean(cap, 60)) | -0.1274 | 118.3 | -0.007351 | -0.3076 | -0.8532 | abandon |
| s500-c7-r007 | -1 * ts_zscore(safe_div(ts_mean(volume, 5), ts_mean(volume, 60)), 60) | -0.1354 | 12.02 | 2.96e-04 | -0.01462 | 0.3 | abandon |
| s500-c3-r001 | -1 * ts_zscore(safe_div(safe_div(ts_sum(volume, 5), ts_mean(cap, 60)), safe_div(ts_mean(volume, 60), ts_mean(cap, 60))), 60) | -0.1354 | 12.02 | 2.96e-04 | -0.01462 | 0.3 | abandon |
| s500-c6-r003 | -1 * ts_zscore(safe_div(ts_mean(volume, 5), ts_mean(volume, 60)), 60) | -0.1354 | 12.02 | 2.96e-04 | -0.01462 | 0.3 | abandon |
| s500-c4-r007 | -1 * ts_zscore(safe_div(ts_mean(volume, 5), ts_mean(volume, 60)), 60) | -0.1354 | 12.02 | 2.96e-04 | -0.01462 | 0.3 | abandon |
| s500-c4-r004 | -1 * safe_div(ts_zscore(volume, 20), ts_std_dev(ts_returns(close, 1), 20)) | -0.1373 | 21.13 | 0.005914 | -0.02726 | -1.69 | abandon |
| s500-c5-r004 | -1 * safe_div(ts_mean(volume, 5) - ts_median(volume, 60), ts_std_dev(volume, 60)) | -0.1416 | 9.593 | 4.78e-04 | 0.5363 | -0.1571 | abandon |
| s500-c6-r002 | -1 * ts_std_dev(ts_returns(close, 1), 63) * (1 + ts_extreme_ratio(ts_returns(close, 1), 63)) + 0 * ts_count_nans(close, 63) | -0.147 | 3.734 | -0.004129 | 0.04072 | 0.9832 | abandon |
| s500-c4-r005 | -ts_zscore(ts_mean(volume, 5), 60) | -0.1494 | 11.56 | 8.45e-04 | -0.0825 | 0.2604 | abandon |
| s500-c6-r004 | -safe_div(ts_mean(volume, 5) - ts_mean(volume, 60), ts_std_dev(volume, 60)) - ts_count_nans(volume, 60) | -0.1546 | 11.74 | 8.00e-04 | -0.08566 | 0.325 | abandon |
| s500-c4-r004 | -1 * safe_div(ts_mean(volume, 5) - ts_mean(volume, 60), ts_std_dev(volume, 60)) * (1 + ts_mean(ts_returns(close, 5), 5)) | -0.1546 | 11.74 | 8.00e-04 | -0.08566 | 0.325 | abandon |
| s500-c2-r007 | ts_mean(ts_returns(close, 1) * safe_div(safe_div(volume, ts_mean(volume, 60)), ts_extreme_ratio(volume, 60)), 20) | -0.1727 | 11.98 | -0.003789 | -0.06749 | 0.4443 | abandon |
| s500-c5-r002 | -ts_zscore(ts_mean(volume, 3), 60) | -0.1971 | 13.06 | -1.75e-04 | 0.3279 | -0.2004 | abandon |
| s500-c7-r004 | ts_scale(safe_div(close - ts_min(low, 60), ts_max(high, 60) - ts_min(low, 60)), 60) | -0.1977 | 9.224 | -0.005359 | -0.2341 | -0.03329 | abandon |
| s500-c2-r001 | -ts_percentage(volume, 60, 0.5) * (1 - 0.5 * ts_zscore(cap, 60)) | -0.1978 | 7.677 | 2.58e-04 | -0.7246 | 0.2504 | abandon |
| s500-c5-r004 | -1 * ts_zscore(volume, 60) * (1 - safe_div(close - ts_min(low, 20), ts_max(high, 20) - ts_min(low, 20))) | -0.2026 | 13.98 | -0.002048 | 0.3593 | -0.855 | abandon |
| s500-c5-r004 | -1 * (ts_zscore(volume, 60) * (1 - safe_div(close - ts_min(low, 20), ts_max(high, 20) - ts_min(low, 20)))) | -0.2026 | 13.98 | -0.002048 | 0.3593 | -0.855 | abandon |
| s500-c5-r005 | -1 * ts_zscore(safe_div(volume - ts_mean(volume, 20), safe_div(cap, close)), 60) | -0.2147 | 107.5 | -0.004347 | -1.029 | -1.247 | abandon |
| s500-c2-r001 | -(ts_zscore(volume, 60) - ts_zscore(cap, 60)) | -0.2191 | 7.143 | 0.002786 | -0.2982 | -0.3219 | abandon |
| s500-c1-r005 | -1 * ts_zscore(safe_div(safe_div(ts_mean(volume, 3), ts_mean(volume, 60)), safe_div(cap, ts_mean(cap, 60))), 60) | -0.2238 | 12.52 | -0.001864 | -0.398 | 0.0267 | abandon |
| s500-c5-r003 | ts_sum(ts_returns(close, 1) * ts_zscore(volume, 20), 60) | -0.2239 | 8.773 | -0.005236 | -0.3313 | 0.1243 | abandon |
| s500-c1-r005 | -1 * safe_div(ts_zscore(volume, 60), safe_div(cap, ts_mean(cap, 60))) | -0.2268 | 12.77 | -5.26e-04 | 0.4581 | -0.413 | abandon |
| s500-c7-r004 | ts_scale(ts_returns(close, 20), 60) * safe_div(ts_mean(volume, 5), ts_mean(volume, 20)) * safe_div(cap, ts_mean(cap, 252)) | -0.2273 | 9.087 | -0.003092 | 0.005236 | -0.2833 | abandon |
| s500-c6-r006 | ts_delta(ts_zscore(ts_mean(close, 15), 60), 15) - ts_zscore(ts_mean(volume, 15), 60) | -0.2277 | 8.311 | -0.001867 | -0.3197 | 0.04701 | abandon |
| s500-c7-r002 | -1 * (ts_zscore(volume, 63) - ts_mean(ts_returns(close, 1), 5)) | -0.2387 | 12.56 | -4.23e-04 | 0.506 | -0.1869 | abandon |
| s500-c4-r007 | -1 * ts_zscore(volume, 60) | -0.2395 | 12.89 | -4.14e-04 | 0.5408 | -0.1923 | abandon |
| s500-c4-r006 | ts_returns(close, 10) + 0.1 * ts_bollinger_position(close, 20, 2.0) - 0.05 * safe_div(ts_range(high, 10) - ts_range(low, 60), close) | -0.2544 | 9.426 | 0.004119 | -0.2935 | -0.3454 | abandon |
| s500-c1-r006 | safe_div(ts_mean(safe_div(volume, cap), 5), ts_mean(safe_div(volume, cap), 60)) * ts_returns(close, 5, 1) | -0.2575 | 11.06 | -0.004462 | -0.2947 | 0.1686 | abandon |
| s500-c3-r004 | -1 * ts_zscore(volume, 5) + 0 * ts_mean(safe_div(ts_mean(volume, 5), ts_median(volume, 60)), 1) | -0.2607 | 152.5 | -0.004607 | -0.6095 | -1.335 | abandon |
| s500-c6-r007 | ts_zscore(ts_returns(close, 60), 63) + ts_zscore(ts_delta(safe_div(volume, ts_mean(volume, 60)), 5), 63) | -0.283 | 8.227 | -0.003119 | -0.3107 | -0.6226 | abandon |
| s500-c3-r004 | safe_div(close - ts_min(low, 63), ts_max(high, 63) - ts_min(low, 63)) * ts_zscore(ts_returns(close, 21), 63) | -0.285 | 8.733 | -0.007135 | -0.5776 | 0.287 | abandon |
| s500-c4-r001 | safe_div(ts_returns(close, 20), ts_std_dev(ts_returns(close, 1), 20)) | -0.3087 | 7.041 | 7.36e-04 | -0.3238 | 0.04397 | abandon |
| s500-c3-r003 | ts_returns(close, 5) * safe_div(ts_mean(volume, 5), ts_mean(volume, 60)) | -0.3096 | 10.75 | -0.002648 | 0.2354 | 0.1943 | abandon |
| s500-c6-r006 | ts_returns(close, 5) * safe_div(ts_mean(volume, 5), ts_mean(volume, 60)) | -0.3096 | 10.75 | -0.002648 | 0.2354 | 0.1943 | abandon |
| s500-c3-r006 | ts_ir(ts_returns(close, 1), 20) | -0.3175 | 7.044 | 6.33e-04 | -0.3156 | 0.02451 | abandon |
| s500-c3-r003 | ts_returns(close, 5) * safe_div(safe_div(ts_mean(volume, 5), ts_mean(volume, 60)), ts_std_dev(safe_div(ts_mean(volume, 5), ts_mean(volume, 60)), 60)) | -0.3229 | 10.98 | -0.002543 | -0.09669 | 0.1463 | abandon |
| s500-c5-r005 | ts_mean(safe_div(open - ts_ema(close, 5), ts_ema(close, 5)), 3) | -0.3277 | 21.51 | -0.002475 | 0.0527 | -0.1388 | abandon |
| s500-c1-r002 | -1 * ts_zscore(safe_div(safe_div(volume, cap), ts_mean(safe_div(volume, cap), 20)), 60) * safe_div(cap, close) | -0.3434 | 15.88 | -0.001566 | 0.3574 | 1.232 | abandon |
| s500-c3-r002 | ts_zscore(safe_div(ts_sum(volume * ts_returns(close, 1), 120), ts_sum(volume, 120)), 120) | -0.3513 | 3.494 | -0.002503 | -0.191 | -0.8113 | abandon |
| s500-c5-r004 | -1 * ts_zscore(ts_mean(volume, 5), 20) | -0.3669 | 16.54 | -5.64e-04 | 0.1613 | 0.273 | abandon |
| s500-c2-r004 | -ts_mean(ts_returns(close, 1), 5) * (1 - 2 * safe_div(ts_std_dev(ts_returns(close, 2), 60), ts_std_dev(ts_returns(close, 1), 60))) | -0.3871 | 12.32 | -0.002996 | -0.08225 | 0.1232 | abandon |
| s500-c1-r001 | ts_zscore(safe_div(abs(cap), ts_mean(close * safe_div(volume, volume), 20) * volume), 60) | -0.4227 | 15.87 | -0.002244 | 0.1849 | -0.08289 | abandon |
| s500-c1-r002 | -1 * ts_zscore(safe_div(open, ts_delta(close, 1) + close) - 1, 60) | -0.4231 | 159.1 | -0.01309 | -0.7219 | -0.4508 | abandon |
| s500-c1-r002 | -1 * ts_zscore(safe_div(open, close) - 1, 20) | -0.4809 | 157.7 | -0.01046 | -0.5587 | -0.6222 | abandon |
| s500-c7-r007 | safe_div(close, ts_mean(close, 5)) - 1 | -0.4979 | 14.6 | -0.00375 | -0.05373 | 0.0463 | abandon |
| s500-c4-r006 | ts_zscore(ts_returns(close, 1), 200) + 0.0 * ts_returns(close, 1) | -0.5108 | 157.8 | -0.01407 | -0.6999 | -0.4868 | abandon |
| s500-c2-r004 | safe_div(ts_returns(close, 3), ts_range(ts_returns(close, 3), 60)) | -0.6074 | 15.61 | -0.001882 | -0.2091 | -0.08476 | abandon |

## Figures

| rank | factor | hypothesis | run | IS | OOS | holdout | decision | figure |
|---|---|---|---|---|---|---|---|---|
| 1 | `H03-F02` | 日内位置信号：收盘价处于当日高低区间顶部的股票未来收益倾向于回吐 | `s500-c7-r003` | 2.210 | 0.150 | 0.629 | optimize | `figures/rank001_s500-c7-r003_H03-F02.png` |
| 2 | `H03-F02` | 指数收盘位置(收盘在全日区间中的相对位置)均值回归 | `s500-c6-r005` | 2.164 | -0.031 | 0.088 | optimize | `figures/rank002_s500-c6-r005_H03-F02.png` |
| 3 | `H03-F01` | 指数收盘位置(收盘在全日区间中的相对位置)均值回归 | `s500-c6-r005` | 1.683 | 0.121 | -0.450 | optimize | `figures/rank003_s500-c6-r005_H03-F01.png` |
| 4 | `H03-F01` | 日内收盘定位：尾盘买压的短期消退与反转检验（SP500截面） | `s500-c4-r002` | 1.683 | 0.121 | -0.450 | optimize | `figures/rank004_s500-c4-r002_H03-F01.png` |
| 5 | `H03-F01` | 异常成交量后的短期折价：资金流冲击回补 | `s500-c4-r001` | 1.425 | 0.913 | 0.638 | optimize | `figures/rank005_s500-c4-r001_H03-F01.png` |
| 6 | `H04-F02` | 横截面短窗反转：数日内大幅上涨的个股随后短期回调 | `s500-c5-r004` | 1.380 | 0.434 | -0.110 | accept | `figures/rank006_s500-c5-r004_H04-F02.png` |
| 7 | `H01-F02` | Short-horizon reversal conditioned on volume-normalized drawdown from  | `s500-c4-r004` | 1.333 | 0.101 | 0.395 | optimize | `figures/rank007_s500-c4-r004_H01-F02.png` |
| 8 | `H03-F02` | Short-Horizon Overreaction Reversal | `s500-c6-r007` | 1.322 | 0.115 | 0.591 | accept | `figures/rank008_s500-c6-r007_H03-F02.png` |
| 9 | `H01-F01` | Short-horizon reversal conditioned on volume-normalized drawdown from  | `s500-c4-r004` | 1.304 | 0.048 | -0.165 | optimize | `figures/rank009_s500-c4-r004_H01-F01.png` |
| 10 | `H04-F02` | Compression-breakout: volatility contraction preceding directional exp | `s500-c5-r005` | 1.285 | 0.385 | 1.652 | optimize | `figures/rank010_s500-c5-r005_H04-F02.png` |
| 11 | `H01-F02` | 量价背离：放量下跌后的短期反转不足 | `s500-c7-r006` | 1.281 | 0.158 | 0.627 | abandon | `figures/rank011_s500-c7-r006_H01-F02.png` |
| 12 | `H01-F03` | 短窗口日收益累积反转：过度反应修正 | `s500-c4-r001` | 1.281 | 0.198 | 0.568 | optimize | `figures/rank012_s500-c4-r001_H01-F03.png` |
| 13 | `H02-F01` | Volume-confirmed price pressure: moves on abnormal volume reverse hard | `s500-c4-r003` | 1.277 | 0.257 | 0.744 | optimize | `figures/rank013_s500-c4-r003_H02-F01.png` |
| 14 | `H03-F03` | 急涨后放量创区间新高的透支反转 | `s500-c3-r002` | 1.277 | 0.257 | 0.744 | optimize | `figures/rank014_s500-c3-r002_H03-F03.png` |
| 15 | `H01-F01` | 短窗口日收益累积反转：过度反应修正 | `s500-c4-r001` | 1.272 | 0.085 | 0.801 | abandon | `figures/rank015_s500-c4-r001_H01-F01.png` |
| 16 | `H01-F01` | 短期收益反转：日内过热与随后均值回归 | `s500-c7-r001` | 1.272 | 0.085 | 0.801 | abandon | `figures/rank016_s500-c7-r001_H01-F01.png` |
| 17 | `H01-F01` | 短期反转：5日累计收益的横截面回归 | `s500-c3-r001` | 1.272 | 0.085 | 0.801 | abandon | `figures/rank017_s500-c3-r001_H01-F01.png` |
| 18 | `H01-F03` | 短期超买回撤：5日收益的反转 | `s500-c7-r007` | 1.272 | 0.085 | 0.801 | abandon | `figures/rank018_s500-c7-r007_H01-F03.png` |
| 19 | `H01-F01` | Short-horizon cross-sectional reversal of large recent moves in S&P 50 | `s500-c6-r003` | 1.272 | 0.085 | 0.801 | abandon | `figures/rank019_s500-c6-r003_H01-F01.png` |
| 20 | `H02-F01` | 短期反转：最近数日累计涨幅较高的股票在未来数周跑输 | `s500-c5-r003` | 1.272 | 0.085 | 0.801 | abandon | `figures/rank020_s500-c5-r003_H02-F01.png` |
| 21 | `H04-F02` | Short-horizon adjusted-close reversal: last week's winners underperfor | `s500-c4-r007` | 1.267 | 0.301 | 0.774 | optimize | `figures/rank021_s500-c4-r007_H04-F02.png` |
| 22 | `H01-F03` | Short-horizon idiosyncratic reversal: abnormal recent move relative to | `s500-c4-r003` | 1.261 | 0.148 | 0.631 | optimize | `figures/rank022_s500-c4-r003_H01-F03.png` |
| 23 | `H01-F03` | Short-horizon cross-sectional reversal of large recent moves in S&P 50 | `s500-c6-r003` | 1.260 | 0.090 | 0.776 | abandon | `figures/rank023_s500-c6-r003_H01-F03.png` |
| 24 | `H03-F01` | 短期反转对照：过去一周累计涨幅越高，未来一周收益越低 | `s500-c2-r003` | 1.254 | 0.077 | 0.773 | optimize | `figures/rank024_s500-c2-r003_H03-F01.png` |
| 25 | `H01-F02` | 短窗口日收益累积反转：过度反应修正 | `s500-c4-r001` | 1.254 | 0.077 | 0.773 | optimize | `figures/rank025_s500-c4-r001_H01-F02.png` |
| 26 | `H01-F01` | 短期超买回撤：5日收益的反转 | `s500-c7-r007` | 1.254 | 0.077 | 0.773 | optimize | `figures/rank026_s500-c7-r007_H01-F01.png` |
| 27 | `H04-F01` | Short-horizon adjusted-close reversal: last week's winners underperfor | `s500-c4-r007` | 1.254 | 0.077 | 0.773 | optimize | `figures/rank027_s500-c4-r007_H04-F01.png` |
| 28 | `H03-F02` | 短期反转对照：过去一周累计涨幅越高，未来一周收益越低 | `s500-c2-r003` | 1.254 | 0.077 | 0.773 | optimize | `figures/rank028_s500-c2-r003_H03-F02.png` |
| 29 | `H01-F02` | 短期反转：5 日收益的横截面负向预期 | `s500-c1-r005` | 1.254 | 0.077 | 0.773 | optimize | `figures/rank029_s500-c1-r005_H01-F02.png` |
| 30 | `H04-F01` | 横截面短窗反转：数日内大幅上涨的个股随后短期回调 | `s500-c5-r004` | 1.254 | 0.077 | 0.773 | abandon | `figures/rank030_s500-c5-r004_H04-F01.png` |
| 31 | `H01-F01` | 横截面短期反转：5日累计收益越高的股票未来1个月相对收益越低 | `s500-c7-r003` | 1.254 | 0.077 | 0.773 | optimize | `figures/rank031_s500-c7-r003_H01-F01.png` |
| 32 | `H04-F01` | Cross-sectional short-horizon reversal conditional on not being a larg | `s500-c7-r002` | 1.254 | 0.077 | 0.773 | optimize | `figures/rank032_s500-c7-r002_H04-F01.png` |
| 33 | `H01-F01` | Short-horizon idiosyncratic reversal: abnormal recent move relative to | `s500-c4-r003` | 1.252 | 0.147 | 0.607 | optimize | `figures/rank033_s500-c4-r003_H01-F01.png` |
| 34 | `H03-F01` | Short-Horizon Overreaction Reversal | `s500-c6-r007` | 1.252 | 0.147 | 0.607 | accept | `figures/rank034_s500-c6-r007_H03-F01.png` |
| 35 | `H03-F02` | 异常成交量后的短期折价：资金流冲击回补 | `s500-c4-r001` | 1.242 | 0.094 | 0.755 | abandon | `figures/rank035_s500-c4-r001_H03-F02.png` |
| 36 | `H02-F03` | Short-horizon overreaction: multi-day return reversal after volume-str | `s500-c2-r002` | 1.242 | 0.094 | 0.755 | optimize | `figures/rank036_s500-c2-r002_H02-F03.png` |
| 37 | `H02-F02` | Short-horizon overreaction: multi-day return reversal after volume-str | `s500-c2-r002` | 1.241 | 0.093 | 0.758 | optimize | `figures/rank037_s500-c2-r002_H02-F02.png` |
| 38 | `H02-F01` | Short-horizon overreaction: multi-day return reversal after volume-str | `s500-c2-r002` | 1.241 | 0.093 | 0.758 | abandon | `figures/rank038_s500-c2-r002_H02-F01.png` |
| 39 | `H02-F01` | Short-horizon reversal of risk-adjusted 5-day closes (s10078 universe) | `s500-c4-r006` | 1.241 | 0.093 | 0.758 | abandon | `figures/rank039_s500-c4-r006_H02-F01.png` |
| 40 | `H02-F02` | Overnight-versus-intraday return gap persistence in S&P constituents | `s500-c2-r005` | 1.226 | 0.604 | 1.472 | abandon | `figures/rank040_s500-c2-r005_H02-F02.png` |
| 41 | `H03-F01` | Residual size within the index as a liquidity-friction premium | `s500-c3-r003` | 1.221 | 0.774 | 0.622 | abandon | `figures/rank041_s500-c3-r003_H03-F01.png` |
| 42 | `H02-F03` | Range expansion as unresolved volatility that mean-reverts | `s500-c3-r003` | 1.217 | 0.283 | 0.707 | optimize | `figures/rank042_s500-c3-r003_H02-F03.png` |
| 43 | `H02-F01` | Overnight-versus-intraday return gap persistence in S&P constituents | `s500-c2-r005` | 1.215 | -0.044 | 0.914 | abandon | `figures/rank043_s500-c2-r005_H02-F01.png` |
| 44 | `H01-F01` | 短期反转：5 日收益的横截面负向预期 | `s500-c1-r005` | 1.212 | 0.086 | 0.913 | optimize | `figures/rank044_s500-c1-r005_H01-F01.png` |
| 45 | `H03-F01` | Index pullback toward its own lower trading band: close-to-band positi | `s500-c7-r002` | 1.208 | 0.194 | 0.483 | abandon | `figures/rank045_s500-c7-r002_H03-F01.png` |
| 46 | `H02-F01` | Range-position exhaustion: closes pinned near the top of their own rec | `s500-c7-r004` | 1.174 | 0.147 | 0.548 | accept | `figures/rank046_s500-c7-r004_H02-F01.png` |
| 47 | `H02-F02` | Range-position exhaustion: closes pinned near the top of their own rec | `s500-c7-r004` | 1.174 | 0.147 | 0.548 | optimize | `figures/rank047_s500-c7-r004_H02-F02.png` |
| 48 | `H01-F03` | Short-horizon reversal conditioned on volume-normalized drawdown from  | `s500-c4-r004` | 1.168 | 0.115 | 0.608 | abandon | `figures/rank048_s500-c4-r004_H01-F03.png` |
| 49 | `H02-F02` | Volume-confirmed price pressure: moves on abnormal volume reverse hard | `s500-c4-r003` | 1.165 | 0.191 | 0.432 | abandon | `figures/rank049_s500-c4-r003_H02-F02.png` |
| 50 | `H01-F02` | Short-horizon cross-sectional reversal of large recent moves in S&P 50 | `s500-c6-r003` | 1.157 | 0.169 | 0.650 | abandon | `figures/rank050_s500-c6-r003_H01-F02.png` |
| 51 | `H02-F02` | 高低区间位置经波动率标准化后的短期反转 | `s500-c6-r004` | 1.148 | 0.365 | -0.511 | optimize | `figures/rank051_s500-c6-r004_H02-F02.png` |
| 52 | `H04-F03` | Market-beta amplification of the broad-index reversal signal, measured | `s500-c1-r001` | 1.143 | 0.314 | 0.430 | optimize | `figures/rank052_s500-c1-r001_H04-F03.png` |
| 53 | `H03-F01` | 日内位置信号：收盘价处于当日高低区间顶部的股票未来收益倾向于回吐 | `s500-c7-r003` | 1.137 | 0.081 | -0.390 | optimize | `figures/rank053_s500-c7-r003_H03-F01.png` |
| 54 | `H03-F02` | 日内收盘定位：尾盘买压的短期消退与反转检验（SP500截面） | `s500-c4-r002` | 1.137 | 0.081 | -0.390 | optimize | `figures/rank054_s500-c4-r002_H03-F02.png` |
| 55 | `H03-F03` | Short-Horizon Overreaction Reversal | `s500-c6-r007` | 1.090 | -0.061 | 0.912 | accept | `figures/rank055_s500-c6-r007_H03-F03.png` |
| 56 | `H03-F01` | Index-level flow-driven overreaction: recent-move extremity against tr | `s500-c2-r005` | 1.080 | 0.147 | 0.318 | abandon | `figures/rank056_s500-c2-r005_H03-F01.png` |
| 57 | `H05-F03` | 短期相对弱势股的超跌反弹（强制卖压回补） | `s500-c5-r002` | 1.074 | 0.021 | 0.293 | accept | `figures/rank057_s500-c5-r002_H05-F03.png` |
| 58 | `H02-F03` | Price position inside its own recent trading range predicts reversal:  | `s500-c4-r007` | 1.067 | 0.231 | 0.806 | optimize | `figures/rank058_s500-c4-r007_H02-F03.png` |
| 59 | `H05-F01` | 价格在区间内的相对位置：低位收盘价预示短期反弹 | `s500-c3-r001` | 1.053 | 0.209 | 0.769 | optimize | `figures/rank059_s500-c3-r001_H05-F01.png` |
| 60 | `H04-F02` | Shared rather than own-news moves revert: the systematic component of  | `s500-c2-r006` | 1.016 | 0.070 | 0.195 | accept | `figures/rank060_s500-c2-r006_H04-F02.png` |