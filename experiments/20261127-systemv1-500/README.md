# Published results: `systemv1-500`

- runs: `s500-c1-r001`, `s500-c1-r002`, `s500-c1-r003`, `s500-c1-r004`, `s500-c2-r001`, `s500-c2-r002`, `s500-c2-r003`, `s500-c2-r004`, `s500-c3-r001`, `s500-c3-r002`, `s500-c3-r003`, `s500-c3-r004`, `s500-c3-r005`, `s500-c3-r006`, `s500-c4-r001`, `s500-c4-r002`, `s500-c4-r003`, `s500-c4-r004`, `s500-c4-r005`, `s500-c5-r001`, `s500-c5-r002`, `s500-c5-r003`, `s500-c5-r004`, `s500-c6-r001`, `s500-c6-r002`, `s500-c6-r003`, `s500-c6-r004`, `s500-c6-r005`, `s500-c7-r001`, `s500-c7-r002`, `s500-c7-r003`, `s500-c7-r004`, `s500r-c1-r001`, `s500r-c2-r001`, `s500r-c3-r001`, `s500r-c4-r001`, `s500r-c5-r001`, `s500r-c6-r001`, `s500r-c7-r001`
- evaluated expressions: 504 (487 unique canonical forms)
- display figures: 60 (every evaluated expression unless --top is set)
- data isolation: the optimisation loop and the reviewer saw in-sample only; OOS/holdout are display-only and were never fed back

## Summary

| run_id | expression | sharpe_is | turnover_is | rank_ic_is | sharpe_oos | sharpe_holdout | decision |
|---|---|---|---|---|---|---|---|
| s500-c6-r001 | -(safe_div(close - low, high - low)) | 2.621 | 94.06 | 0.02533 | 0.3653 | 0.259 | optimize |
| s500-c6-r001 | -(safe_div(close - low, high - low)) * safe_div(high - low, ts_mean(safe_div(high - low, close), 5)) | 2.594 | 115.9 | 0.01994 | 1.097 | 0.5915 | optimize |
| s500-c3-r001 | -1 * ts_zscore(ts_mean(safe_div(close - low, high - low), 5), 60) | 2.164 | 79.34 | 0.02096 | -0.03059 | 0.08762 | optimize |
| s500-c6-r002 | 0 - ts_mean(safe_div(close - low, high - low) - ts_mean(safe_div(close - low, high - low), 60), 5) | 2.154 | 78.12 | 0.02099 | -0.02708 | 0.1259 | optimize |
| s500-c2-r001 | -1 * ts_mean(safe_div(close - low, high - low), 5) + 0 * ts_count_nans(close, 5) | 2.059 | 77.95 | 0.01928 | 0.1274 | 0.0542 | optimize |
| s500-c6-r001 | -(ts_mean(safe_div(close - low, high - low), 5)) | 2.059 | 77.95 | 0.01928 | 0.1274 | 0.0542 | optimize |
| s500-c3-r001 | -1 * ts_mean(safe_div(close - low, high - low), 5) | 2.059 | 77.95 | 0.01928 | 0.1274 | 0.0542 | optimize |
| s500-c6-r002 | 0 - ts_mean(safe_div(close - low, high - low), 5) | 2.059 | 77.95 | 0.01928 | 0.1274 | 0.0542 | optimize |
| s500-c6-r005 | -ts_mean(safe_div(close - low, high - low), 10) | 1.683 | 53.74 | 0.01493 | 0.1214 | -0.4495 | accept |
| s500-c2-r001 | -1 * ts_mean(safe_div(close - low, high - low), 10) | 1.683 | 53.74 | 0.01493 | 0.1214 | -0.4495 | optimize |
| s500-c6-r005 | -0.5 * ts_mean(safe_div(close - low, high - low), 10) | 1.683 | 53.74 | 0.01493 | 0.1214 | -0.4495 | accept |
| s500-c7-r002 | safe_div(-ts_returns(close, 1), safe_div(volume, ts_mean(volume, 60))) | 1.494 | 100.8 | 0.0225 | 0.7148 | 0.5854 | abandon |
| s500-c7-r002 | -ts_returns(close, 1) * safe_div(ts_mean(volume, 60), volume) | 1.494 | 100.8 | 0.0225 | 0.7148 | 0.5854 | abandon |
| s500-c5-r004 | -close | 1.378 | 3.968 | 0.005496 | 0.9402 | 0.5183 | optimize |
| s500-c5-r004 | -1 * close | 1.378 | 3.968 | 0.005496 | 0.9402 | 0.5183 | optimize |
| s500-c4-r002 | -safe_div(ts_mean(close, 3) - ts_min(low, 10), ts_max(high, 10) - ts_min(low, 10)) | 1.371 | 56.34 | 0.01122 | 0.1624 | 0.4913 | abandon |
| s500-c1-r004 | -ts_mean(safe_div(close - low, high - low), 15) | 1.359 | 39.43 | 0.01277 | 0.1154 | -0.679 | accept |
| s500-c3-r001 | -1 * (safe_div(close, ts_mean(close, 5)) - 1) * safe_div(ts_mean(volume, 5), ts_mean(volume, 60)) | 1.344 | 63.01 | 0.01294 | 0.2076 | 0.7089 | optimize |
| s500-c7-r003 | -1 * ts_scale(ts_zscore(close, 5), 5) | 1.344 | 65.76 | 0.01046 | 0.817 | 0.4629 | optimize |
| s500-c4-r002 | -safe_div(close - ts_min(low, 10), ts_max(high, 10) - ts_min(low, 10)) | 1.314 | 39.34 | 0.0129 | 0.09048 | 0.4551 | abandon |
| s500-c4-r004 | -safe_div(close - ts_min(low, 10), ts_max(high, 10) - ts_min(low, 10)) | 1.314 | 39.34 | 0.0129 | 0.09048 | 0.4551 | abandon |
| s500-c1-r002 | -1.0 * safe_div(ts_mean(volume, 5), ts_mean(volume, 65)) * ts_returns(close, 5, 1) | 1.285 | 85.13 | 0.01171 | 0.2772 | 0.745 | abandon |
| s500r-c7-r001 | -1 * ts_returns(close, 5) * abs(ts_zscore(safe_div(volume, ts_mean(volume, 20)), 20)) | 1.282 | 52.12 | 0.01148 | 0.06483 | 0.7707 | optimize |
| s500-c1-r001 | -1 * ts_returns(close, 5, 0) * safe_div(volume, ts_mean(volume, 60)) | 1.277 | 85.2 | 0.01171 | 0.2574 | 0.7443 | optimize |
| s500r-c5-r001 | -1 * ts_returns(close, 5) * safe_div(ts_mean(volume, 5), ts_mean(volume, 60)) | 1.277 | 85.2 | 0.01171 | 0.2574 | 0.7443 | optimize |
| s500r-c1-r001 | -1 * ts_returns(close, 5) * safe_div(ts_mean(cap, 1), ts_mean(cap, 60)) | 1.277 | 85.2 | 0.01171 | 0.2574 | 0.7443 | optimize |
| s500-c1-r001 | -1 * ts_returns(close, 5, 0) * safe_div(ts_mean(volume, 5), ts_mean(volume, 60)) | 1.277 | 85.2 | 0.01171 | 0.2574 | 0.7443 | abandon |
| s500-c1-r002 | -1.0 * safe_div(ts_mean(volume, 5), ts_mean(volume, 60)) * ts_returns(close, 5, 1) | 1.277 | 85.2 | 0.01171 | 0.2574 | 0.7443 | optimize |
| s500-c7-r004 | -1 * safe_div(ts_returns(close, 5), ts_mean((high - low) / close, 21)) * safe_div(ts_mean(volume, 5), ts_mean(volume, 63)) | 1.274 | 85.16 | 0.01166 | 0.2669 | 0.7442 | abandon |
| s500-c3-r002 | -1 * safe_div(ts_mean(volume, 5), ts_median(volume, 63)) * ts_returns(close, 5) | 1.274 | 85.16 | 0.01166 | 0.2669 | 0.7442 | abandon |
| s500-c7-r004 | -1 * safe_div(ts_returns(close, 5) * ts_mean(volume, 5), ts_mean((high - low) / close, 21) * ts_mean(volume, 63)) | 1.274 | 85.16 | 0.01166 | 0.2669 | 0.7442 | abandon |
| s500-c5-r003 | 0 - ts_sum(ts_returns(close, 1), 5) | 1.272 | 52.46 | 0.0113 | 0.08533 | 0.8013 | abandon |
| s500-c3-r004 | -1 * ts_sum(ts_returns(close, 1, 0), 5) | 1.272 | 52.46 | 0.0113 | 0.08533 | 0.8013 | abandon |
| s500r-c5-r001 | safe_div(ts_mean(safe_div(close - low, high - low), 10), ts_mean(high - low, 10)) | 1.271 | 1.282 | 0.009193 | 0.5079 | -0.2359 | abandon |
| s500r-c2-r001 | ts_zscore(ts_sum(safe_div(open, ts_mean(close, 2)) - 1, 10), 63) | 1.267 | 48.92 | 0.01129 | 0.154 | -0.4161 | abandon |
| s500-c1-r002 | -1.0 * safe_div(ts_mean(volume, 5), ts_mean(volume, 60)) * ts_sum(ts_returns(close, 1, 1), 5) | 1.261 | 51.94 | 0.01128 | 0.06298 | 0.7894 | abandon |
| s500-c5-r004 | safe_div(high - low, ts_mean(high - low, 20) * low) | 1.258 | 2.456 | 0.003958 | 0.7986 | 0.6332 | optimize |
| s500-c2-r004 | 0 - ts_returns(close, 5) | 1.254 | 52.43 | 0.0113 | 0.07731 | 0.7732 | abandon |
| s500-c7-r001 | -1 * ts_returns(close, 5, 1) | 1.254 | 52.43 | 0.0113 | 0.07731 | 0.7732 | optimize |
| s500-c5-r003 | 0 - ts_returns(close, 5) | 1.254 | 52.43 | 0.0113 | 0.07731 | 0.7732 | abandon |
| s500-c5-r002 | -1 * ts_returns(close, 5, 0) | 1.254 | 52.43 | 0.0113 | 0.07731 | 0.7732 | optimize |
| s500-c6-r004 | -1 * ts_returns(close, 5, 1) | 1.254 | 52.43 | 0.0113 | 0.07731 | 0.7732 | optimize |
| s500r-c6-r001 | -1 * ts_returns(close, 5, 0) | 1.254 | 52.43 | 0.0113 | 0.07731 | 0.7732 | abandon |
| s500-c7-r003 | -1 * ts_returns(close, 5) | 1.254 | 52.43 | 0.0113 | 0.07731 | 0.7732 | optimize |
| s500-c5-r003 | 0 - safe_div(close - ts_delta(close, 5), ts_delta(close, 5)) | 1.254 | 52.43 | 0.0113 | 0.07731 | 0.7735 | abandon |
| s500r-c4-r001 | (-1) * ts_returns(close, 5, 1) * (1 + ts_std_dev(safe_div(volume, ts_mean(volume, 20)), 5)) | 1.247 | 52.25 | 0.0113 | 0.08565 | 0.7606 | optimize |
| s500r-c4-r001 | (-1) * ts_returns(close, 5, 1) * (1 + abs(ts_zscore(volume, 20))) | 1.242 | 52.29 | 0.01127 | 0.09377 | 0.7552 | optimize |
| s500-c7-r001 | -1 * safe_div(ts_returns(close, 5, 1), ts_std_dev(ts_returns(close, 1, 1), 21)) | 1.241 | 52.26 | 0.01127 | 0.0836 | 0.7525 | optimize |
| s500-c7-r002 | -ts_returns(close, 1) / (1 + ts_zscore(safe_div(volume, ts_mean(volume, 20)), 60)) | 1.205 | 98.53 | 0.01627 | 0.9113 | 0.3633 | abandon |
| s500-c4-r004 | -safe_div(close - ts_min(low, 10), ts_range(high, 10) + ts_range(low, 10) - ts_range(close, 10)) | 1.198 | 42.37 | 0.01165 | 0.1756 | 0.4335 | optimize |
| s500r-c5-r001 | ts_sum(ts_returns(open, 1) - ts_returns(close, 1), 21) | 1.186 | 94.09 | 0.01051 | 1.286 | 1.314 | abandon |
| s500r-c2-r001 | ts_sum(ts_returns(close, 1) * 0 + safe_div(open, close) - 1, 5) | 1.166 | 81.12 | 0.01062 | 0.1626 | 0.3827 | abandon |
| s500-c5-r002 | -1 * ts_mean(safe_div(open, ts_delta(close, 1)) - 1, 5) | 1.14 | 59.95 | 0.003503 | 0.61 | 0.9284 | abandon |
| s500-c3-r005 | -(ts_std_dev(ts_returns(close, 1), 63) * safe_div(ts_mean(cap, 63), ts_mean(volume, 63))) | 1.131 | 3.941 | 0.004052 | 0.5307 | 0.3027 | accept |
| s500-c7-r001 | -1 * ts_zscore(ts_returns(close, 5, 1), 21) | 1.111 | 52.39 | 0.009153 | -0.04325 | 0.9522 | optimize |
| s500-c2-r002 | -1.0 * ts_sum(ts_returns(close, 1) * safe_div(volume, ts_median(volume, 60)), 5) | 1.103 | 50.93 | 0.01022 | 0.03618 | 0.9286 | abandon |
| s500-c2-r002 | -1.0 * safe_div(ts_sum(ts_returns(close, 1) * volume, 5), ts_sum(volume, 5)) | 1.098 | 51.48 | 0.01011 | 0.06718 | 0.9307 | abandon |
| s500-c1-r004 | -safe_div(ts_sum(ts_returns(close, 1), 10), ts_std_dev(ts_sum(ts_returns(close, 1), 10), 63)) | 1.097 | 57.78 | 0.01179 | 0.1094 | 0.2783 | abandon |
| s500-c6-r004 | -1 * ts_zscore(ts_returns(close, 5, 1), 5) | 1.089 | 38.38 | 0.008882 | 0.1097 | 0.8168 | optimize |
| s500-c4-r004 | ts_zscore(safe_div(ts_mean(volume, 5), ts_mean(volume, 20)), 63) - safe_div(ts_returns(close, 10), ts_std_dev(ts_returns(close, 1), 63)) | 1.083 | 56.03 | 0.01213 | 0.1906 | 0.5477 | accept |
| s500-c1-r004 | -safe_div(ts_sum(ts_returns(close, 1), 10), ts_std_dev(ts_returns(close, 1), 63)) | 1.08 | 56.39 | 0.01181 | 0.1468 | 0.3182 | abandon |
| s500-c3-r001 | -1 * cap * safe_div(close, ts_mean(close, 60)) | 1.076 | 6.844 | 0.005622 | -0.2754 | -1.046 | optimize |
| s500-c1-r001 | -1 * ts_returns(close, 5, 0) * (1 + ts_zscore(volume, 60)) | 1.074 | 59.6 | 0.009124 | 0.01729 | 0.8468 | optimize |
| s500-c4-r005 | -1 * safe_div(high - low, ts_mean(high - low, 20)) | 1.074 | 163.6 | 0.006158 | 0.05425 | -0.07461 | optimize |
| s500-c6-r004 | -1 * ts_percentage(ts_returns(close, 5, 1), 5, 0.5) | 1.073 | 50.8 | 0.008925 | 0.01955 | 0.6552 | optimize |
| s500-c2-r002 | -1.0 * ts_mean(safe_div(high - low, close), 10) * ts_ir(ts_returns(close, 1), 10) | 1.07 | 59.4 | 0.01443 | 0.3631 | 0.1348 | abandon |
| s500-c3-r002 | -1 * ts_bollinger_percent(close, 20, 2.0) * safe_div(ts_max(high, 20) - ts_min(low, 20), ts_max(high, 20) + ts_min(low, 20)) | 1.065 | 47.85 | 0.0193 | 0.2593 | -0.3159 | optimize |
| s500r-c2-r001 | safe_div(ts_sum(open - ts_mean(close, 2), 5), ts_mean(close, 21)) | 1.062 | 68.33 | 0.01227 | 0.1555 | -0.2042 | abandon |
| s500-c4-r005 | -1 * safe_div(close - ts_min(low, 20), ts_max(high, 20) - ts_min(low, 20)) | 1.043 | 58.54 | 0.01363 | 0.1708 | 0.269 | abandon |
| s500-c3-r002 | -1 * safe_div(close - ts_min(low, 20), ts_max(high, 20) - ts_min(low, 20)) | 1.043 | 58.54 | 0.01363 | 0.1708 | 0.269 | optimize |
| s500-c7-r001 | -1 * safe_div(close - ts_min(low, 21), ts_max(high, 21) - ts_min(low, 21)) | 1.024 | 57.35 | 0.01338 | 0.1657 | 0.2512 | abandon |
| s500-c4-r004 | -safe_div(close - ts_min(low, 21), ts_max(high, 21) - ts_min(low, 21)) | 1.024 | 57.35 | 0.01338 | 0.1657 | 0.2512 | abandon |
| s500-c7-r003 | -1 * ts_scale(safe_div(ts_returns(close, 5), ts_std_dev(ts_returns(close, 1), 21)), 21) | 1.003 | 46.64 | 0.009003 | -0.1279 | 0.9442 | optimize |
| s500-c3-r001 | -1 * (safe_div(close, ts_mean(close, 5)) - 1) * (1 + ts_zscore(safe_div(ts_mean(volume, 5), ts_mean(volume, 60)), 60)) | 1.001 | 66.28 | 0.008034 | 0.1365 | 0.4061 | optimize |
| s500-c4-r004 | -safe_div(safe_div(close - ts_min(low, 21), ts_max(high, 21) - ts_min(low, 21)) + ts_bollinger_percent(close, 21, 2.0), 2.0) | 0.99 | 28.8 | 0.01011 | -0.0713 | 0.2565 | optimize |
| s500-c7-r004 | -1 * safe_div(ts_mean(safe_div(close * volume, cap), 10), ts_mean(safe_div(close * volume, cap), 63)) * ts_returns(close, 10) | 0.9898 | 61.95 | 0.007771 | 0.5193 | 0.5197 | optimize |
| s500r-c1-r001 | -1 * ts_zscore((high - low) / ts_mean(high - low, 20), 60) + 0.001 * ts_zscore(close, 60) * -1 | 0.9894 | 161.3 | 0.006518 | -0.1613 | -0.2034 | optimize |
| s500r-c7-r001 | -1 * ts_returns(close, 5) * (1 + ts_zscore(volume, 20)) | 0.9784 | 63.44 | 0.007739 | -0.02998 | 0.8195 | optimize |
| s500r-c6-r001 | -1 * ts_bollinger_position(close, 20, 2) | 0.9749 | 30.23 | 0.009896 | -0.04032 | 0.3678 | optimize |
| s500r-c6-r001 | -1 * ts_mean(ts_returns(close, 1, 0), 10) | 0.972 | 51.21 | 0.01441 | 0.2829 | 0.1205 | optimize |
| s500r-c6-r001 | -1 * ts_bollinger_position(close, 20, 2) * safe_div(ts_std_dev(ts_returns(close, 1, 0), 20), ts_std_dev(ts_returns(close, 1, 0), 60)) | 0.9712 | 29.1 | 0.009717 | 0.09313 | 0.4395 | abandon |
| s500r-c6-r001 | -1 * ts_returns(close, 10, 0) | 0.9697 | 62.45 | 0.007643 | 0.4786 | 0.5448 | optimize |
| s500-c1-r003 | 0 - ts_returns(close, 10, 1) | 0.9697 | 62.45 | 0.007643 | 0.4786 | 0.5448 | optimize |
| s500-c5-r004 | 0 - ts_zscore(close, 21) | 0.9652 | 29.52 | 0.009637 | -0.04936 | 0.3169 | optimize |
| s500-c4-r004 | -safe_div(close - ts_min(close, 21), ts_range(high, 21) + ts_range(low, 21) - ts_range(close, 21)) | 0.9597 | 61.59 | 0.009254 | 0.3178 | 0.6404 | optimize |
| s500-c2-r002 | -1.0 * ts_sum(ts_returns(close, 5) * safe_div(volume, ts_median(volume, 60)), 5) | 0.9548 | 39.04 | 0.01215 | 0.09343 | 0.6395 | optimize |
| s500-c7-r001 | -1 * safe_div(close - ts_min(low, 21), ts_range(high, 21)) | 0.9184 | 29.13 | 0.007991 | 0.06968 | 0.4756 | abandon |
| s500r-c4-r001 | ts_returns(close, 5, 1) * ts_zscore(ts_mean(volume, 5), 60) * ts_returns(close, 20, 1) | 0.8891 | 56.18 | 0.005958 | -0.07313 | -1.113 | optimize |
| s500-c4-r003 | -1 * ts_bollinger_position(ts_sum(ts_returns(close, 1), 21), 252, 2.0) | 0.8803 | 35.31 | 0.01317 | 0.2403 | 0.378 | optimize |
| s500r-c1-r001 | -1 * ts_returns(close, 5) * (1 - 0.5 * ts_zscore(cap, 60)) | 0.8745 | 55.03 | 0.007517 | 0.2454 | 1.022 | optimize |
| s500r-c7-r001 | -1 * ts_returns(close, 5) * (1 + ts_zscore(safe_div(volume, ts_mean(volume, 20)), 20)) | 0.8708 | 62.42 | 0.007279 | -0.1085 | 0.9566 | optimize |
| s500-c4-r004 | safe_div(ts_mean(volume, 5) - ts_median(volume, 60), ts_std_dev(volume, 60)) + ts_returns(volume, 5) - ts_returns(close, 5) | 0.8689 | 90.97 | 0.004399 | 0.5148 | 1.444 | optimize |
| s500-c2-r003 | -safe_div(ts_delta(close, 21), close * ts_mean(volume, 21) / ts_mean(cap, 21)) | 0.8662 | 34.07 | 0.006812 | 0.4622 | 0.6204 | optimize |
| s500-c4-r004 | safe_div(ts_mean(volume, 5), ts_mean(volume, 63)) - ts_returns(close, 5) | 0.8565 | 29.85 | 0.004299 | 0.1323 | 0.7622 | abandon |
| s500-c4-r004 | -safe_div(ts_mean(ts_returns(close, 1), 21), ts_std_dev(ts_returns(close, 1), 21)) | 0.8377 | 40.4 | 0.009032 | 0.1353 | 0.2362 | optimize |
| s500-c4-r004 | -ts_ir(ts_returns(close, 1), 21) | 0.8377 | 40.4 | 0.009032 | 0.1353 | 0.2362 | optimize |
| s500-c2-r001 | -1 * ts_mean(safe_div(close - low, high - low) * safe_div(high - low, high + low), 5) | 0.831 | 51.14 | 0.02126 | 0.00737 | -1.177 | optimize |
| s500r-c1-r001 | safe_div(close - ts_mean(close, 60), ts_mean(ts_std_dev(close, 60), 60)) * -1 | 0.8268 | 28.45 | 0.006452 | 0.1636 | -0.08864 | abandon |
| s500r-c4-r001 | (-1) * safe_div(close - ts_min(low, 60), ts_max(high, 60) - ts_min(low, 60)) | 0.8144 | 31.67 | 0.00797 | 0.1384 | 0.2157 | optimize |
| s500-c4-r005 | -1 * safe_div(close - ts_min(low, 60), ts_max(high, 60) - ts_min(low, 60)) | 0.8144 | 31.67 | 0.00797 | 0.1384 | 0.2157 | abandon |
| s500r-c4-r001 | -safe_div(close - ts_min(low, 60), ts_max(high, 60) - ts_min(low, 60)) | 0.8144 | 31.67 | 0.00797 | 0.1384 | 0.2157 | optimize |
| s500-c4-r003 | ts_zscore(volume, 60) | 0.8119 | 112.6 | 0.00526 | 0.6848 | 1.665 | optimize |
| s500-c3-r003 | -1 * ts_mean(ts_returns(close, 1) * (safe_div(volume, ts_mean(volume, 60))), 10) | 0.8074 | 33.56 | 0.007517 | 0.2157 | 0.2456 | optimize |
| s500-c7-r002 | -ts_mean(cap, 20) * safe_div(close, ts_mean(close, 20)) | 0.782 | 4.808 | 0.004224 | -0.387 | -1.196 | abandon |
| s500-c5-r001 | safe_div(safe_div(close, ts_max(high, 250)), ts_std_dev(close, 60)) | 0.7764 | 3.194 | 0.007563 | 0.3292 | -1.045 | abandon |
| s500-c3-r004 | -1 * safe_div(close - ts_min(close, 63), ts_max(close, 63) - ts_min(close, 63)) | 0.7732 | 29.29 | 0.004572 | 0.2565 | 0.2079 | abandon |
| s500r-c6-r001 | -1 * ts_bollinger_position(close, 60, 2) | 0.7522 | 32.09 | 0.006888 | 0.1034 | 0.1223 | optimize |
| s500-c3-r001 | -1 * safe_div(cap, ts_mean(cap, 60)) * safe_div(close, ts_mean(close, 60)) | 0.7435 | 27.59 | 0.009119 | 0.2356 | -0.06125 | optimize |
| s500-c5-r001 | -1 * (safe_div(ts_mean(volume, 60), ts_mean(volume, 252)) + ts_zscore(ts_returns(close, 20), 60)) | 0.7415 | 41.11 | 0.01162 | 0.05325 | -0.5297 | optimize |
| s500-c1-r003 | 0 - ts_sum(ts_returns(close, 10, 1), 5) | 0.7386 | 26.11 | 0.009338 | 0.07332 | 0.3312 | optimize |
| s500r-c4-r001 | (-1) * safe_div(ts_median(cap, 60), ts_mean(close, 60)) * safe_div(ts_mean(close, 60), ts_mean(cap, 60)) * ts_median(cap, 60) | 0.7201 | 0.5126 | -1.53e-04 | -0.4234 | -0.6515 | optimize |
| s500-c7-r001 | -1 * ts_mean(cap, 21) | 0.7174 | 0.9829 | 0.003727 | -0.4263 | -1.451 | abandon |
| s500-c4-r002 | -ts_mean(cap, 21) | 0.7174 | 0.9829 | 0.003727 | -0.4263 | -1.451 | abandon |
| s500-c7-r002 | -ts_mean(cap, 20) * safe_div(ts_mean(close, 20), close) | 0.6952 | 0.372 | -1.83e-04 | -0.4473 | -0.6754 | abandon |
| s500-c2-r003 | safe_div(1, cap) * safe_div(cap, ts_mean(volume * close, 21)) | 0.6695 | 1.083 | 0.005696 | -0.1903 | -1.173 | abandon |
| s500-c5-r004 | -1 * ts_mean(safe_div(abs(returns) * close, volume * close), 21) | 0.6685 | 7.122 | 7.44e-04 | 0.9414 | 1.451 | abandon |
| s500-c4-r003 | -1 * (close / close - 1) * 0 + -1 * ts_sum(ts_returns(close, 1), 21) | 0.6664 | 35.63 | 0.01105 | 0.2096 | 0.2679 | optimize |
| s500-c1-r002 | -1.0 * ts_sum(ts_returns(close, 1, 1), 21) | 0.6664 | 35.63 | 0.01105 | 0.2096 | 0.2679 | optimize |
| s500-c5-r004 | 0 - safe_div(ts_std_dev(ts_returns(close, 1), 63), abs(ts_mean(ts_returns(close, 1), 63))) | 0.6599 | 43.08 | 4.26e-04 | 0.5644 | 0.8618 | optimize |
| s500-c3-r002 | -1 * safe_div(ts_mean(volume, 5), ts_median(volume, 63)) * ts_percentage(ts_returns(close, 5), 21, 0.5) | 0.6572 | 23.08 | 0.004508 | 0.2096 | 0.2319 | abandon |
| s500-c4-r005 | -1 * ts_mean(close * volume, 20) | 0.6526 | 0.9513 | 0.005754 | -0.1558 | -1.253 | optimize |
| s500-c4-r005 | -1 * ts_median(close * volume, 60) | 0.6513 | 1.605 | 0.005527 | -0.217 | -1.235 | optimize |
| s500-c1-r001 | ts_max_diff(ts_zscore(safe_div(high - low, close), 63) + ts_zscore(safe_div(ts_mean(volume, 5), ts_mean(cap, 5)), 63), 5) | 0.6488 | 50.8 | 0.003047 | -0.3956 | 0.4679 | optimize |
| s500-c5-r004 | ts_mean(safe_div(abs(ts_returns(close, 1)), close * volume), 21) | 0.6424 | 0.9871 | 0.001144 | -0.03624 | -0.6032 | abandon |
| s500r-c3-r001 | -1 * ts_returns(close, 20) * safe_div(ts_mean(volume, 20), ts_mean(volume, 60)) | 0.6409 | 39.33 | 0.01039 | 0.2487 | -0.08839 | optimize |
| s500-c1-r002 | -1.0 * ts_returns(close, 21, 1) | 0.6406 | 39.56 | 0.01049 | 0.2362 | 0.02509 | optimize |
| s500-c3-r006 | ts_mean(safe_div(abs(ts_returns(close, 1)), close * volume), 60) | 0.634 | 2.316 | 9.42e-04 | -0.04872 | -0.5944 | abandon |
| s500-c5-r004 | ts_mean(safe_div(abs(ts_returns(close, 1)), ts_mean(close * volume, 5)), 21) | 0.6332 | 1.019 | 9.34e-04 | -0.02227 | -0.5865 | abandon |
| s500r-c3-r001 | -1 * safe_div(ts_returns(close, 20), safe_div(ts_mean(volume, 20), ts_mean(volume, 60))) | 0.6264 | 41.2 | 0.01046 | 0.2193 | -0.2263 | optimize |
| s500-c7-r004 | ts_mean(safe_div(abs(ts_returns(close, 1)), close * volume), 63) | 0.6217 | 2.22 | 9.32e-04 | -0.03818 | -0.5969 | abandon |
| s500-c5-r004 | ts_mean(safe_div(abs(ts_returns(close, 1)), close * volume), 63) | 0.6217 | 2.22 | 9.32e-04 | -0.03818 | -0.5969 | abandon |
| s500-c3-r003 | ts_mean(ts_percentage(safe_div(close - low, high - low), 20, 0.5), 20) | 0.6217 | 9.951 | 3.08e-04 | 0.1298 | 0.8712 | optimize |
| s500-c3-r006 | safe_div(ts_mean(abs(ts_returns(close, 1)), 60), ts_mean(close * volume, 60)) | 0.6215 | 2.427 | 8.19e-04 | -0.01431 | -0.5396 | abandon |
| s500-c2-r003 | -safe_div(high - low, close * ts_mean(safe_div(high - low, close), 40)) | 0.6087 | 161.3 | 0.00419 | -0.1159 | -0.222 | optimize |
| s500-c5-r004 | safe_div(close - ts_min(close, 252), ts_max(close, 252) - ts_min(close, 252)) | 0.5972 | 61.49 | 0.004273 | 0.4041 | 0.2743 | optimize |
| s500-c1-r003 | safe_div(close, ts_min(close, 252)) - 1 | 0.5972 | 61.49 | 0.004273 | 0.4041 | 0.2743 | optimize |
| s500-c5-r002 | -1 * safe_div(ts_delta(open, 1), ts_delta(close, 147)) | 0.5946 | 100.4 | 0.004319 | -0.04914 | 1.461 | optimize |
| s500r-c1-r001 | -1 * (close / ts_mean(close, 60) - 1) + (1 - ts_mean(volume, 20) / ts_mean(volume, 60)) | 0.5887 | 23.68 | 0.003983 | 0.5428 | 0.3742 | optimize |
| s500r-c6-r001 | -1 * ts_returns(close, 21, 0) * ts_zscore(volume, 126) | 0.5787 | 94.39 | 0.004072 | -0.2804 | -0.4187 | optimize |
| s500-c1-r004 | -safe_div(ts_returns(close, 21), ts_mean(volume, 21)) / safe_div(ts_mean(volume, 21), ts_mean(volume, 126)) | 0.5649 | 34.83 | 0.007077 | 0.1959 | 0.5092 | optimize |
| s500-c7-r002 | close / ts_mean(volume, 126) * (1 + ts_zscore(volume, 126)) | 0.5458 | 43.07 | 5.16e-04 | 0.5135 | 0.2706 | optimize |
| s500-c2-r004 | 0 - safe_div(ts_delta(close, 5), ts_delta(close, 1)) | 0.5394 | 152.2 | 0.003174 | -0.3376 | -0.9266 | optimize |
| s500-c1-r004 | safe_div(ts_returns(close, 21), ts_mean(volume, 21)) * (1 - safe_div(ts_mean(volume, 21), ts_mean(volume, 126))) | 0.535 | 37.92 | 0.00319 | 0.9878 | 0.203 | optimize |
| s500-c2-r001 | -1 * ts_zscore(cap, 63) + 1 * (-1) * ts_zscore(ts_mean(volume * close, 63), 63) + 0 * ts_count_nans(close, 63) | 0.5293 | 26 | 0.001594 | 0.3584 | 0.3002 | abandon |
| s500r-c4-r001 | (-1) * safe_div(close, ts_max(close, 60)) * safe_div(cap, ts_max(close, 60) * cap / close) | 0.5226 | 30.39 | 0.001815 | 0.2182 | 0.9173 | optimize |
| s500r-c1-r001 | -1 * safe_div(ts_zscore(safe_div(ts_mean(volume, 5), cap), 60), abs(ts_returns(close, 5))) | 0.5216 | 8.55 | 0.002443 | 0.6769 | 0.07322 | optimize |
| s500-c5-r001 | safe_div(close, ts_max(high, 130)) | 0.521 | 9.617 | 9.42e-04 | 0.5995 | 0.9237 | abandon |
| s500-c4-r003 | ts_mean(safe_div(close - low, high - low), 10) | 0.5144 | 9.652 | 5.23e-04 | 0.6847 | 0.3476 | abandon |
| s500-c6-r002 | safe_div(close, ts_max(high, 252)) | 0.5097 | 30.47 | 0.002762 | 0.142 | -0.2975 | abandon |
| s500r-c7-r001 | safe_div(close, ts_max(high, 252)) * safe_div(ts_min(low, 252), close) | 0.5097 | 30.47 | 0.002762 | 0.142 | -0.2975 | optimize |
| s500-c4-r003 | ts_mean(safe_div(close - low, ts_max(high - low, 1)), 5) | 0.5069 | 9.684 | -3.06e-04 | 0.6316 | 0.07038 | abandon |
| s500-c4-r003 | ts_bollinger_position(close, 5, 2.0) * ts_mean(safe_div(high - low, high), 5) | 0.5041 | 9.689 | -3.65e-04 | 0.6316 | 0.07038 | optimize |
| s500-c4-r003 | -1 * (close / ts_delta(close, 21)) | 0.5014 | 24.02 | 0.002636 | 0.1349 | 0.3493 | abandon |
| s500-c2-r003 | -ts_zscore(abs(safe_div(high - low, close)), 50) | 0.4988 | 161.1 | 0.00387 | -0.2376 | -0.36 | optimize |
| s500-c1-r001 | -1 * safe_div(close - ts_min(low, 252), ts_max(high, 252) - ts_min(low, 252)) | 0.4976 | 9.719 | 0.006957 | 1.061 | -1.382 | abandon |
| s500-c1-r001 | ts_mean(safe_div(high - low, close), 5) * safe_div(ts_mean(volume, 5), ts_mean(cap, 5)) | 0.4965 | 9.687 | -3.96e-04 | 0.6316 | 0.07038 | abandon |
| s500r-c7-r001 | -1 * ts_std_dev(ts_returns(close, 1), 60) * safe_div(close, ts_mean(close, 60)) | 0.4944 | 9.898 | 0.01491 | -0.0127 | -1.234 | abandon |
| s500r-c5-r001 | ts_mean(safe_div(close - low, high - low), 10) * safe_div(ts_mean(high - low, 60), ts_mean(high - low, 10)) | 0.4899 | 31.74 | 6.45e-04 | -0.7565 | 0.1676 | abandon |
| s500-c5-r004 | safe_div(ts_mean(high - low, 5), ts_mean(high - low, 60)) | 0.4899 | 31.74 | 6.45e-04 | -0.7565 | 0.1676 | optimize |
| s500r-c6-r001 | ts_ir(close, 60) | 0.4899 | 31.74 | 6.45e-04 | -0.7565 | 0.1676 | abandon |
| s500-c2-r002 | safe_div(ts_std_dev(ts_returns(close, 1), 10), ts_std_dev(ts_returns(close, 1), 120)) | 0.4887 | 9.653 | 9.31e-04 | 0.7067 | 0.9198 | abandon |
| s500-c1-r002 | safe_div(ts_std_dev(returns, 20), ts_std_dev(returns, 120)) | 0.4887 | 9.653 | 9.31e-04 | 0.7067 | 0.9198 | abandon |
| s500-c6-r004 | -1 * safe_div(ts_zscore(volume, 20), ts_zscore(ts_returns(close, 1, 1), 20)) * ts_ir(cap, 60) | 0.4885 | 78.41 | -4.77e-04 | -0.1494 | -0.4211 | optimize |
| s500-c1-r001 | -0.5 * (ts_bollinger_position(close, 252, 2) + safe_div(close - ts_min(low, 252), ts_max(high, 252) - ts_min(low, 252))) | 0.4835 | 17.35 | -0.004876 | 0.1288 | -0.1441 | abandon |
| s500-c4-r005 | -1 * safe_div(ts_mean(high - low, 5), ts_mean(high - low, 20)) | 0.4751 | 67.49 | 0.002749 | 0.07233 | -0.1945 | optimize |
| s500-c3-r003 | ts_mean(safe_div(close - low, high - low), 20) | 0.4723 | 9.524 | 3.14e-04 | 0.8785 | 0.1319 | abandon |
| s500-c3-r005 | -(safe_div(volume, ts_median(volume, 20)) * (1 - ts_extreme_ratio(close, 20))) | 0.4723 | 9.524 | 3.14e-04 | 0.8785 | 0.1319 | abandon |
| s500-c5-r004 | safe_div(high - low, ts_mean(high - low, 20)) | 0.4723 | 9.524 | 3.14e-04 | 0.8785 | 0.1319 | abandon |
| s500r-c6-r001 | ts_mean(safe_div(safe_div(high - low, close), volume), 20) | 0.4723 | 9.524 | 3.14e-04 | 0.8785 | 0.1319 | abandon |
| s500r-c2-r001 | ts_mean(safe_div(close - low, high - low), 20) | 0.4723 | 9.524 | 3.14e-04 | 0.8785 | 0.1319 | abandon |
| s500-c6-r003 | -1 * ts_ir(safe_div(volume, cap), 60) | 0.4716 | 6.385 | -0.002165 | -0.7413 | 0.9052 | optimize |
| s500-c6-r003 | -1 * ts_zscore(safe_div(ts_sum(returns, 252), safe_div(ts_mean(volume, 20), ts_mean(volume, 252))), 252) | 0.4707 | 16.62 | -0.00226 | -0.1275 | -0.7399 | abandon |
| s500-c3-r006 | safe_div(ts_median(safe_div(close * volume, cap), 20), ts_median(safe_div(close * volume, cap), 120)) | 0.4688 | 9.65 | 0.001016 | 0.8051 | 0.7248 | optimize |
| s500-c3-r006 | safe_div(ts_median(close * volume, 20), ts_median(close * volume, 120)) * safe_div(cap, cap) | 0.4688 | 9.65 | 0.001016 | 0.8051 | 0.7248 | abandon |
| s500-c5-r003 | safe_div(ts_returns(close, 252), ts_returns(close, 21)) - 1 | 0.4565 | 8.174 | 0.005217 | -0.1327 | -0.2364 | abandon |
| s500-c2-r004 | safe_div(ts_delta(close, 252), ts_delta(close, 21)) - 1 | 0.4565 | 8.174 | 0.005217 | -0.1327 | -0.2364 | abandon |
| s500-c5-r002 | -1 * safe_div(ts_mean(safe_div(volume * close, cap), 21), ts_std_dev(safe_div(volume * close, cap), 63)) | 0.4525 | 3.473 | -0.001236 | -0.7377 | 0.5072 | abandon |
| s500-c7-r001 | (safe_div(ts_mean(volume, 10), ts_mean(volume, 63)) - 1) * (-1 * ts_returns(close, 21, 1)) | 0.4465 | 45.48 | 0.002787 | -0.1143 | 0.628 | optimize |
| s500-c3-r006 | -1 * safe_div(abs(ts_max(ts_returns(close, 1), 60)), ts_std_dev(ts_returns(close, 1), 60)) | 0.4454 | 4.711 | 0.003625 | -0.06599 | -0.3927 | abandon |
| s500r-c3-r001 | -1 * ts_returns(close, 20) * ts_zscore(ts_mean(volume, 5), 60) | 0.4447 | 56.13 | 0.002545 | -0.7846 | 0.3523 | optimize |
| s500-c3-r002 | ts_mean(safe_div(abs(ts_returns(close, 21)), volume), 63) | 0.444 | 9.439 | 0.001062 | 0.8846 | 0.928 | abandon |
| s500-c3-r002 | ts_mean(safe_div(abs(ts_returns(close, 1)), volume), 21) | 0.4357 | 9.586 | 2.13e-04 | 1.167 | 0.1512 | abandon |
| s500r-c7-r001 | safe_div(close - ts_min(low, 252), ts_max(high, 252) - ts_min(low, 252)) | 0.4343 | 9.051 | 0.002339 | 1.082 | 0.8827 | abandon |
| s500-c2-r003 | -safe_div(safe_div(ts_returns(close, 252), ts_returns(close, 21)), safe_div(ts_mean(volume * close, 21), ts_mean(cap, 21))) | 0.4336 | 31.44 | -2.66e-04 | -0.03276 | 1.207 | optimize |
| s500-c1-r004 | -ts_mean(safe_div(close - low, ts_range(high, 1) - ts_min(low, 1) + low * 1e-8), 15) | 0.4294 | 9.666 | 1.90e-04 | 0.6229 | 0.5349 | abandon |
| s500-c4-r001 | (ts_max(high, 21) - high) + (low - ts_min(low, 21)) + (close - low) | 0.4279 | 9.517 | 5.35e-04 | 0.8368 | 0.05952 | abandon |
| s500-c6-r005 | safe_div(ts_mean(cap, 21), ts_mean(volume * close, 21)) | 0.4244 | 9.518 | 4.82e-04 | 0.8359 | 0.05952 | abandon |
| s500-c4-r001 | ts_mean(close * volume, 21) | 0.4244 | 9.518 | 4.82e-04 | 0.8359 | 0.05952 | abandon |
| s500-c6-r005 | ts_median(safe_div(abs(ts_returns(close, 1)), safe_div(safe_div(volume * close, ts_mean(volume * close, 21)), cap)), 63) | 0.4188 | 9.472 | 7.34e-04 | 1.044 | 0.8824 | abandon |
| s500-c2-r001 | ts_zscore(ts_std_dev(returns, 60), 252) + 0 * ts_count_nans(returns, 252) | 0.4095 | 5.52 | -0.001416 | -0.4428 | 1.979 | abandon |
| s500r-c4-r001 | (-1) * safe_div(close, ts_max(close, 120)) * safe_div(cap, ts_max(cap, 120)) | 0.4014 | 22.26 | -0.00292 | 0.2525 | 0.8601 | optimize |
| s500-c5-r001 | safe_div(close, ts_max(high, 250)) | 0.398 | 9.184 | 0.001179 | 0.8653 | 1.207 | abandon |
| s500-c1-r003 | 0 - safe_div(cap, ts_mean(cap, 252)) | 0.3956 | 10.6 | -0.005194 | 0.05823 | -0.242 | optimize |
| s500-c7-r002 | -safe_div(ts_mean(cap, 20), ts_mean(cap, 250)) * safe_div(close, ts_mean(close, 20)) | 0.3952 | 10.6 | -0.005196 | 0.04705 | -0.246 | optimize |
| s500-c5-r001 | ts_returns(close, 1) * (safe_div(ts_mean(volume, 20), ts_mean(volume, 252)) - 1) | 0.3917 | 172.5 | -0.001413 | -0.7464 | -0.9094 | optimize |
| s500r-c5-r001 | -1 * ts_returns(close, 5) * ts_zscore(volume, 60) | 0.3892 | 123.4 | 0.003351 | -0.08553 | -0.1874 | optimize |
| s500-c5-r003 | 0 - safe_div(close * volume, ts_median(close * volume, 60)) | 0.3883 | 122.2 | -0.003739 | 0.4961 | 0.07003 | optimize |
| s500-c6-r005 | ts_median(safe_div(abs(ts_returns(close, 1)), safe_div(volume * close, cap)), 63) | 0.3881 | 20.17 | -8.74e-05 | 0.5777 | -0.02301 | abandon |
| s500-c5-r002 | ts_delta(ts_mean(close, 126), 21) | 0.3821 | 2.447 | 0.009627 | -0.08306 | 0.4434 | abandon |
| s500-c5-r002 | ts_returns(ts_delta(close, 21), 126, 0) | 0.3762 | 72.38 | 0.00151 | -0.7138 | -0.6292 | abandon |
| s500-c3-r005 | -(safe_div(volume, ts_mean(volume, 20)) * safe_div(close, ts_max(close, 60))) | 0.367 | 126.9 | -0.006357 | 0.1006 | 0.1639 | optimize |
| s500-c4-r004 | -safe_div(ts_mean(volume, 5), ts_median(volume, 60)) * (1 + ts_returns(close, 5)) | 0.3665 | 33.5 | 0.001563 | 0.627 | -0.09121 | optimize |
| s500-c2-r002 | safe_div(ts_std_dev(ts_returns(close, 1), 10), ts_std_dev(ts_returns(close, 1), 120)) / ts_ir(ts_returns(close, 1), 120) | 0.3658 | 5.906 | 0.004958 | -0.04166 | -0.07302 | abandon |
| s500-c6-r004 | safe_div(safe_div(close - ts_min(low, 20), ts_max(high, 20)), safe_div(ts_range(ts_max(high, 20), 20), ts_mean(close, 20))) | 0.3651 | 34.33 | -6.78e-04 | 0.3043 | -0.1644 | optimize |
| s500-c7-r004 | -1 * ts_bollinger_percent(ts_mean(safe_div(volume * close, cap), 10), 63, 2.0) | 0.3638 | 38.48 | 2.71e-05 | 0.4589 | -0.2158 | optimize |
| s500-c6-r003 | -1 * ts_bollinger_position(ts_sum(returns, 60), 252, 2.0) * ts_zscore(safe_div(volume, ts_mean(volume, 120)), 252) | 0.3623 | 112.9 | -0.003101 | -0.1677 | -1.067 | optimize |
| s500r-c2-r001 | safe_div(ts_mean(cap, 21), ts_mean(cap, 63)) | 0.3603 | 20.17 | -2.17e-04 | 0.2319 | -0.02952 | abandon |
| s500-c3-r002 | -1 * safe_div(ts_std_dev(returns, 5), ts_std_dev(returns, 63)) | 0.3565 | 68.83 | 0.002991 | 0.3102 | -0.2225 | abandon |
| s500r-c5-r001 | -1 * ts_returns(close, 5) * safe_div(ts_mean(volume, 5), ts_mean(volume, 60)) * ts_zscore(ts_returns(close, 5), 60) | 0.3561 | 12.57 | 0.003301 | -0.1821 | -0.5621 | optimize |
| s500-c1-r003 | ts_sum(safe_div(ts_returns(close, 21, 1), ts_returns(close, 231, 1)), 210) | 0.3545 | 1.675 | 0.004818 | -0.201 | 0.609 | abandon |
| s500-c5-r002 | -1 * safe_div(ts_mean(ts_delta(open, 1) - ts_delta(close, 1), 1), ts_std_dev(ts_delta(open, 1) - ts_delta(close, 1), 20)) | 0.3541 | 190.4 | -7.03e-04 | -0.3106 | 0.181 | optimize |
| s500-c2-r004 | safe_div(close - ts_min(low, 20), ts_range(high, 20)) | 0.3537 | 9.022 | -9.02e-04 | 0.853 | 0.1048 | abandon |
| s500-c2-r004 | safe_div(close - ts_min(low, 20), ts_max(high, 20) - ts_min(low, 20)) | 0.3537 | 9.022 | -9.02e-04 | 0.853 | 0.1048 | abandon |
| s500-c6-r004 | safe_div(close - ts_min(low, 20), ts_range(high, 20)) | 0.3537 | 9.022 | -9.02e-04 | 0.853 | 0.1048 | abandon |
| s500-c2-r001 | -1 * ts_zscore(ts_mean(safe_div(2 * low, high + low), 10), 63) | 0.3508 | 24.09 | -3.44e-04 | -0.06738 | 0.6539 | abandon |
| s500r-c7-r001 | safe_div(ts_delta(close, 200), ts_mean(close, 200)) * safe_div(ts_sum(returns, 21), ts_std_dev(returns, 21)) | 0.3488 | 6.261 | 0.003951 | -0.1477 | 1.22 | abandon |
| s500r-c5-r001 | -1 * ts_av_diff(safe_div(volume, cap), 252) | 0.3417 | 4.894 | 0.005763 | 0.2665 | 0.1643 | abandon |
| s500-c3-r006 | ts_mean(abs(ts_returns(close, 1)) / safe_div(close * volume, close), 60) | 0.3391 | 31.58 | 0.001225 | -0.05102 | 0.1362 | abandon |
| s500-c6-r004 | -1 * safe_div(ts_std_dev(returns, 20), ts_mean(ts_std_dev(returns, 20), 120)) | 0.3389 | 6.909 | 0.003282 | -0.07914 | -1.558 | abandon |
| s500-c2-r003 | -safe_div(ts_returns(close, 180), ts_std_dev(ts_returns(close, 1), 126)) / (1 + ts_zscore(safe_div(volume * close, ts_mean(cap, 63)), 63)) | 0.3378 | 82.38 | -0.005244 | 0.1234 | -0.3565 | abandon |
| s500-c3-r004 | -1 * safe_div(ts_std_dev(returns, 21), ts_std_dev(returns, 63)) | 0.3342 | 9.114 | 0.001725 | 0.04805 | -0.9716 | abandon |
| s500-c4-r001 | safe_div(close - ts_min(low, 21), ts_max(high, 21) - ts_min(low, 21)) | 0.3326 | 9.028 | -8.63e-04 | 0.9159 | 0.1989 | abandon |
| s500-c3-r003 | -1 * ts_mean(ts_returns(close, 1) * (safe_div(volume, ts_mean(volume, 60)) - 1), 5) | 0.3293 | 16.04 | 0.006351 | 0.2917 | 0.7797 | abandon |
| s500-c3-r002 | -1 * safe_div(ts_std_dev(returns, 20), ts_std_dev(returns, 63)) | 0.3249 | 9.157 | 0.001668 | 0.0356 | -0.9549 | abandon |
| s500r-c3-r001 | -1 * safe_div(ts_std_dev(ts_returns(close, 1), 20), ts_std_dev(ts_returns(close, 1), 120)) | 0.3226 | 7.092 | 0.002584 | 0.03034 | -1.284 | abandon |
| s500-c4-r002 | -safe_div(ts_std_dev(ts_returns(close, 1), 20), ts_std_dev(ts_returns(close, 1), 120)) | 0.3226 | 7.092 | 0.002584 | 0.03034 | -1.284 | abandon |
| s500-c6-r001 | -(safe_div(ts_std_dev(ts_returns(close, 1), 20), ts_std_dev(ts_returns(close, 1), 120))) | 0.3226 | 7.092 | 0.002584 | 0.03034 | -1.284 | abandon |
| s500-c5-r003 | ts_returns(close, 252) - ts_returns(close, 21) | 0.3222 | 8.949 | 0.0137 | -0.02249 | 0.7724 | abandon |
| s500-c3-r003 | -1 * ts_zscore(ts_mean(safe_div(high - low, close), 10), 120) | 0.3215 | 37.95 | 0.002822 | -0.5164 | 0.3455 | abandon |
| s500-c6-r005 | -ts_zscore(volume * close, 63) + 0.001 * ts_mean(safe_div(high - low, close), 5) | 0.3189 | 125.8 | -0.003484 | -0.2253 | -0.684 | abandon |
| s500-c2-r004 | safe_div(ts_delta(close, 231), ts_delta(close, 21)) | 0.3133 | 8.924 | 0.003107 | -0.01019 | -0.03748 | abandon |
| s500-c6-r001 | -(ts_zscore(safe_div(ts_mean(volume, 5), ts_mean(volume, 60)), 60) * -ts_returns(close, 5)) | 0.3105 | 57.58 | 0.001825 | 0.1846 | 0.3544 | abandon |
| s500-c3-r006 | -1 * safe_div(ts_std_dev(ts_returns(close, 1), 20), ts_std_dev(ts_returns(close, 1), 60)) | 0.3098 | 9.351 | 0.001507 | 0.01786 | -0.8185 | abandon |
| s500-c2-r001 | ts_delta(ts_mean(safe_div(high - low, volume * close), 10), 63) | 0.3072 | 30.93 | -5.80e-04 | -0.2709 | -0.1876 | abandon |
| s500-c5-r004 | 0 - safe_div(ts_std_dev(ts_returns(close, 1), 63), abs(ts_mean(ts_returns(close, 1), 63)) + ts_std_dev(ts_returns(close, 1), 63)) | 0.3069 | 9.094 | 0.001406 | 0.1072 | 0.1046 | abandon |
| s500-c5-r003 | 0 - 0 - ts_zscore(close * volume, 60) | 0.3057 | 125.9 | -0.003527 | -0.1985 | -0.5898 | optimize |
| s500-c6-r003 | -1 * ts_zscore(ts_min(returns, 60), 252) * ts_zscore(safe_div(volume, ts_mean(volume, 20)), 252) | 0.3012 | 17.47 | 0.001924 | -0.08807 | -0.9019 | abandon |
| s500-c2-r001 | -1 * ts_zscore(ts_std_dev(returns, 20), 252) | 0.2987 | 23.26 | 0.003611 | 0.09494 | -1.973 | abandon |
| s500-c3-r006 | -1 * safe_div(ts_mean(abs(ts_returns(close, 1)), 60), ts_std_dev(ts_returns(close, 1), 60)) | 0.2966 | 6.026 | -0.002395 | -0.2928 | -0.09753 | abandon |
| s500r-c4-r001 | ts_zscore(ts_std_dev(returns, 20), 120) * (1 + ts_zscore(volume, 60)) | 0.2944 | 15.02 | -9.86e-04 | -0.05172 | 0.04905 | optimize |
| s500-c5-r001 | -1 * safe_div(safe_div(high - low, close), safe_div(ts_mean(volume, 20), ts_mean(volume, 252)) - 1) | 0.294 | 9.306 | 4.24e-04 | 0.196 | -1.916 | abandon |
| s500-c4-r004 | -safe_div(ts_std_dev(ts_returns(close, 1), 10), ts_std_dev(ts_returns(close, 1), 120)) | 0.2926 | 64.09 | 4.01e-04 | 0.2462 | 0.3396 | abandon |
| s500-c4-r002 | ts_returns(close, 250) - ts_returns(close, 21) | 0.2899 | 12.87 | 0.01512 | 0.09184 | 1.203 | abandon |
| s500-c1-r004 | -safe_div(ts_std_dev(returns, 21), ts_std_dev(returns, 252)) | 0.2876 | 5.881 | 0.003136 | -0.2699 | -1.778 | abandon |
| s500-c1-r004 | -ts_zscore(ts_std_dev(returns, 21), 252) | 0.2864 | 22.62 | 0.00374 | 0.1047 | -1.721 | optimize |
| s500-c5-r001 | -1 * ts_mean(safe_div(high - low, close), 20) - ts_mean(safe_div(ts_range(close, 20), close), 20) | 0.286 | 6.405 | 0.0117 | -0.0899 | -1.346 | optimize |
| s500-c7-r003 | safe_div(1 + ts_returns(close, 241), 1 + ts_returns(close, 21)) - 1 | 0.2857 | 2.478 | 0.01358 | 0.0526 | 0.8326 | abandon |
| s500-c7-r003 | -1 * safe_div(safe_div(ts_mean(volume, 21), ts_median(volume, 252)), safe_div(ts_mean(cap, 21), ts_median(cap, 252))) | 0.2844 | 7.109 | 0.007561 | -0.1909 | 0.3045 | abandon |
| s500-c3-r006 | -1 * safe_div(ts_std_dev(ts_returns(close, 1), 20), ts_std_dev(ts_returns(close, 1), 252)) | 0.2836 | 5.957 | 0.003105 | -0.275 | -1.767 | abandon |
| s500-c2-r003 | -ts_zscore(safe_div(volume * close, ts_median(volume * close, 63)), 63) | 0.277 | 122.8 | -0.002452 | -0.3934 | -0.8742 | abandon |
| s500-c3-r001 | -1 * safe_div(ts_mean(safe_div(high - low, close), 20), ts_mean(safe_div(high - low, close), 120)) | 0.2766 | 64.09 | 2.38e-04 | 0.3607 | 0.396 | optimize |
| s500-c6-r003 | -1 * ts_mean(safe_div(volume, cap), 120) | 0.2766 | 64.09 | 2.38e-04 | 0.3607 | 0.396 | abandon |
| s500-c5-r001 | -1 * ts_mean(safe_div(volume * close, cap), 120) | 0.2766 | 64.09 | 2.38e-04 | 0.3607 | 0.396 | abandon |
| s500-c3-r003 | -1 * safe_div(ts_mean(safe_div(high - low, close), 10), ts_mean(safe_div(high - low, close), 120)) | 0.2766 | 64.09 | 2.38e-04 | 0.3607 | 0.396 | abandon |
| s500-c3-r002 | -1 * ts_std_dev(ts_returns(close, 1), 126) | 0.2746 | 63.95 | 2.88e-04 | 0.454 | 0.2227 | abandon |
| s500-c7-r004 | -1 * (ts_returns(close, 5) / ts_zscore((high - low) / close, 21)) * safe_div(ts_ema(volume, 5), ts_ema(volume, 63)) | 0.2745 | 209.5 | -0.001677 | 0.6349 | 0.1745 | abandon |
| s500r-c2-r001 | -1 * safe_div(ts_mean(safe_div(high - low, close), 20), ts_mean(ts_mean(safe_div(high - low, close), 20), 63)) | 0.2687 | 8.111 | 0.001673 | -0.09699 | -0.5422 | abandon |
| s500r-c7-r001 | safe_div(ts_delta(close, 200), ts_mean(close, 200)) * ts_sum(returns, 21) | 0.2683 | 7.39 | 0.001781 | 0.03575 | 0.7204 | abandon |
| s500-c2-r004 | ts_returns(close, 231) - ts_returns(close, 21) | 0.2668 | 2.12 | 0.01418 | 0.1435 | 1.068 | abandon |
| s500-c5-r003 | safe_div(ts_sum(ts_returns(close, 1), 231), 231) | 0.2663 | 2.034 | 0.01235 | 0.1447 | 0.9987 | abandon |
| s500r-c4-r001 | ts_zscore(ts_std_dev(returns, 20), 120) * (1 + ts_std_dev(safe_div(volume, ts_mean(volume, 60)), 20)) | 0.2659 | 11.03 | -0.001172 | -0.1463 | 1.063 | abandon |
| s500-c1-r002 | ts_zscore(ts_std_dev(returns, 20), 120) | 0.2659 | 11.03 | -0.001172 | -0.1463 | 1.063 | abandon |
| s500-c1-r002 | safe_div(close - ts_min(low, 60), ts_max(high, 60) - ts_min(low, 60)) | 0.2658 | 9.33 | 3.29e-04 | 0.01146 | 0.2358 | abandon |
| s500-c5-r003 | 0 - ts_zscore(safe_div(close * volume, ts_median(close * volume, 60)), 60) | 0.265 | 122.6 | -0.002627 | -0.3686 | -0.776 | abandon |
| s500r-c1-r001 | ts_zscore(ts_mean(close, 60) - close, 200) * ts_zscore(ts_mean(volume, 60) - ts_mean(volume, 20), 200) | 0.2633 | 12.83 | 0.002894 | -0.2937 | -0.5556 | abandon |
| s500-c1-r003 | safe_div(ts_mean(cap, 63), ts_max(cap, 63)) - 1 | 0.2607 | 10.94 | 0.01132 | -0.2329 | -1.478 | optimize |
| s500-c6-r005 | -safe_div(ts_mean(safe_div(high - low, close), 21), ts_mean(safe_div(high - low, close), 126)) | 0.2599 | 19.51 | -1.89e-04 | -0.9761 | 0.8475 | abandon |
| s500-c6-r005 | 1 - safe_div(ts_mean(volume * close, 5), ts_mean(volume * close, 63)) + safe_div(safe_div(high - low, close), 38) | 0.2589 | 9.244 | -0.001149 | 0.3463 | 0.07099 | abandon |
| s500-c3-r002 | -1 * safe_div(open - ts_delta(close, 1), ts_std_dev(open - ts_delta(close, 1), 20)) | 0.2578 | 19.93 | 3.24e-05 | -0.9071 | 0.8296 | optimize |
| s500r-c6-r001 | -1 * ts_mean(safe_div(volume, cap) * safe_div(close, ts_mean(close, 63)), 63) | 0.2568 | 19.52 | -2.40e-04 | -0.985 | 0.8814 | abandon |
| s500-c1-r003 | 0 - ts_zscore(safe_div(ts_mean(volume, 5), ts_mean(volume, 252)), 21) * ts_returns(volume, 5, 1) | 0.254 | 131.3 | 7.45e-04 | 0.264 | 0.1165 | abandon |
| s500-c4-r002 | ts_returns(close, 250) | 0.2537 | 2.329 | 0.01267 | 0.0616 | 0.5706 | abandon |
| s500-c7-r002 | -safe_div(ts_std_dev(ts_returns(close, 1), 60), ts_std_dev(ts_returns(close, 1), 250)) | 0.2531 | 4.515 | 0.002937 | -0.2538 | -1.555 | abandon |
| s500-c1-r004 | -safe_div(ts_std_dev(ts_returns(close, 1), 63), ts_std_dev(ts_returns(close, 1), 252)) | 0.2523 | 4.453 | 0.002911 | -0.2442 | -1.485 | abandon |
| s500r-c2-r001 | -1 * safe_div(ts_mean(safe_div(high - low, close), 20), ts_mean(safe_div(high - low, close), 63)) | 0.2498 | 8.946 | 0.001054 | -0.04858 | -0.3204 | abandon |
| s500-c7-r002 | -ts_std_dev(ts_returns(close, 1), 60) * ts_bollinger_width(close, 20, 2.0) | 0.2487 | 7.176 | 0.01263 | 0.02121 | -1.462 | optimize |
| s500r-c4-r001 | (-1) * ts_zscore(ts_std_dev(returns, 20), 120) / (1 + abs(ts_zscore(volume, 60))) | 0.246 | 55.43 | 0.003756 | 0.2652 | -0.2867 | optimize |
| s500-c5-r001 | -1 * ts_mean(safe_div(volume * close, cap), 60) | 0.2458 | 4.148 | 0.007534 | 0.2661 | -1.204 | optimize |
| s500r-c6-r001 | -1 * ts_mean(safe_div(close * volume, cap), 63) | 0.2457 | 64.96 | 1.52e-04 | 0.3932 | 0.08245 | abandon |
| s500-c1-r003 | 0 - ts_mean(safe_div(high - low, close), 63) | 0.2457 | 64.96 | 1.52e-04 | 0.3932 | 0.08245 | abandon |
| s500-c7-r004 | -1 * safe_div(ts_mean(safe_div(close * volume, cap), 10), ts_mean(safe_div(close * volume, cap), 63)) | 0.2457 | 64.96 | 1.52e-04 | 0.3932 | 0.08245 | abandon |
| s500-c7-r003 | -1 * (safe_div(ts_mean(high - low, 63), ts_mean(close, 63)) + safe_div(ts_std_dev(close, 63), ts_mean(close, 63))) | 0.2457 | 64.96 | 1.52e-04 | 0.3932 | 0.08245 | abandon |
| s500-c2-r001 | -1 * safe_div(cap, ts_mean(close * volume, 63)) | 0.2457 | 64.96 | 1.52e-04 | 0.3932 | 0.08245 | abandon |
| s500r-c2-r001 | -1 * safe_div(ts_mean(volume, 5), ts_mean(volume, 63)) | 0.2457 | 64.96 | 1.52e-04 | 0.3932 | 0.08245 | abandon |
| s500-c2-r001 | -1 * cap / ts_mean(close * volume, 63) | 0.2457 | 64.96 | 1.52e-04 | 0.3932 | 0.08245 | abandon |
| s500-c4-r003 | -1 * safe_div(ts_mean(safe_div(volume, cap), 21), ts_mean(safe_div(volume, cap), 63)) | 0.2457 | 64.96 | 1.52e-04 | 0.3932 | 0.08245 | abandon |
| s500-c4-r001 | -1 * safe_div(ts_mean(close * volume, 21), ts_mean(close, 21)) | 0.2453 | 19.82 | 6.89e-05 | -0.9071 | 0.8296 | abandon |
| s500-c5-r002 | -1 * ts_mean(safe_div(high - low, close), 21) | 0.2453 | 19.82 | 6.89e-05 | -0.9071 | 0.8296 | abandon |
| s500-c6-r005 | -ts_mean(safe_div(high - low, close), 21) | 0.2453 | 19.82 | 6.89e-05 | -0.9071 | 0.8296 | abandon |
| s500-c5-r002 | -1 * ts_mean(safe_div(volume * close, cap), 21) | 0.2453 | 19.82 | 6.89e-05 | -0.9071 | 0.8296 | abandon |
| s500-c2-r003 | -safe_div(ts_mean(volume * close, 21), ts_mean(cap, 21)) | 0.2453 | 19.82 | 6.89e-05 | -0.9071 | 0.8296 | abandon |
| s500-c1-r003 | 0 - ts_mean(safe_div(high - low, close), 21) | 0.2453 | 19.82 | 6.89e-05 | -0.9071 | 0.8296 | abandon |
| s500-c4-r003 | -1 * safe_div(ts_mean(volume, 21), ts_mean(cap, 21)) | 0.2453 | 19.82 | 6.89e-05 | -0.9071 | 0.8296 | abandon |
| s500-c4-r003 | -1 * ts_mean(safe_div(volume, cap), 21) | 0.2453 | 19.82 | 6.89e-05 | -0.9071 | 0.8296 | abandon |
| s500-c2-r003 | -safe_div(ts_mean(volume, 21), ts_mean(safe_div(close, cap), 21)) | 0.2453 | 19.82 | 6.89e-05 | -0.9071 | 0.8296 | abandon |
| s500r-c4-r001 | (-1) * ts_delta(ts_mean(cap, 60), 20) * safe_div(close, ts_mean(close, 60)) | 0.2445 | 6.937 | -0.0046 | 0.4609 | 0.2918 | optimize |
| s500-c6-r003 | -1 * safe_div(ts_mean(safe_div(high - low, close), 20), ts_mean(safe_div(high - low, close), 60)) | 0.2422 | 9.137 | 9.00e-04 | 0.00633 | -0.1383 | abandon |
| s500-c3-r006 | -1 * safe_div(ts_mean(safe_div(high - low, close), 20), ts_mean(safe_div(high - low, close), 60)) | 0.2422 | 9.137 | 9.00e-04 | 0.00633 | -0.1383 | optimize |
| s500-c3-r002 | -1 * safe_div(ts_mean(open - ts_delta(close, 1), 5), ts_std_dev(ts_mean(open - ts_delta(close, 1), 5), 20)) | 0.2419 | 19.95 | -3.70e-04 | -0.8766 | 0.9433 | optimize |
| s500r-c1-r001 | -1 * safe_div(safe_div(ts_sum(volume, 20), ts_mean(cap, 20)), abs(ts_returns(close, 20))) | 0.2417 | 19.8 | 9.46e-05 | -0.9078 | 0.8438 | abandon |
| s500r-c7-r001 | safe_div(close - ts_mean(close, 200), ts_mean(close, 200)) * ts_sum(returns, 21) | 0.2407 | 5.75 | -0.001787 | -0.3658 | 1.782 | abandon |
| s500r-c6-r001 | (ts_mean(high - low, 20) - ts_mean(abs(ts_delta(close, 1)), 20)) * ts_mean(volume, 20) | 0.2396 | 7.342 | 6.74e-04 | 0.8595 | -0.02286 | optimize |
| s500-c1-r003 | ts_returns(close, 231, 1) | 0.2395 | 2.43 | 0.01301 | -0.02186 | 0.6616 | abandon |
| s500-c7-r001 | -1 * ts_mean(ts_returns(close, 1, 1) * ts_returns(close, 1, 1), 21) | 0.2384 | 3.397 | 0.01182 | -0.0402 | -1.414 | abandon |
| s500-c7-r001 | -1 * ts_std_dev(ts_returns(close, 1, 1), 21) | 0.2376 | 16.47 | 0.01223 | -0.1334 | -1.265 | abandon |
| s500-c3-r002 | -1 * safe_div((open - ts_delta(close, 1)) + ts_mean(open - close, 5), ts_std_dev(open - close, 20)) | 0.2373 | 19.95 | -1.13e-04 | -0.9252 | 0.893 | optimize |
| s500-c6-r004 | -1 * safe_div(ts_std_dev(ts_returns(close, 1, 1), 60), ts_std_dev(cap, 60)) | 0.2364 | 19.74 | -2.77e-04 | -0.8658 | 0.738 | abandon |
| s500-c6-r004 | -1 * safe_div(ts_std_dev(ts_returns(close, 1, 1), 60), ts_mean(cap, 60)) | 0.2364 | 19.74 | -2.77e-04 | -0.8658 | 0.738 | abandon |
| s500-c3-r006 | -1 * safe_div(ts_max(abs(ts_returns(close, 1)), 60), ts_std_dev(ts_returns(close, 1), 60)) | 0.2364 | 19.74 | -2.77e-04 | -0.8658 | 0.738 | abandon |
| s500-c6-r001 | -(safe_div(ts_std_dev(ts_returns(close, 1), 10), ts_std_dev(ts_returns(close, 1), 60))) | 0.2364 | 19.74 | -2.77e-04 | -0.8658 | 0.738 | abandon |
| s500r-c7-r001 | -1 * ts_std_dev(ts_returns(close, 1), 60) | 0.2364 | 19.74 | -2.77e-04 | -0.8658 | 0.738 | abandon |
| s500-c1-r002 | -1.0 * ts_std_dev(ts_returns(close, 1, 1), 60) | 0.2364 | 19.74 | -2.77e-04 | -0.8658 | 0.738 | abandon |
| s500-c7-r002 | -ts_std_dev(ts_returns(close, 1), 60) | 0.2364 | 19.74 | -2.77e-04 | -0.8658 | 0.738 | abandon |
| s500r-c2-r001 | -1 * ts_zscore(ts_mean(safe_div(high - low, close), 20), 63) | 0.2353 | 29.41 | 0.002046 | -0.1801 | -0.2135 | abandon |
| s500-c6-r005 | -ts_mean(safe_div(safe_div(volume * close, ts_mean(volume * close, 21)), safe_div(cap, ts_mean(cap, 21))), 21) | 0.2341 | 10.97 | 5.15e-04 | 0.03993 | -0.1676 | abandon |
| s500-c5-r003 | 0 - ts_std_dev(ts_returns(close, 1), 63) | 0.2315 | 19.72 | -3.17e-04 | -0.9085 | 0.5859 | abandon |
| s500-c3-r002 | -1 * ts_std_dev(ts_returns(close, 1), 63) | 0.2315 | 19.72 | -3.17e-04 | -0.9085 | 0.5859 | abandon |
| s500-c2-r004 | 0 - ts_std_dev(ts_returns(close, 1), 63) | 0.2315 | 19.72 | -3.17e-04 | -0.9085 | 0.5859 | abandon |
| s500-c3-r005 | -(safe_div(ts_std_dev(ts_returns(close, 1), 63), safe_div(cap, ts_mean(cap, 63)) * safe_div(volume, ts_mean(volume, 63)))) | 0.2315 | 19.72 | -3.17e-04 | -0.9085 | 0.5859 | abandon |
| s500-c5-r003 | 0 - safe_div(ts_std_dev(ts_returns(close, 1), 63), ts_mean(abs(ts_returns(close, 1)), 63)) | 0.2315 | 19.72 | -3.17e-04 | -0.9085 | 0.5859 | abandon |
| s500-c2-r001 | -1 * ts_zscore(ts_mean(volume * close, 5), 60) | 0.2298 | 9.919 | -7.47e-04 | 0.4812 | -0.207 | optimize |
| s500-c1-r004 | -safe_div(ts_std_dev(returns, 21), ts_mean(ts_std_dev(returns, 252), 21)) | 0.2291 | 5.77 | 0.003034 | -0.2909 | -1.715 | abandon |
| s500-c3-r002 | -1 * safe_div(ts_zscore(volume, 63), ts_mean(close, 21)) | 0.2278 | 11.54 | 0.001015 | 0.3294 | -0.009865 | abandon |
| s500-c7-r003 | -1 * safe_div(ts_mean(safe_div(high - low, close), 21), ts_mean(safe_div(ts_std_dev(close, 21), close), 21)) | 0.2259 | 65.1 | 9.53e-05 | 0.377 | 0.2379 | abandon |
| s500-c7-r003 | -1 * ts_mean(safe_div(ts_range(high - low, 21), close), 21) | 0.2259 | 65.1 | 9.53e-05 | 0.377 | 0.2379 | abandon |
| s500-c5-r002 | -1 * safe_div(ts_mean(safe_div(high - low, close), 21), ts_range(ts_mean(safe_div(high - low, close), 21), 21)) | 0.2259 | 65.1 | 9.53e-05 | 0.377 | 0.2379 | abandon |
| s500-c5-r001 | -1 * ts_mean(safe_div(high - low, close), 20) | 0.2248 | 19.83 | -7.65e-05 | -0.9252 | 0.8833 | optimize |
| s500r-c3-r001 | -1 * ts_mean(safe_div(high - low, close), 20) | 0.2248 | 19.83 | -7.65e-05 | -0.9252 | 0.8833 | abandon |
| s500-c6-r003 | -1 * safe_div(volume, ts_median(volume, 20)) | 0.2248 | 19.83 | -7.65e-05 | -0.9252 | 0.8833 | abandon |
| s500-c3-r001 | -1 * ts_mean(safe_div(high - low, close), 20) | 0.2248 | 19.83 | -7.65e-05 | -0.9252 | 0.8833 | optimize |
| s500r-c3-r001 | -1 * safe_div(ts_mean(high - low, 20), ts_mean(close, 20)) | 0.2248 | 19.83 | -7.65e-05 | -0.9252 | 0.8833 | abandon |
| s500-c4-r005 | -1 * safe_div(volume, ts_mean(volume, 20)) | 0.2248 | 19.83 | -7.65e-05 | -0.9252 | 0.8833 | abandon |
| s500-c5-r001 | -1 * safe_div(ts_mean(volume, 20), ts_mean(volume, 252)) - safe_div(ts_returns(close, 1), 1 + abs(ts_returns(close, 1))) | 0.2221 | 5.083 | 0.003176 | 0.03692 | -0.24 | optimize |
| s500-c3-r004 | -1 * ts_median(safe_div(high - low, close), 22) | 0.2215 | 2.621 | 0.01171 | -0.09165 | -1.279 | optimize |
| s500-c5-r002 | -1 * ts_mean(ts_returns(close, 5, 0), 5) * ts_mean(ts_returns(close, 5, 0), 5) | 0.2214 | 6.554 | 0.01159 | 0.04607 | -1.629 | optimize |
| s500-c5-r004 | -1 * ts_mean(safe_div(0.5 * (abs(returns) - returns), volume * close), 21) | 0.2203 | 19.81 | -9.92e-05 | -0.8725 | 0.8239 | abandon |
| s500-c5-r004 | -1 * ts_mean(abs(returns) / (close * volume), 21) | 0.2201 | 19.81 | -1.17e-04 | -0.8725 | 0.8239 | abandon |
| s500-c2-r003 | -safe_div(cap - ts_delta(cap, 21), ts_mean(volume * close, 21)) | 0.2201 | 19.81 | -1.17e-04 | -0.8725 | 0.8239 | abandon |
| s500-c5-r004 | -1 * safe_div(ts_std_dev(ts_returns(close, 1), 21), abs(ts_mean(ts_returns(close, 1), 21))) | 0.2201 | 19.81 | -1.17e-04 | -0.8725 | 0.8239 | abandon |
| s500-c3-r006 | -1 * safe_div(ts_median(safe_div(close * volume, cap), 20), ts_median(safe_div(close * volume, cap), 60)) | 0.2186 | 8.546 | 1.85e-04 | 0.3696 | -0.2433 | abandon |
| s500-c2-r001 | -1 * ts_mean(safe_div(high - low, high + low), 10) | 0.2179 | 3.103 | 0.01169 | -0.07571 | -1.275 | abandon |
| s500-c3-r004 | -1 * ts_zscore(ts_std_dev(returns, 21), 63) | 0.217 | 8.348 | 0.001348 | 0.133 | -0.5895 | abandon |
| s500-c7-r004 | ts_zscore(ts_median(safe_div(abs(ts_returns(close, 1)), close * volume), 63), 252) | 0.2159 | 3.04 | -0.005501 | -0.08581 | 0.2013 | optimize |
| s500-c2-r003 | ts_delta(safe_div(1, ts_mean(cap, 21)), 63) * safe_div(cap, ts_mean(volume * close, 63)) | 0.2157 | 6.628 | -0.005234 | 0.4205 | 0.2584 | optimize |
| s500-c5-r001 | -1 * ts_mean(safe_div(high - low, close), 60) | 0.2152 | 5.357 | 0.01225 | -0.04695 | -1.348 | optimize |
| s500-c7-r001 | -1 * ts_returns(ts_mean(cap, 21), 63, 1) | 0.2149 | 6.629 | -0.005241 | 0.4232 | 0.2584 | abandon |
| s500-c7-r003 | -1 * safe_div(ts_mean(safe_div(volume, cap), 21), ts_mean(safe_div(volume, cap), 252)) | 0.2046 | 4.222 | 0.007834 | 9.36e-04 | 0.3445 | abandon |
| s500r-c5-r001 | -1 * safe_div(ts_mean(safe_div(volume, cap), 21), ts_mean(safe_div(volume, cap), 252)) | 0.2046 | 4.222 | 0.007834 | 9.36e-04 | 0.3445 | abandon |
| s500-c4-r001 | -1 * safe_div(ts_mean(cap, 252), close) | 0.2041 | 62.28 | 8.89e-06 | 0.5213 | 0.04841 | abandon |
| s500-c5-r001 | -1 * ts_bollinger_width((high - low) / close, 20) * safe_div(ts_mean(volume, 252), ts_mean(volume, 60)) | 0.2041 | 62.28 | 8.89e-06 | 0.5213 | 0.04841 | abandon |
| s500-c5-r001 | -1 * safe_div(ts_std_dev(safe_div(high - low, close), 20), ts_std_dev(safe_div(high - low, close), 252)) * ts_mean(volume, 20) | 0.2041 | 62.28 | 8.89e-06 | 0.5213 | 0.04841 | abandon |
| s500-c4-r001 | -1 * safe_div(ts_mean(cap, 252), ts_mean(close, 252)) | 0.2041 | 62.28 | 8.89e-06 | 0.5213 | 0.04841 | abandon |
| s500-c2-r001 | -1 * ts_mean(safe_div(low, high + low), 10) | 0.1963 | 7.965 | -9.96e-04 | -0.263 | -0.2546 | abandon |
| s500-c3-r003 | -1 * ts_mean(ts_returns(close, 1) * ts_zscore(volume, 20), 5) | 0.1956 | 15.91 | 0.00591 | 0.281 | 0.3398 | abandon |
| s500-c5-r002 | -1 * ts_mean(safe_div(ts_delta(high, 1) - ts_delta(low, 1), ts_delta(close, 147)), 21) | 0.1883 | 23.46 | 0.001575 | 0.6211 | 0.6624 | abandon |
| s500-c6-r003 | -1 * ts_median(safe_div(volume, cap), 60) | 0.1879 | 64.98 | 2.03e-04 | 0.472 | 0.3401 | abandon |
| s500-c2-r004 | 0 - safe_div(ts_mean(volume, 5), ts_mean(volume, 60)) * (1 + abs(ts_returns(close, 1))) * (1 + abs(ts_returns(close, 1))) | 0.1879 | 64.98 | 2.03e-04 | 0.472 | 0.3401 | abandon |
| s500-c3-r006 | -1 * safe_div(ts_mean(safe_div(close * volume, cap), 5), ts_mean(safe_div(close * volume, cap), 60)) | 0.1879 | 64.98 | 2.03e-04 | 0.472 | 0.3401 | abandon |
| s500-c3-r005 | -(ts_extreme_ratio(volume, 20) * ts_extreme_ratio(close, 60)) | 0.1879 | 64.98 | 2.03e-04 | 0.472 | 0.3401 | optimize |
| s500-c3-r004 | -1 * safe_div(ts_mean(volume, 5), ts_mean(volume, 60)) | 0.1879 | 64.98 | 2.03e-04 | 0.472 | 0.3401 | abandon |
| s500r-c3-r001 | -1 * ts_mean(safe_div(volume, cap), 60) | 0.1879 | 64.98 | 2.03e-04 | 0.472 | 0.3401 | abandon |
| s500r-c2-r001 | -1 * safe_div(ts_mean(volume, 5), ts_mean(volume, 60)) | 0.1879 | 64.98 | 2.03e-04 | 0.472 | 0.3401 | abandon |
| s500-c4-r002 | -safe_div(ts_mean(volume, 5), ts_mean(volume, 60)) | 0.1879 | 64.98 | 2.03e-04 | 0.472 | 0.3401 | abandon |
| s500-c4-r005 | -1 * safe_div(ts_mean(volume, 3), ts_median(volume, 60)) | 0.1879 | 64.98 | 2.03e-04 | 0.472 | 0.3401 | abandon |
| s500r-c3-r001 | -1 * safe_div(ts_mean(volume, 60), ts_mean(cap, 60)) | 0.1879 | 64.98 | 2.03e-04 | 0.472 | 0.3401 | optimize |
| s500-c2-r004 | 0 - safe_div(ts_mean(volume, 5), ts_mean(volume, 60)) * (1 + abs(ts_returns(close, 1))) | 0.1879 | 64.98 | 2.03e-04 | 0.472 | 0.3401 | optimize |
| s500-c6-r003 | -1 * safe_div(ts_mean(safe_div(high - low, close), 5), ts_mean(safe_div(high - low, close), 60)) | 0.1879 | 64.98 | 2.03e-04 | 0.472 | 0.3401 | abandon |
| s500-c3-r006 | -1 * safe_div(ts_mean(safe_div(close * volume, cap), 20), ts_mean(safe_div(close * volume, cap), 60)) | 0.1879 | 64.98 | 2.03e-04 | 0.472 | 0.3401 | abandon |
| s500-c2-r002 | -1.0 * safe_div(ts_mean(safe_div(high - low, close), 10), ts_mean(safe_div(high - low, close), 60)) | 0.1879 | 64.98 | 2.03e-04 | 0.472 | 0.3401 | abandon |
| s500-c5-r002 | safe_div(ts_delta(close, 21), ts_delta(close, 147)) | 0.1851 | 9.498 | 0.001861 | 0.3078 | -0.5073 | abandon |
| s500-c1-r004 | -safe_div(ts_std_dev(ts_returns(close, 1), 63), ts_mean(ts_std_dev(ts_returns(close, 1), 63), 252)) | 0.1804 | 4.072 | 0.002794 | -0.2376 | -1.635 | abandon |
| s500r-c1-r001 | (1 - close / ts_mean(close, 60)) * (1 - ts_mean(volume, 20) / ts_mean(volume, 200)) | 0.1757 | 5.925 | 0.001517 | -0.9453 | 0.1592 | abandon |
| s500r-c1-r001 | ts_returns(close, 60) - 0.2 * safe_div(ts_mean(volume, 20), ts_mean(volume, 120)) | 0.1757 | 4.703 | 4.77e-04 | -0.08196 | 0.5074 | optimize |
| s500-c5-r003 | safe_div(close - ts_min(low, 63), ts_max(high, 63) - ts_min(low, 63)) | 0.1714 | 9.294 | 2.48e-04 | 0.2716 | 0.6339 | abandon |
| s500-c4-r001 | safe_div(close - ts_min(low, 63), ts_max(high, 63) - ts_min(low, 63)) | 0.1714 | 9.294 | 2.48e-04 | 0.2716 | 0.6339 | abandon |
| s500r-c1-r001 | ts_returns(close, 5) - ts_mean(cap, 60) / ts_mean(cap, 200) | 0.1682 | 62.48 | -2.61e-04 | 0.5045 | 0.06049 | optimize |
| s500r-c7-r001 | ts_returns(close, 126) - ts_returns(close, 5) | 0.1656 | 2.809 | 0.01049 | -0.0861 | 0.8222 | abandon |
| s500-c5-r001 | -1 * ts_returns(close, 3) * ts_zscore(volume, 20) | 0.165 | 26.85 | 0.005254 | -0.05319 | 0.4717 | abandon |
| s500-c2-r001 | -1 * ts_zscore(ts_mean(safe_div(high - low, close * volume), 10), 63) | 0.1647 | 32.9 | 0.001382 | -0.02753 | 0.1945 | abandon |
| s500-c1-r004 | -safe_div(ts_std_dev(ts_returns(close, 1), 63), ts_mean(ts_std_dev(ts_returns(close, 1), 252), 63)) | 0.1645 | 4.071 | 0.002545 | -0.2545 | -1.556 | abandon |
| s500-c1-r004 | safe_div(close - ts_ema(close, 252), ts_std_dev(ts_returns(close, 1), 63)) | 0.1606 | 2.315 | 0.01181 | -0.2196 | -0.0158 | abandon |
| s500-c2-r003 | -ts_mean(ts_zscore(safe_div(high - low, close), 40), 10) | 0.1596 | 29.67 | 0.00141 | 0.003124 | -0.6362 | abandon |
| s500-c1-r003 | ts_min_max_diff(cap, 63, 0.5) | 0.1565 | 4.37 | 0.002707 | 0.3118 | -0.4356 | optimize |
| s500-c1-r001 | -1 * safe_div(close - ts_min(low, 252), ts_range(high, 252) - ts_max(low, 252) + ts_min(low, 252)) | 0.1535 | 6.32 | -0.001121 | 0.1252 | -0.8593 | abandon |
| s500-c3-r004 | ts_sum(ts_returns(close, 1, 0), 126) | 0.1533 | 2.747 | 0.008956 | -0.07233 | 0.8084 | abandon |
| s500-c5-r002 | -1 * ts_max(ts_zscore(safe_div(volume * close, cap), 21), 21) | 0.1533 | 51.37 | -3.87e-04 | 0.008351 | -0.06653 | abandon |
| s500-c6-r001 | ts_returns(close, 200) | 0.153 | 2.171 | 0.0131 | 0.08858 | 1.005 | abandon |
| s500-c2-r001 | -1 * ts_zscore(ts_std_dev(returns, 60), 252) | 0.1508 | 12.14 | 0.001531 | 0.6135 | -1.648 | abandon |
| s500-c7-r001 | -1 * ts_zscore(ts_returns(close, 21, 1), 63) * -1 * ts_zscore(ts_mean(volume, 10), 63) | 0.1466 | 16.72 | 0.001222 | -0.02682 | -0.416 | abandon |
| s500-c7-r002 | ts_returns(close, 120) * safe_div(ts_mean(volume, 120), ts_mean(volume, 250)) | 0.1423 | 2.772 | 0.009104 | -0.001906 | 0.8237 | abandon |
| s500-c6-r001 | safe_div(ts_returns(close, 200), ts_std_dev(ts_mean(ts_returns(close, 200), 5), 60)) | 0.1416 | 2.633 | 0.01327 | -0.04256 | 0.328 | abandon |
| s500-c7-r001 | safe_div(ts_mean(volume, 10), ts_mean(volume, 63)) * (1 * ts_returns(close, 21, 1) - 1) | 0.1379 | 19.64 | -6.29e-04 | -0.8873 | 1.186 | abandon |
| s500r-c3-r001 | -1 * ts_zscore(ts_std_dev(ts_returns(close, 1), 20), 120) | 0.1369 | 27.84 | 0.002939 | 0.1015 | -0.3987 | abandon |
| s500-c6-r004 | -1 * ts_zscore(ts_std_dev(returns, 20), 120) | 0.1369 | 27.84 | 0.002939 | 0.1015 | -0.3987 | optimize |
| s500r-c1-r001 | -1 * ts_zscore(high - low, 20) * ts_zscore(high + low - 2 * close, 60) | 0.1364 | 30.28 | -5.38e-04 | 0.1255 | 0.1633 | optimize |
| s500r-c1-r001 | -1 * ts_zscore(high - low, 20) * ts_zscore(high / 2 + low / 2 - close, 60) | 0.1364 | 30.28 | -5.38e-04 | 0.1255 | 0.1633 | optimize |
| s500-c1-r001 | ts_returns(close, 63, 0) - ts_returns(close, 5, 0) | 0.1362 | 4.306 | 0.006847 | -0.1286 | 0.2888 | abandon |
| s500-c3-r003 | -1 * (safe_div(ts_mean(safe_div(high - low, close), 20), ts_mean(safe_div(high - low, close), 120)) - 1) | 0.135 | 5.625 | 0.002425 | 0.1796 | -1.037 | abandon |
| s500-c4-r003 | -1 * ts_av_diff(volume, 20) | 0.1339 | 21.01 | -6.93e-04 | 0.3644 | 0.654 | abandon |
| s500-c5-r004 | safe_div(close - ts_min(close, 126), ts_max(close, 126) - ts_min(close, 126)) | 0.1337 | 6.454 | 0.009647 | -0.01019 | 0.239 | abandon |
| s500-c2-r003 | -ts_zscore(safe_div(ts_mean(volume * close, 21), ts_mean(cap, 63)), 63) | 0.133 | 7.571 | 0.001965 | 0.6053 | 0.09207 | abandon |
| s500r-c7-r001 | safe_div(close, ts_mean(close, 252)) * (1 + ts_returns(close, 126) - ts_returns(close, 5)) * (1 + ts_sum(ts_returns(close, 1), 21)) | 0.1322 | 8.67 | 0.002072 | 1.12 | 0.6613 | abandon |
| s500-c1-r004 | safe_div(close, ts_ema(close, 252)) - 1 | 0.1316 | 2.44 | 0.01188 | -0.052 | 0.6608 | abandon |
| s500-c7-r003 | safe_div(ts_mean(close, 20), ts_mean(close, 200)) - 1 + 0 * ts_zscore(volume, 200) | 0.1311 | 2.445 | 0.01119 | -0.009875 | 0.6913 | abandon |
| s500-c7-r004 | ts_zscore(ts_mean(safe_div(abs(ts_returns(close, 1)), close * volume), 63), 126) | 0.1283 | 7.974 | -0.005122 | -0.1053 | 0.9215 | optimize |
| s500r-c7-r001 | ts_returns(close, 126) | 0.124 | 2.747 | 0.009989 | -0.09979 | 0.8154 | abandon |
| s500-c3-r001 | ts_zscore(safe_div(ts_mean(volume, 5), ts_mean(volume, 250)), 60) * (safe_div(close, ts_mean(close, 20)) - 1) | 0.1231 | 18.41 | 8.59e-04 | -0.001306 | -0.2163 | abandon |
| s500r-c4-r001 | (-1) * ts_zscore(ts_median(cap, 60), 120) * safe_div(ts_mean(close, 60), ts_mean(close, 60)) | 0.1186 | 3.815 | -0.008779 | 0.1406 | 0.1755 | abandon |
| s500-c3-r002 | -1 * ts_delta(ts_std_dev(returns, 20), 5) | 0.1185 | 67.41 | 0.001816 | 0.2678 | 0.4555 | optimize |
| s500-c6-r002 | 0 - ts_scale(ts_mean(safe_div(volume * close, cap), 63), 63) | 0.1168 | 6.92 | 1.36e-04 | 0.7253 | -0.9915 | abandon |
| s500-c1-r001 | -1 * ts_scale(ts_zscore(ts_std_dev(ts_returns(close, 1, 0), 21), 252) + ts_zscore(safe_div(ts_mean(volume, 21), ts_mean(cap, 21)), 252), 252, 0) | 0.1144 | 7.11 | 5.71e-04 | -0.3748 | -0.6696 | abandon |
| s500-c7-r002 | (safe_div(close, ts_mean(close, 200)) - 1) + (safe_div(ts_mean(close, 50), ts_mean(close, 200)) - 1) | 0.1143 | 2.236 | 0.01106 | -0.008067 | 0.7499 | abandon |
| s500-c4-r002 | ts_returns(close, 120) | 0.1142 | 2.82 | 0.009737 | -0.08655 | 0.7465 | abandon |
| s500r-c4-r001 | (-1) * ts_returns(close, 20) * (-1) * ts_zscore(ts_mean(volume, 5), 60) | 0.1118 | 18.74 | 4.59e-04 | -0.1914 | -0.4282 | optimize |
| s500r-c4-r001 | (-1) * ((1 - safe_div(close, ts_max(close, 120))) + (1 - safe_div(cap, ts_max(cap, 120)))) | 0.1024 | 7.717 | 0.004972 | -0.4788 | -0.09869 | abandon |
| s500-c6-r003 | safe_div(ts_sum(returns, 120), ts_std_dev(returns, 120)) * ts_ir(safe_div(ts_mean(volume, 20), ts_mean(volume, 120)), 20) | 0.09526 | 3.184 | 0.01049 | -0.251 | 0.1917 | optimize |
| s500-c1-r003 | 0 - safe_div(ts_mean(ts_range(high, 21) - ts_range(low, 21), 21), ts_mean(close, 63)) | 0.09475 | 12.33 | 0.002841 | 0.4343 | 0.172 | abandon |
| s500-c5-r001 | -1 * ts_mean(ts_zscore(safe_div(volume * close, cap), 252), 60) | 0.08574 | 2.826 | 0.00268 | -0.0307 | 0.1252 | abandon |
| s500r-c6-r001 | ts_returns(close, 21, 0) * ts_zscore(volume, 21) | 0.08525 | 22.24 | -0.001432 | 0.778 | -0.006541 | abandon |
| s500-c6-r004 | -1 * safe_div(ts_zscore(volume, 20) * ts_zscore(ts_returns(close, 1, 1), 20), ts_ir(cap, 60)) | 0.0803 | 16.19 | 0.006112 | 0.089 | -0.00943 | abandon |
| s500-c1-r001 | -1 * (ts_zscore(ts_std_dev(ts_returns(close, 1, 0), 21), 252) + ts_zscore(safe_div(ts_mean(volume, 21), ts_mean(cap, 21)), 252)) | 0.07948 | 18.52 | 0.004647 | 0.2034 | 0.06584 | abandon |
| s500r-c6-r001 | ts_mean(safe_div(high - low, abs(ts_delta(close, 1))) * safe_div(volume, ts_mean(volume, 20)), 20) | 0.07682 | 23.4 | 0.001228 | 0.2152 | 0.004773 | abandon |
| s500-c4-r004 | -ts_zscore(safe_div(ts_std_dev(ts_returns(close, 1), 10), ts_std_dev(ts_returns(close, 1), 120)), 60) | 0.07218 | 42.92 | 9.94e-04 | 0.1111 | -0.7825 | abandon |
| s500-c1-r004 | safe_div(close, ts_mean(close, 126)) - 1 | 0.07191 | 3.283 | 0.00742 | -0.1751 | 0.3484 | abandon |
| s500-c1-r001 | ts_returns(close, 63, 0) | 0.07061 | 4.085 | 0.005953 | -0.147 | 0.2939 | abandon |
| s500r-c1-r001 | ts_bollinger_percent(close, 60, 2) * (1 - abs(ts_bollinger_percent(close, 60, 2) - 0.5)) | 0.06881 | 12.66 | 0.001894 | 0.009851 | -0.08049 | optimize |
| s500-c7-r002 | (safe_div(close, ts_ema(close, 200)) - 1) * safe_div(ts_mean(close, 50), ts_ema(close, 200)) | 0.06483 | 2.708 | 0.01089 | -0.07857 | 0.7248 | abandon |
| s500r-c2-r001 | ts_ir(2 * safe_div(close - low, high - low) - 1, 30) | 0.06345 | 6.076 | 0.005745 | -0.2232 | 0.07545 | optimize |
| s500r-c4-r001 | (-1) * (safe_div(close - ts_min(low, 60), ts_max(high, 60) - ts_min(low, 60)) - ts_bollinger_position(close, 20, 2.0)) | 0.0596 | 8.207 | -0.008406 | 0.2434 | 0.4459 | optimize |
| s500-c7-r002 | (safe_div(close, ts_mean(close, 200)) - 1) * safe_div(ts_mean(close, 50), ts_mean(close, 200)) | 0.05742 | 2.576 | 0.01021 | -0.0403 | 0.8319 | abandon |
| s500r-c5-r001 | ts_bollinger_position(close, 10, 2.0) * safe_div(ts_mean(safe_div(high - low, close), 60), ts_mean(safe_div(high - low, close), 10)) | 0.05586 | 111.5 | -0.002504 | 0.2635 | 0.418 | abandon |
| s500-c5-r001 | -1 * ts_returns(close, 1) * safe_div(volume - ts_mean(volume, 20), ts_std_dev(volume, 20) + ts_mean(volume, 20)) | 0.05442 | 13.07 | 0.003583 | -0.08814 | -0.01055 | abandon |
| s500r-c1-r001 | ts_returns(close, 60) * (1 - 0.2 * safe_div(ts_mean(volume, 20), ts_mean(volume, 120))) | 0.05218 | 4.173 | 0.0056 | -0.2263 | 0.1647 | abandon |
| s500r-c5-r001 | -1 * ts_zscore(safe_div(ts_mean(volume, 5), ts_mean(cap, 5)), 252) | 0.04864 | 6.295 | 0.0068 | 0.1764 | 0.4213 | abandon |
| s500-c5-r001 | -1 * ts_returns(close, 1) * ts_zscore(volume, 20) | 0.0433 | 14.59 | 0.004243 | -0.009156 | 0.06447 | abandon |
| s500-c7-r001 | -1 * ts_zscore(ts_mean(cap, 21), 252) | 0.04174 | 3.694 | -0.009908 | 0.1273 | -0.289 | abandon |
| s500-c3-r001 | -1 * ts_delta(close, 3) * ts_zscore(safe_div(ts_mean(volume, 5), ts_mean(volume, 60)), 20) | 0.03483 | 61.68 | -0.003048 | -0.4751 | 0.437 | abandon |
| s500-c1-r003 | 0 - ts_zscore(volume, 252) | 0.02942 | 10.34 | 0.001883 | 0.2251 | 0.05838 | abandon |
| s500-c7-r003 | safe_div(safe_div(ts_mean(close, 20), ts_mean(close, 200)) - 1, ts_std_dev(ts_returns(close, 1), 60)) * (1 + abs(ts_zscore(volume, 60))) | 0.02428 | 2.742 | 0.01119 | -0.0555 | 0.1148 | abandon |
| s500-c3-r001 | -1 * ts_zscore(ts_mean(safe_div(high - low, close), 20), 120) | 0.02295 | 26.18 | 0.00197 | 0.01423 | -0.5729 | optimize |
| s500r-c1-r001 | ts_bollinger_position(close, 60, 2) | 0.01888 | 12.86 | 0.001538 | -2.79e-04 | -0.1102 | abandon |
| s500-c6-r001 | ts_returns(close, 10) * safe_div(ts_mean(volume, 5), ts_mean(volume, 60)) * safe_div(ts_mean(volume, 5), ts_mean(volume, 60)) | 0.01847 | 8.261 | -0.002684 | -0.4315 | 0.6185 | abandon |
| s500r-c7-r001 | -1 * ts_zscore(ts_mean(safe_div(volume * close, cap), 21), 126) | 0.01801 | 5.407 | 0.00129 | 0.3134 | -0.4347 | abandon |
| s500-c4-r003 | -1 * 0.5 * (ts_zscore(volume, 60) + abs(ts_zscore(volume, 60))) | 0.01601 | 114 | -0.005625 | -0.275 | -0.297 | optimize |
| s500r-c1-r001 | -1 * ts_zscore(safe_div(ts_mean(safe_div(volume, cap), 20), ts_mean(abs(ts_returns(close, 1)), 20)), 120) | 0.0061 | 5.927 | 0.003942 | 0.07068 | 0.4731 | optimize |
| s500-c3-r004 | ts_bollinger_percent(close, 63, 2.0) | 0.003525 | 12.23 | 0.001494 | -0.1054 | -0.02711 | abandon |
| s500-c6-r003 | -1 * safe_div(ts_delta(volume, 5), ts_mean(volume, 20)) | -0.01902 | 121 | -0.003489 | -0.154 | -0.8302 | optimize |
| s500-c1-r003 | 0 - ts_zscore(safe_div(ts_mean(volume, 63), ts_mean(volume, 252)), 252) | -0.02131 | 7.734 | 9.36e-04 | 0.6023 | -0.1243 | abandon |
| s500r-c2-r001 | ts_mean(2 * safe_div(close - low, high - low) - 1, 20) | -0.0254 | 7.41 | 0.003833 | -0.2156 | 0.2546 | abandon |
| s500-c3-r003 | ts_ir(safe_div(close - low, high - low) - 0.5, 20) | -0.0254 | 7.41 | 0.003833 | -0.2156 | 0.2546 | abandon |
| s500-c6-r003 | safe_div(ts_mean(returns, 60), ts_std_dev(returns, 60)) * safe_div(ts_mean(volume, 20), ts_mean(volume, 252)) | -0.02567 | 4.141 | 0.006176 | -0.3131 | -0.2134 | abandon |
| s500-c3-r001 | (safe_div(close, ts_mean(close, 5)) - 1) * (1 + ts_zscore(safe_div(ts_mean(volume, 5), ts_mean(volume, 60)), 60)) | -0.02661 | 103.7 | -0.008047 | -0.09327 | -1.136 | abandon |
| s500r-c5-r001 | ts_sum(safe_div(open, ts_delta(close, 1)) - 1 - (safe_div(close, open) - 1), 21) | -0.03013 | 12.73 | 5.60e-04 | 0.2734 | -0.3914 | abandon |
| s500r-c6-r001 | ts_returns(close, 21, 0) * (ts_zscore(volume, 126) + abs(ts_zscore(volume, 126))) / 2 | -0.03157 | 17.49 | -0.002698 | -0.1074 | -0.01546 | abandon |
| s500-c6-r004 | safe_div(close - ts_min(low, 20), ts_range(high, 20)) - safe_div(ts_range(high, 20), ts_mean(close, 20)) | -0.03215 | 7.601 | 0.00456 | -0.01297 | -0.4176 | abandon |
| s500-c2-r004 | ts_mean(ts_returns(close, 1) * safe_div(volume, ts_mean(volume, 63)), 63) | -0.03652 | 4.042 | 4.33e-04 | -0.3275 | 0.4618 | abandon |
| s500-c1-r003 | 0 - ts_zscore(safe_div(ts_mean(volume, 21), ts_mean(volume, 252)), 252) | -0.04189 | 4.264 | 0.001897 | 0.4166 | -0.1836 | abandon |
| s500-c6-r003 | safe_div(ts_sum(returns, 60), ts_std_dev(returns, 60)) * safe_div(ts_mean(volume, 20), ts_mean(volume, 60)) | -0.04215 | 4.284 | 0.006879 | -0.2881 | -0.232 | optimize |
| s500-c4-r004 | -((safe_div(ts_mean(volume, 5) - ts_median(volume, 60), ts_std_dev(volume, 60))) + ts_returns(close, 10)) | -0.04768 | 9.676 | 8.36e-04 | 0.6444 | -0.2729 | abandon |
| s500r-c6-r001 | safe_div(ts_returns(close, 60, 0), ts_std_dev(ts_returns(close, 1, 0), 60)) | -0.04892 | 4.696 | 0.006405 | -0.2685 | -0.5579 | abandon |
| s500-c4-r001 | -1 * (ts_zscore(volume, 21) + ts_zscore(close * volume, 21)) | -0.04925 | 134.4 | -0.004827 | -0.3919 | -0.9972 | abandon |
| s500r-c6-r001 | ts_ir(ts_returns(close, 1, 0), 60) | -0.05481 | 4.221 | 0.006887 | -0.2534 | -0.2328 | abandon |
| s500-c4-r005 | safe_div(ts_mean(ts_returns(close, 1), 60), ts_std_dev(ts_returns(close, 1), 60)) | -0.05481 | 4.221 | 0.006887 | -0.2534 | -0.2328 | abandon |
| s500-c7-r001 | ts_returns(close, 20, 1) * safe_div(ts_mean(volume, 20), ts_mean(volume, 126)) | -0.05952 | 6.849 | -7.01e-04 | -0.5675 | 0.4658 | abandon |
| s500-c7-r004 | -1 * ts_sum(open / close - 1, 5) | -0.06318 | 11.69 | -0.0034 | 0.003651 | 0.5236 | abandon |
| s500-c4-r004 | -(safe_div(ts_mean(volume, 5) - ts_mean(volume, 63), ts_std_dev(volume, 63)) + ts_returns(close, 10)) | -0.06461 | 44.75 | -7.10e-04 | -0.03567 | -0.5089 | abandon |
| s500-c1-r003 | 0 - ts_zscore(safe_div(ts_mean(volume, 21), ts_mean(volume, 252)), 63) | -0.0805 | 7.189 | 2.34e-05 | 0.22 | -0.7365 | abandon |
| s500-c7-r001 | ts_returns(close, 20, 1) * ts_max(safe_div(ts_mean(volume, 20), ts_mean(volume, 126)), 63) | -0.08439 | 6.826 | -0.00108 | -0.4792 | 0.4838 | abandon |
| s500r-c4-r001 | (-1) * ts_returns(close, 20, 1) + (-1) * ts_zscore(ts_mean(volume, 5), 60) | -0.08542 | 10.2 | 9.23e-04 | 0.2605 | -0.3898 | abandon |
| s500-c1-r004 | safe_div(ts_returns(close, 21), safe_div(ts_mean(volume, 21), ts_mean(volume, 126))) | -0.1113 | 6.789 | -4.46e-04 | -0.3801 | 0.3011 | abandon |
| s500-c7-r004 | -1 * ts_sum(safe_div(ts_returns(open, 1) - ts_returns(close, 1), ts_std_dev(ts_returns(open, 1) - ts_returns(close, 1), 21)), 3) | -0.1189 | 157.7 | -0.005954 | -0.1713 | 0.3423 | abandon |
| s500-c1-r002 | safe_div(close - ts_median(low, 60), ts_median(high, 60) - ts_median(low, 60)) | -0.122 | 5.246 | 0.003662 | -0.3809 | -0.001753 | optimize |
| s500r-c7-r001 | -1 * ts_zscore(safe_div(volume * close, cap), 126) | -0.135 | 9.744 | 4.69e-04 | 0.4077 | -0.3932 | abandon |
| s500-c4-r002 | -ts_zscore(safe_div(ts_mean(volume, 5), ts_mean(volume, 60)), 60) | -0.1354 | 12.02 | 2.96e-04 | -0.01462 | 0.3 | abandon |
| s500-c6-r001 | ts_returns(close, 10) * safe_div(ts_mean(volume, 5), ts_mean(volume, 60)) | -0.1403 | 8.699 | -0.002768 | -0.3533 | 0.4135 | abandon |
| s500-c6-r005 | -(ts_zscore(volume, 63) * ts_mean(safe_div(high - low, close), 21)) | -0.1468 | 124.9 | -0.007679 | -0.1927 | -0.7318 | abandon |
| s500-c2-r001 | -1 * ts_zscore(ts_mean(volume, 5) * (1 + abs(ts_returns(close, 1, 1))), 60) | -0.1584 | 11.58 | 8.33e-04 | -0.114 | 0.2619 | abandon |
| s500r-c2-r001 | ts_returns(cap, 21) | -0.1756 | 11.72 | -0.001892 | 0.002794 | 0.2216 | abandon |
| s500-c2-r004 | safe_div(ts_mean(ts_returns(close, 1) * safe_div(volume, ts_mean(volume, 63)), 63), ts_std_dev(ts_returns(close, 1), 63)) | -0.1774 | 3.98 | 0.001733 | -0.3141 | -0.1749 | abandon |
| s500-c2-r001 | -1 * ts_zscore(safe_div(ts_mean(volume, 3), close), 60) | -0.1933 | 12.02 | 9.21e-04 | 0.1009 | -0.1182 | optimize |
| s500-c5-r004 | safe_div(close - ts_min(close, 60), ts_max(close, 60) - ts_min(close, 60)) | -0.2045 | 7.337 | 0.005285 | -0.2052 | -0.1315 | abandon |
| s500-c6-r003 | -1 * ts_zscore(safe_div(volume, ts_mean(volume, 20)), 60) | -0.2082 | 108.2 | -0.004428 | -1.159 | -1.308 | abandon |
| s500-c2-r004 | ts_ir(ts_returns(close, 1) * safe_div(volume, ts_mean(volume, 63)), 63) | -0.2155 | 3.851 | 0.002871 | -0.1044 | -0.2791 | abandon |
| s500-c7-r004 | -1 * ts_sum(safe_div(open / close - 1, ts_std_dev(open / close - 1, 21)), 5) | -0.2164 | 11.38 | -0.001858 | 0.02046 | 0.1446 | abandon |
| s500-c1-r003 | 0 - ts_zscore(volume, 63) | -0.227 | 12.57 | -3.56e-04 | 0.5165 | -0.1949 | abandon |
| s500-c2-r004 | 0 - ts_zscore(volume, 60) * (1 + abs(ts_returns(close, 1))) | -0.227 | 12.88 | -2.55e-04 | 0.543 | -0.2699 | optimize |
| s500-c7-r003 | safe_div(safe_div(ts_mean(close, 20), ts_mean(close, 200)) - 1, ts_std_dev(ts_returns(close, 1), 60)) * ts_zscore(volume, 60) | -0.2271 | 118.8 | -0.002461 | 1.215 | 0.6134 | abandon |
| s500r-c1-r001 | ts_returns(close, 60) - 5 * ts_zscore(safe_div(ts_mean(volume, 20), ts_mean(volume, 120)), 120) | -0.2481 | 6.145 | -8.38e-04 | 0.04369 | -0.6359 | optimize |
| s500-c3-r001 | safe_div(ts_mean(volume, 5), ts_mean(volume, 250)) * (safe_div(close, ts_mean(close, 5)) - 1) | -0.2712 | 12.6 | -0.005631 | -0.1998 | 0.2696 | abandon |
| s500-c2-r003 | -safe_div(safe_div(open, ts_mean(close, 1)) - 1, 1 + ts_std_dev(safe_div(open, ts_mean(close, 1)), 20)) | -0.2774 | 24.67 | -0.007786 | -0.01911 | 0.2784 | abandon |
| s500-c2-r003 | -safe_div(safe_div(open, close) - 1, 1 + ts_std_dev(safe_div(open, close) - 1, 20)) | -0.2774 | 24.67 | -0.007786 | -0.01911 | 0.2784 | abandon |
| s500-c2-r003 | -safe_div(open / close - 1, 1 + ts_std_dev(open / close - 1, 20)) | -0.2774 | 24.67 | -0.007786 | -0.01911 | 0.2784 | abandon |
| s500r-c4-r001 | ts_returns(close, 5) * (1 + ts_zscore(volume, 20)) | -0.2791 | 10.97 | -0.005078 | -0.2552 | -5.61e-04 | abandon |
| s500r-c2-r001 | -1 * ts_zscore(safe_div(ts_mean(volume, 5), ts_mean(volume, 60)) - 1, 126) | -0.2922 | 10.93 | -2.45e-04 | 0.04175 | 0.3353 | optimize |
| s500-c2-r003 | -ts_zscore(safe_div(volume, ts_median(volume, 63)), 63) * safe_div(1, 1 + abs(ts_returns(close, 1))) | -0.3026 | 122.7 | -0.005716 | -0.6703 | -1.245 | abandon |
| s500-c6-r001 | safe_div(ts_returns(close, 20), ts_std_dev(ts_returns(close, 1), 20)) | -0.3087 | 7.041 | 7.36e-04 | -0.3238 | 0.04397 | abandon |
| s500r-c2-r001 | -1 * ts_zscore(volume, 21) | -0.3151 | 110.3 | -0.0045 | -0.9309 | -1.176 | abandon |
| s500-c4-r001 | -1 * (ts_zscore(volume, 21) + ts_zscore(safe_div(close * volume, close), 21)) | -0.3151 | 110.3 | -0.0045 | -0.9309 | -1.176 | abandon |
| s500-c4-r005 | safe_div(ts_mean(ts_returns(close, 1), 20), ts_std_dev(ts_returns(close, 1), 20)) | -0.3175 | 7.044 | 6.33e-04 | -0.3156 | 0.02451 | abandon |
| s500-c6-r001 | ts_zscore(ts_returns(close, 200), 252) | -0.3471 | 2.832 | 0.003671 | -0.1233 | 0.2789 | abandon |
| s500r-c2-r001 | ts_zscore(safe_div(cap, ts_mean(cap, 63)) - 1, 126) | -0.3777 | 5.862 | -0.004029 | -0.3967 | -0.7852 | abandon |
| s500-c6-r001 | safe_div(ts_returns(close, 10), ts_std_dev(ts_returns(close, 1), 20)) | -0.4132 | 9.118 | 6.43e-04 | -0.2457 | 0.0456 | abandon |
| s500-c4-r001 | -1 * ts_zscore(volume, 10) * (1 + ts_returns(close, 1)) | -0.4209 | 34.22 | -0.002272 | 0.2569 | -0.2183 | abandon |
| s500-c6-r004 | -1 * (ts_zscore(volume, 20) - ts_zscore(close, 20)) * ts_ir(safe_div(cap, ts_mean(cap, 20)), 20) | -0.4382 | 10.15 | 0.003348 | -0.3971 | -0.2672 | abandon |

## Figures

| rank | factor | hypothesis | run | IS | OOS | holdout | decision | figure |
|---|---|---|---|---|---|---|---|---|
| 1 | `H01-F01` | 短期超买的日内收盘位置向均值回归 | `s500-c6-r001` | 2.621 | 0.365 | 0.259 | optimize | `figures/rank001_s500-c6-r001_H01-F01.png` |
| 2 | `H01-F03` | 短期超买的日内收盘位置向均值回归 | `s500-c6-r001` | 2.594 | 1.097 | 0.591 | optimize | `figures/rank002_s500-c6-r001_H01-F03.png` |
| 3 | `H05-F02` | Close-location-within-range as a pressure-reversal signal | `s500-c3-r001` | 2.164 | -0.031 | 0.088 | optimize | `figures/rank003_s500-c3-r001_H05-F02.png` |
| 4 | `H01-F02` | 收盘价在全天区间中的位置作为临时冲击代理（日内区间位置反转） | `s500-c6-r002` | 2.154 | -0.027 | 0.126 | optimize | `figures/rank004_s500-c6-r002_H01-F02.png` |
| 5 | `H02-F01` | 日内收盘位置偏低的股票在未来数日存在折价修复（收盘位置反转） | `s500-c2-r001` | 2.059 | 0.127 | 0.054 | optimize | `figures/rank005_s500-c2-r001_H02-F01.png` |
| 6 | `H01-F02` | 短期超买的日内收盘位置向均值回归 | `s500-c6-r001` | 2.059 | 0.127 | 0.054 | optimize | `figures/rank006_s500-c6-r001_H01-F02.png` |
| 7 | `H05-F01` | Close-location-within-range as a pressure-reversal signal | `s500-c3-r001` | 2.059 | 0.127 | 0.054 | optimize | `figures/rank007_s500-c3-r001_H05-F01.png` |
| 8 | `H01-F01` | 收盘价在全天区间中的位置作为临时冲击代理（日内区间位置反转） | `s500-c6-r002` | 2.059 | 0.127 | 0.054 | optimize | `figures/rank008_s500-c6-r002_H01-F01.png` |
| 9 | `H03-F01` | 收盘位置漂移：连续收在日内区间上沿的标的存在短期过度反应回撤 | `s500-c6-r005` | 1.683 | 0.121 | -0.450 | accept | `figures/rank009_s500-c6-r005_H03-F01.png` |
| 10 | `H02-F02` | 日内收盘位置偏低的股票在未来数日存在折价修复（收盘位置反转） | `s500-c2-r001` | 1.683 | 0.121 | -0.450 | optimize | `figures/rank010_s500-c2-r001_H02-F02.png` |
| 11 | `H03-F02` | 收盘位置漂移：连续收在日内区间上沿的标的存在短期过度反应回撤 | `s500-c6-r005` | 1.683 | 0.121 | -0.450 | accept | `figures/rank011_s500-c6-r005_H03-F02.png` |
| 12 | `H01-F02` | 1日收益反转在低换手证券上更强（换手条件化的短期反转） | `s500-c7-r002` | 1.494 | 0.715 | 0.585 | abandon | `figures/rank012_s500-c7-r002_H01-F02.png` |
| 13 | `H01-F03` | 1日收益反转在低换手证券上更强（换手条件化的短期反转） | `s500-c7-r002` | 1.494 | 0.715 | 0.585 | abandon | `figures/rank013_s500-c7-r002_H01-F03.png` |
| 14 | `H03-F03` | Low-price effect within the S&P 100 panel: lower share price predicts  | `s500-c5-r004` | 1.378 | 0.940 | 0.518 | optimize | `figures/rank014_s500-c5-r004_H03-F03.png` |
| 15 | `H03-F01` | Low-price effect within the S&P 100 panel: lower share price predicts  | `s500-c5-r004` | 1.378 | 0.940 | 0.518 | optimize | `figures/rank015_s500-c5-r004_H03-F01.png` |
| 16 | `H01-F02` | 短期区间位置反转：收盘价在近期高低区间中的相对位置过高后回吐 | `s500-c4-r002` | 1.371 | 0.162 | 0.491 | abandon | `figures/rank016_s500-c4-r002_H01-F02.png` |
| 17 | `H04-F01` | 日内收盘位置：持续收在当日高位后短期回报偏弱 | `s500-c1-r004` | 1.359 | 0.115 | -0.679 | accept | `figures/rank017_s500-c1-r004_H04-F01.png` |
| 18 | `H01-F01` | Short-horizon reversal conditioned on volume surge (overreaction corre | `s500-c3-r001` | 1.344 | 0.208 | 0.709 | optimize | `figures/rank018_s500-c3-r001_H01-F01.png` |
| 19 | `H02-F02` | Short-horizon cross-sectional reversal in adjusted close over 5-10 day | `s500-c7-r003` | 1.344 | 0.817 | 0.463 | optimize | `figures/rank019_s500-c7-r003_H02-F02.png` |
| 20 | `H01-F01` | 短期区间位置反转：收盘价在近期高低区间中的相对位置过高后回吐 | `s500-c4-r002` | 1.314 | 0.090 | 0.455 | abandon | `figures/rank020_s500-c4-r002_H01-F01.png` |
| 21 | `H05-F02` | 指数区间位置的短周期均值回归：SPY 收盘位于近期区间的上沿时，未来数日先抑后扬 | `s500-c4-r004` | 1.314 | 0.090 | 0.455 | abandon | `figures/rank021_s500-c4-r004_H05-F02.png` |
| 22 | `H02-F03` | 换手激增叠加价格上涨：注意力驱动的散户买压衰减后回落 | `s500-c1-r002` | 1.285 | 0.277 | 0.745 | abandon | `figures/rank022_s500-c1-r002_H02-F03.png` |
| 23 | `H02-F02` | 短期成交量冲击确认的价格反转 | `s500r-c7-r001` | 1.282 | 0.065 | 0.771 | optimize | `figures/rank023_s500r-c7-r001_H02-F02.png` |
| 24 | `H02-F01` | 放量下的短期反转：高成交量日的价格压力随后回补 | `s500-c1-r001` | 1.277 | 0.257 | 0.744 | optimize | `figures/rank024_s500-c1-r001_H02-F01.png` |
| 25 | `H01-F02` | Abnormal-volume price pressure: short-horizon reversal after high-volu | `s500r-c5-r001` | 1.277 | 0.257 | 0.744 | optimize | `figures/rank025_s500r-c5-r001_H01-F02.png` |
| 26 | `H05-F01` | Size-conditioned short-term reversal: weaker reversal among the larges | `s500r-c1-r001` | 1.277 | 0.257 | 0.744 | optimize | `figures/rank026_s500r-c1-r001_H05-F01.png` |
| 27 | `H02-F03` | 放量下的短期反转：高成交量日的价格压力随后回补 | `s500-c1-r001` | 1.277 | 0.257 | 0.744 | abandon | `figures/rank027_s500-c1-r001_H02-F03.png` |
| 28 | `H02-F01` | 换手激增叠加价格上涨：注意力驱动的散户买压衰减后回落 | `s500-c1-r002` | 1.277 | 0.257 | 0.744 | optimize | `figures/rank028_s500-c1-r002_H02-F01.png` |
| 29 | `H04-F02` | 流动性冲击强度：波动标准化收益 × 相对成交额放大的短期反转 | `s500-c7-r004` | 1.274 | 0.267 | 0.744 | abandon | `figures/rank029_s500-c7-r004_H04-F02.png` |
| 30 | `H02-F01` | 相对成交量的异常放量后短期反转（交投拥挤度抬升预示未来收益回落） | `s500-c3-r002` | 1.274 | 0.267 | 0.744 | abandon | `figures/rank030_s500-c3-r002_H02-F01.png` |
| 31 | `H04-F03` | 流动性冲击强度：波动标准化收益 × 相对成交额放大的短期反转 | `s500-c7-r004` | 1.274 | 0.267 | 0.744 | abandon | `figures/rank031_s500-c7-r004_H04-F03.png` |
| 32 | `H02-F01` | 短期反转：最近数个交易日累计收益对下一周横截面收益的反转 | `s500-c5-r003` | 1.272 | 0.085 | 0.801 | abandon | `figures/rank032_s500-c5-r003_H02-F01.png` |
| 33 | `H01-F01` | 短期价格反转：5日累计收益的横截面负向预测 | `s500-c3-r004` | 1.272 | 0.085 | 0.801 | abandon | `figures/rank033_s500-c3-r004_H01-F01.png` |
| 34 | `H02-F03` | Volatility-regime-conditional continuation: range contraction followed | `s500r-c5-r001` | 1.271 | 0.508 | -0.236 | abandon | `figures/rank034_s500r-c5-r001_H02-F03.png` |
| 35 | `H03-F01` | Overnight-to-intraday gap continuation in SPY over the following week | `s500r-c2-r001` | 1.267 | 0.154 | -0.416 | abandon | `figures/rank035_s500r-c2-r001_H03-F01.png` |
| 36 | `H02-F02` | 换手激增叠加价格上涨：注意力驱动的散户买压衰减后回落 | `s500-c1-r002` | 1.261 | 0.063 | 0.789 | abandon | `figures/rank036_s500-c1-r002_H02-F02.png` |
| 37 | `H02-F01` | Range-compression breakout: multi-week high-low range scaled by its ow | `s500-c5-r004` | 1.258 | 0.799 | 0.633 | optimize | `figures/rank037_s500-c5-r004_H02-F01.png` |
| 38 | `H02-F01` | 最近数个交易日收益的短期过度反应回摆 | `s500-c2-r004` | 1.254 | 0.077 | 0.773 | abandon | `figures/rank038_s500-c2-r004_H02-F01.png` |
| 39 | `H01-F01` | Short-horizon price reversal: 5-day return extremes mean-revert while  | `s500-c7-r001` | 1.254 | 0.077 | 0.773 | optimize | `figures/rank039_s500-c7-r001_H01-F01.png` |
| 40 | `H02-F03` | 短期反转：最近数个交易日累计收益对下一周横截面收益的反转 | `s500-c5-r003` | 1.254 | 0.077 | 0.773 | abandon | `figures/rank040_s500-c5-r003_H02-F03.png` |
| 41 | `H02-F01` | Short-horizon reversal: recent one-week winner underperforms next peri | `s500-c5-r002` | 1.254 | 0.077 | 0.773 | optimize | `figures/rank041_s500-c5-r002_H02-F01.png` |
| 42 | `H01-F01` | 横截面短期反转：近期相对强势股在未来数日相对回吐 | `s500-c6-r004` | 1.254 | 0.077 | 0.773 | optimize | `figures/rank042_s500-c6-r004_H01-F01.png` |
| 43 | `H01-F01` | Cross-sectional short-horizon reversal within the S&P 500 constituent  | `s500r-c6-r001` | 1.254 | 0.077 | 0.773 | abandon | `figures/rank043_s500r-c6-r001_H01-F01.png` |
| 44 | `H02-F01` | Short-horizon cross-sectional reversal in adjusted close over 5-10 day | `s500-c7-r003` | 1.254 | 0.077 | 0.773 | optimize | `figures/rank044_s500-c7-r003_H02-F01.png` |
| 45 | `H02-F02` | 短期反转：最近数个交易日累计收益对下一周横截面收益的反转 | `s500-c5-r003` | 1.254 | 0.077 | 0.774 | abandon | `figures/rank045_s500-c5-r003_H02-F02.png` |
| 46 | `H01-F02` | Short-horizon reversal of crude close-to-close returns after volume-sh | `s500r-c4-r001` | 1.247 | 0.086 | 0.761 | optimize | `figures/rank046_s500r-c4-r001_H01-F02.png` |
| 47 | `H01-F03` | Short-horizon reversal of crude close-to-close returns after volume-sh | `s500r-c4-r001` | 1.242 | 0.094 | 0.755 | optimize | `figures/rank047_s500r-c4-r001_H01-F03.png` |
| 48 | `H01-F03` | Short-horizon price reversal: 5-day return extremes mean-revert while  | `s500-c7-r001` | 1.241 | 0.084 | 0.753 | optimize | `figures/rank048_s500-c7-r001_H01-F03.png` |
| 49 | `H01-F01` | 1日收益反转在低换手证券上更强（换手条件化的短期反转） | `s500-c7-r002` | 1.205 | 0.911 | 0.363 | abandon | `figures/rank049_s500-c7-r002_H01-F01.png` |
| 50 | `H05-F01` | 指数区间位置的短周期均值回归：SPY 收盘位于近期区间的上沿时，未来数日先抑后扬 | `s500-c4-r004` | 1.198 | 0.176 | 0.433 | optimize | `figures/rank050_s500-c4-r004_H05-F01.png` |
| 51 | `H03-F01` | Overnight-vs-intraday return divergence as informed-flow signature | `s500r-c5-r001` | 1.186 | 1.286 | 1.314 | abandon | `figures/rank051_s500r-c5-r001_H03-F01.png` |
| 52 | `H03-F02` | Overnight-to-intraday gap continuation in SPY over the following week | `s500r-c2-r001` | 1.166 | 0.163 | 0.383 | abandon | `figures/rank052_s500r-c2-r001_H03-F02.png` |
| 53 | `H03-F01` | Overnight gap pressure: large open-to-prior-close gaps partially retra | `s500-c5-r002` | 1.140 | 0.610 | 0.928 | abandon | `figures/rank053_s500-c5-r002_H03-F01.png` |
| 54 | `H02-F02` | 横截面波动率异象：高特质波动率小盘股的长期收益落后 | `s500-c3-r005` | 1.131 | 0.531 | 0.303 | accept | `figures/rank054_s500-c3-r005_H02-F02.png` |
| 55 | `H01-F02` | Short-horizon price reversal: 5-day return extremes mean-revert while  | `s500-c7-r001` | 1.111 | -0.043 | 0.952 | optimize | `figures/rank055_s500-c7-r001_H01-F02.png` |
| 56 | `H01-F02` | 成交额调整的短期反转：高成交额冲击后的价格部分回吐 | `s500-c2-r002` | 1.103 | 0.036 | 0.929 | abandon | `figures/rank056_s500-c2-r002_H01-F02.png` |
| 57 | `H01-F03` | 成交额调整的短期反转：高成交额冲击后的价格部分回吐 | `s500-c2-r002` | 1.098 | 0.067 | 0.931 | abandon | `figures/rank057_s500-c2-r002_H01-F03.png` |
| 58 | `H01-F02` | 短期反转：相对自身近期轨迹的超常上涨在接下来数周内部分回吐 | `s500-c1-r004` | 1.097 | 0.109 | 0.278 | abandon | `figures/rank058_s500-c1-r004_H01-F02.png` |
| 59 | `H01-F02` | 横截面短期反转：近期相对强势股在未来数日相对回吐 | `s500-c6-r004` | 1.089 | 0.110 | 0.817 | optimize | `figures/rank059_s500-c6-r004_H01-F02.png` |
| 60 | `H06-F02` | 成交量-价格分歧：成交量抬升但指数价格涨幅落后时，未来数日偏弱 | `s500-c4-r004` | 1.083 | 0.191 | 0.548 | accept | `figures/rank060_s500-c4-r004_H06-F02.png` |