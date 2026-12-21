# Market Pulse research report

Generated 2026-12-21T16:26:45.409800+00:00 UTC

Each index uses its latest available completed session. Dates may differ. Returns exclude dividends and currency conversion.

| Market | Date | Close | 20-day return | Year to date | K / D | RSI | Annualized volatility |
|---|---|---:|---:|---:|---:|---:|---:|
| S&P/TSX Composite | 2026-12-18 | 34,779.30 | +4.79% | +9.67% | 32.6 / 32.4 | 47.6 | 15.8% |
| S&P 500 | 2026-12-18 | 7,301.33 | +1.75% | +6.66% | 55.9 / 37.7 | 52.0 | 30.0% |
| Taiwan Weighted Index | 2026-12-18 | 38,437.38 | +6.67% | +32.71% | 45.7 / 31.1 | 45.2 | 54.3% |
| Nasdaq Composite | 2026-12-18 | 24,888.18 | +4.23% | +7.08% | 63.7 / 43.4 | 55.7 | 40.6% |

## Trends and forecasts

Forecasts cover 5 or 20 local trading days from each market’s date. Refresh stale data before interpreting a forecast. The 80% band uses the 10th and 90th percentiles of past out-of-sample errors. Future coverage can vary.

### S&P/TSX Composite

Below both moving averages. Distance from the 200-day average is -0.39%. Drawdown from the highest close is -5.89%. K is above D. The MACD histogram is zero or negative.
- 5 trading days. Forecast return +0.34%, with an 80% empirical band of -1.67% to +2.45%. Across 349 non-overlapping out-of-sample forecasts, MAE was 1.47% (no change 1.49%, historical mean 1.48%). Directional accuracy was 53.6% (always up 60.5%). MAE beats both benchmarks.
- 20 trading days. Forecast return +1.25%, with an 80% empirical band of -3.33% to +5.82%. Across 87 non-overlapping out-of-sample forecasts, MAE was 3.38% (no change 3.38%, historical mean 3.25%). Directional accuracy was 47.1% (always up 70.1%). MAE does not beat both benchmarks.

### S&P 500

Mixed short- and long-term trends. Distance from the 200-day average is -1.06%. Drawdown from the highest close is -6.62%. K is above D. The MACD histogram is positive.
- 5 trading days. Forecast return +0.30%, with an 80% empirical band of -2.86% to +3.01%. Across 350 non-overlapping out-of-sample forecasts, MAE was 1.86% (no change 1.84%, historical mean 1.81%). Directional accuracy was 54.3% (always up 60.6%). MAE does not beat both benchmarks.
- 20 trading days. Forecast return +1.88%, with an 80% empirical band of -4.14% to +6.39%. Across 87 non-overlapping out-of-sample forecasts, MAE was 3.69% (no change 3.95%, historical mean 3.73%). Directional accuracy was 63.2% (always up 65.5%). MAE beats both benchmarks.

### Taiwan Weighted Index

Below both moving averages. Distance from the 200-day average is -8.81%. Drawdown from the highest close is -22.85%. K is above D. The MACD histogram is positive.
- 5 trading days. Forecast return +1.10%, with an 80% empirical band of -2.30% to +4.45%. Across 338 non-overlapping out-of-sample forecasts, MAE was 2.25% (no change 2.28%, historical mean 2.25%). Directional accuracy was 58.0% (always up 60.1%). MAE beats both benchmarks.
- 20 trading days. Forecast return +5.80%, with an 80% empirical band of -1.17% to +13.18%. Across 84 non-overlapping out-of-sample forecasts, MAE was 4.40% (no change 4.56%, historical mean 4.33%). Directional accuracy was 64.3% (always up 65.5%). MAE does not beat both benchmarks.

### Nasdaq Composite

Mixed short- and long-term trends. Distance from the 200-day average is -1.52%. Drawdown from the highest close is -9.82%. K is above D. The MACD histogram is positive.
- 5 trading days. Forecast return +0.28%, with an 80% empirical band of -3.92% to +3.46%. Across 350 non-overlapping out-of-sample forecasts, MAE was 2.37% (no change 2.37%, historical mean 2.34%). Directional accuracy was 56.0% (always up 57.7%). MAE does not beat both benchmarks.
- 20 trading days. Forecast return +2.44%, with an 80% empirical band of -6.99% to +8.28%. Across 87 non-overlapping out-of-sample forecasts, MAE was 5.09% (no change 5.24%, historical mean 5.02%). Directional accuracy was 60.9% (always up 62.1%). MAE does not beat both benchmarks.

## Rates, VIX and exchange rates

All eight models share training observations, forecast dates and target dates. Each fit uses training data alone for scaling, PCA and ridge regression. Positive improvement means lower MAE than the technical model. The dashboard keeps the original technical forecast regardless of the test ranking.

| Market / horizon | Model | Forecasts | MAE | Improvement | 95% CI for MAE difference (pp) | Directional accuracy |
|---|---|---:|---:|---:|---:|---:|
| Canada 5 days | Technical (matched sample) | 349 | 1.475% | +0.00% | — | 53.6% |
| Canada 5 days | Technical + Rates | 349 | 1.540% | -4.47% | [-0.131, -0.008] | 50.4% |
| Canada 5 days | Technical + VIX | 349 | 1.492% | -1.19% | [-0.054, +0.010] | 53.9% |
| Canada 5 days | Technical + FX | 349 | 1.513% | -2.60% | [-0.108, +0.007] | 54.7% |
| Canada 5 days | Technical + Rates + VIX | 349 | 1.549% | -5.03% | [-0.138, -0.017] | 54.2% |
| Canada 5 days | Technical + Rates + FX | 349 | 1.541% | -4.47% | [-0.135, -0.002] | 56.4% |
| Canada 5 days | Technical + VIX + FX | 349 | 1.512% | -2.57% | [-0.082, +0.000] | 52.7% |
| Canada 5 days | Technical + All | 349 | 1.546% | -4.86% | [-0.139, -0.009] | 54.2% |
| Canada 20 days | Technical (matched sample) | 87 | 3.383% | +0.00% | — | 47.1% |
| Canada 20 days | Technical + Rates | 87 | 3.366% | +0.48% | [-0.429, +0.450] | 50.6% |
| Canada 20 days | Technical + VIX | 87 | 3.445% | -1.83% | [-0.373, +0.155] | 56.3% |
| Canada 20 days | Technical + FX | 87 | 3.438% | -1.64% | [-0.147, +0.026] | 47.1% |
| Canada 20 days | Technical + Rates + VIX | 87 | 3.392% | -0.27% | [-0.416, +0.403] | 49.4% |
| Canada 20 days | Technical + Rates + FX | 87 | 3.513% | -3.84% | [-0.629, +0.360] | 47.1% |
| Canada 20 days | Technical + VIX + FX | 87 | 3.443% | -1.80% | [-0.340, +0.150] | 51.7% |
| Canada 20 days | Technical + All | 87 | 3.500% | -3.46% | [-0.622, +0.396] | 49.4% |
| US 5 days | Technical (matched sample) | 350 | 1.862% | +0.00% | — | 54.3% |
| US 5 days | Technical + Rates | 350 | 1.866% | -0.20% | [-0.054, +0.046] | 53.7% |
| US 5 days | Technical + VIX | 350 | 1.852% | +0.53% | [-0.016, +0.050] | 52.0% |
| US 5 days | Technical + FX | 350 | 1.864% | -0.10% | [-0.023, +0.022] | 53.1% |
| US 5 days | Technical + Rates + VIX | 350 | 1.881% | -1.03% | [-0.070, +0.030] | 53.4% |
| US 5 days | Technical + Rates + FX | 350 | 1.861% | +0.07% | [-0.048, +0.051] | 53.7% |
| US 5 days | Technical + VIX + FX | 350 | 1.855% | +0.36% | [-0.032, +0.058] | 51.4% |
| US 5 days | Technical + All | 350 | 1.880% | -0.97% | [-0.070, +0.032] | 51.7% |
| US 20 days | Technical (matched sample) | 87 | 3.690% | +0.00% | — | 63.2% |
| US 20 days | Technical + Rates | 87 | 3.718% | -0.75% | [-0.381, +0.320] | 63.2% |
| US 20 days | Technical + VIX | 87 | 3.767% | -2.09% | [-0.324, +0.074] | 62.1% |
| US 20 days | Technical + FX | 87 | 3.737% | -1.26% | [-0.168, +0.068] | 60.9% |
| US 20 days | Technical + Rates + VIX | 87 | 3.785% | -2.57% | [-0.446, +0.248] | 60.9% |
| US 20 days | Technical + Rates + FX | 87 | 3.712% | -0.61% | [-0.386, +0.319] | 63.2% |
| US 20 days | Technical + VIX + FX | 87 | 3.798% | -2.94% | [-0.366, +0.080] | 56.3% |
| US 20 days | Technical + All | 87 | 3.792% | -2.75% | [-0.463, +0.242] | 57.5% |
| Taiwan 5 days | Technical (matched sample) | 338 | 2.245% | +0.00% | — | 58.0% |
| Taiwan 5 days | Technical + Rates | 338 | 2.303% | -2.55% | [-0.105, -0.010] | 53.8% |
| Taiwan 5 days | Technical + VIX | 338 | 2.259% | -0.59% | [-0.036, +0.007] | 57.7% |
| Taiwan 5 days | Technical + FX | 338 | 2.247% | -0.08% | [-0.025, +0.021] | 58.9% |
| Taiwan 5 days | Technical + Rates + VIX | 338 | 2.303% | -2.57% | [-0.111, -0.008] | 54.4% |
| Taiwan 5 days | Technical + Rates + FX | 338 | 2.283% | -1.69% | [-0.088, +0.009] | 54.7% |
| Taiwan 5 days | Technical + VIX + FX | 338 | 2.253% | -0.33% | [-0.039, +0.022] | 60.1% |
| Taiwan 5 days | Technical + All | 338 | 2.296% | -2.27% | [-0.103, -0.002] | 54.7% |
| Taiwan 20 days | Technical (matched sample) | 84 | 4.401% | +0.00% | — | 64.3% |
| Taiwan 20 days | Technical + Rates | 84 | 4.623% | -5.05% | [-0.807, +0.382] | 61.9% |
| Taiwan 20 days | Technical + VIX | 84 | 4.391% | +0.22% | [-0.057, +0.070] | 63.1% |
| Taiwan 20 days | Technical + FX | 84 | 4.416% | -0.34% | [-0.113, +0.088] | 60.7% |
| Taiwan 20 days | Technical + Rates + VIX | 84 | 4.630% | -5.21% | [-0.841, +0.399] | 61.9% |
| Taiwan 20 days | Technical + Rates + FX | 84 | 4.496% | -2.15% | [-0.624, +0.441] | 63.1% |
| Taiwan 20 days | Technical + VIX + FX | 84 | 4.415% | -0.31% | [-0.144, +0.116] | 61.9% |
| Taiwan 20 days | Technical + All | 84 | 4.560% | -3.60% | [-0.686, +0.371] | 61.9% |
| US comparison 5 days | Technical (matched sample) | 350 | 2.373% | +0.00% | — | 56.0% |
| US comparison 5 days | Technical + Rates | 350 | 2.381% | -0.32% | [-0.071, +0.059] | 54.9% |
| US comparison 5 days | Technical + VIX | 350 | 2.399% | -1.08% | [-0.079, +0.007] | 54.0% |
| US comparison 5 days | Technical + FX | 350 | 2.397% | -1.00% | [-0.066, +0.007] | 56.3% |
| US comparison 5 days | Technical + Rates + VIX | 350 | 2.391% | -0.76% | [-0.091, +0.055] | 56.3% |
| US comparison 5 days | Technical + Rates + FX | 350 | 2.377% | -0.15% | [-0.062, +0.058] | 53.7% |
| US comparison 5 days | Technical + VIX + FX | 350 | 2.408% | -1.44% | [-0.084, +0.004] | 53.7% |
| US comparison 5 days | Technical + All | 350 | 2.376% | -0.13% | [-0.067, +0.064] | 54.9% |
| US comparison 20 days | Technical (matched sample) | 87 | 5.092% | +0.00% | — | 60.9% |
| US comparison 20 days | Technical + Rates | 87 | 5.122% | -0.59% | [-0.356, +0.339] | 59.8% |
| US comparison 20 days | Technical + VIX | 87 | 5.116% | -0.46% | [-0.237, +0.103] | 60.9% |
| US comparison 20 days | Technical + FX | 87 | 5.079% | +0.27% | [-0.201, +0.225] | 52.9% |
| US comparison 20 days | Technical + Rates + VIX | 87 | 5.098% | -0.12% | [-0.363, +0.377] | 58.6% |
| US comparison 20 days | Technical + Rates + FX | 87 | 5.095% | -0.06% | [-0.338, +0.354] | 57.5% |
| US comparison 20 days | Technical + VIX + FX | 87 | 5.165% | -1.42% | [-0.368, +0.168] | 54.0% |
| US comparison 20 days | Technical + All | 87 | 5.096% | -0.08% | [-0.343, +0.359] | 58.6% |

The paired circular block bootstrap uses blocks of five forecasts and 4,000 resamples (seed 42). The difference is baseline absolute error minus model absolute error. An interval crossing zero gives no clear evidence of improvement. The Holm adjustment covers 42 overall tests across three markets, two horizons and seven additional models. Annual and regime intervals are unadjusted diagnostics. Some 20-day and bear market groups are small. The JSON file contains time splits, predictions, training date hashes and source dates.

### Macroeconomic data and timing

A fixed snapshot of Leo-CZ/fed-rates-dashboard supplies historical rates. FRED provides updates, with US Treasury yields as a fallback. Series include 2-, 10- and 30-year nominal yields, 10- and 30-year real yields and 10-year breakeven inflation. The fallback computes breakeven inflation as the nominal yield minus the real yield for the same date and maturity. VIX uses Cboe closes. Yahoo CAD=X and TWD=X quote local currency per US dollar. Positive returns indicate a stronger dollar.

The model assumes observations become available at 00:00 UTC two calendar days later. Each local close uses the latest available observation up to ten days old. Actual release times can vary. The analysis uses revised history and cannot reconstruct all data available at the time.

This update used the US Treasury fallback.

- rates as of 2026-12-18 (percent per year; differences in percentage points). The latest value may postdate the model cutoff. See the JSON for dates used.
- vix as of 2026-12-18 (VIX index points (30-day implied volatility, annualized %)). The latest value may postdate the model cutoff. See the JSON for dates used.
- usdcad as of 2026-12-18 (CAD per 1 USD; positive return = USD appreciation). The latest value may postdate the model cutoff. See the JSON for dates used.
- usdtwd as of 2026-12-18 (TWD per 1 USD; positive return = USD appreciation). The latest value may postdate the model cutoff. See the JSON for dates used.

[Historical rates](https://github.com/Leo-CZ/fed-rates-dashboard) · [FRED](https://fred.stlouisfed.org/) · [US Treasury](https://home.treasury.gov/treasury-daily-interest-rate-xml-feed) · [Cboe VIX history](https://www.cboe.com/tradable_products/vix/vix_historical_data) · [ALFRED data vintages](https://alfred.stlouisfed.org/docs/alfred_capturing_data.pdf)


## Stability over time and across market conditions

A close at or above the 200-day average defines a bull market. A lower close defines a bear market. High volatility starts at the 75th percentile of annualized 20-day volatility over the preceding 756 sessions, with a minimum of 252 observations and a one-day lag. Trend and volatility groups overlap. These labels reflect market prices and do not define economic cycles.

The backtest uses fixed forecast dates spaced one horizon apart from early 2020. Training includes only known outcomes.

Passing requires at least 1% lower overall MAE, a positive lower 95% confidence bound and a Holm-adjusted p-value below 0.05. All six groups (bull, bear, high and normal volatility, before 2024 and from 2024 onward) must improve with at least 20 forecasts each. At least two thirds of five or more full years must improve. These are research criteria. Earlier analysis used some recent observations, so this sample cannot serve as a fresh holdout. Failing the screen does not rule out future usefulness.

| Market | Horizon | Test dates / forecasts | Lowest overall MAE | Passed all checks |
|---|---:|---|---|---|
| Canada | 5 days | 2020-01-02 to 2026-12-14 / 349 | Technical (matched sample) | None |
| Canada | 20 days | 2020-01-02 to 2026-12-07 / 87 | Technical + Rates | None |
| US | 5 days | 2020-01-02 to 2026-12-18 / 350 | Technical + VIX | None |
| US | 20 days | 2020-01-02 to 2026-12-04 / 87 | Technical (matched sample) | None |
| Taiwan | 5 days | 2020-01-02 to 2026-12-18 / 338 | Technical (matched sample) | None |
| Taiwan | 20 days | 2020-01-02 to 2026-12-04 / 84 | Technical + VIX | None |

### MAE improvement over the technical model

Positive values indicate lower errors. The bootstrap resamples paired errors and market labels together along the original timeline to preserve the gaps between separate market episodes. Groups under 20 forecasts have point estimates only and cannot pass the stability screen.

| Market / horizon | Model | Overall | Bull | Bear | High volatility | Normal volatility | Years improved | Holm p |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| CA 5 days | Technical + Rates | -4.5% | -1.1% (n=276) | -11.5% (n=73) | -7.2% (n=107) | -2.5% (n=242) | 1/6 | 1.0000 |
| CA 5 days | Technical + VIX | -1.2% | -0.2% (n=276) | -3.2% (n=73) | -3.2% (n=107) | +0.2% (n=242) | 2/6 | 1.0000 |
| CA 5 days | Technical + FX | -2.6% | -0.2% (n=276) | -7.5% (n=73) | -5.1% (n=107) | -0.8% (n=242) | 2/6 | 1.0000 |
| CA 5 days | Technical + Rates + VIX | -5.0% | -1.7% (n=276) | -12.0% (n=73) | -9.3% (n=107) | -2.0% (n=242) | 1/6 | 1.0000 |
| CA 5 days | Technical + Rates + FX | -4.5% | -0.7% (n=276) | -12.2% (n=73) | -8.4% (n=107) | -1.7% (n=242) | 1/6 | 1.0000 |
| CA 5 days | Technical + VIX + FX | -2.6% | -1.1% (n=276) | -5.7% (n=73) | -5.2% (n=107) | -0.7% (n=242) | 1/6 | 1.0000 |
| CA 5 days | Technical + All | -4.9% | -1.4% (n=276) | -12.0% (n=73) | -9.1% (n=107) | -1.8% (n=242) | 1/6 | 1.0000 |
| CA 20 days | Technical + Rates | +0.5% | +1.9% (n=71) | -2.7% (n=16) | -5.2% (n=28) | +5.2% (n=59) | 2/6 | 1.0000 |
| CA 20 days | Technical + VIX | -1.8% | +2.9% (n=71) | -12.7% (n=16) | -6.9% (n=28) | +2.4% (n=59) | 3/6 | 1.0000 |
| CA 20 days | Technical + FX | -1.6% | -2.2% (n=71) | -0.4% (n=16) | -1.0% (n=28) | -2.1% (n=59) | 2/6 | 1.0000 |
| CA 20 days | Technical + Rates + VIX | -0.3% | +0.9% (n=71) | -3.0% (n=16) | -2.8% (n=28) | +1.9% (n=59) | 2/6 | 1.0000 |
| CA 20 days | Technical + Rates + FX | -3.8% | +2.1% (n=71) | -17.4% (n=16) | -13.2% (n=28) | +4.0% (n=59) | 2/6 | 1.0000 |
| CA 20 days | Technical + VIX + FX | -1.8% | +1.5% (n=71) | -9.4% (n=16) | -4.3% (n=28) | +0.3% (n=59) | 3/6 | 1.0000 |
| CA 20 days | Technical + All | -3.5% | +2.1% (n=71) | -16.0% (n=16) | -12.0% (n=28) | +3.7% (n=59) | 2/6 | 1.0000 |
| US 5 days | Technical + Rates | -0.2% | -0.6% (n=276) | +0.6% (n=74) | +1.3% (n=88) | -1.3% (n=262) | 4/6 | 1.0000 |
| US 5 days | Technical + VIX | +0.5% | -0.6% (n=276) | +2.7% (n=74) | +2.4% (n=88) | -0.9% (n=262) | 3/6 | 1.0000 |
| US 5 days | Technical + FX | -0.1% | -0.3% (n=276) | +0.3% (n=74) | +0.5% (n=88) | -0.5% (n=262) | 4/6 | 1.0000 |
| US 5 days | Technical + Rates + VIX | -1.0% | -1.6% (n=276) | +0.1% (n=74) | +1.3% (n=88) | -2.8% (n=262) | 2/6 | 1.0000 |
| US 5 days | Technical + Rates + FX | +0.1% | +0.3% (n=276) | -0.3% (n=74) | +0.9% (n=88) | -0.5% (n=262) | 4/6 | 1.0000 |
| US 5 days | Technical + VIX + FX | +0.4% | -1.1% (n=276) | +3.0% (n=74) | +2.5% (n=88) | -1.2% (n=262) | 3/6 | 1.0000 |
| US 5 days | Technical + All | -1.0% | -1.4% (n=276) | -0.2% (n=74) | +0.8% (n=88) | -2.3% (n=262) | 3/6 | 1.0000 |
| US 20 days | Technical + Rates | -0.8% | +2.3% (n=68) | -7.2% (n=19) | -8.3% (n=22) | +2.3% (n=65) | 3/6 | 1.0000 |
| US 20 days | Technical + VIX | -2.1% | +2.3% (n=68) | -11.2% (n=19) | -10.1% (n=22) | +1.1% (n=65) | 3/6 | 1.0000 |
| US 20 days | Technical + FX | -1.3% | -0.0% (n=68) | -3.8% (n=19) | -0.6% (n=22) | -1.5% (n=65) | 2/6 | 1.0000 |
| US 20 days | Technical + Rates + VIX | -2.6% | -0.8% (n=68) | -6.3% (n=19) | -9.0% (n=22) | +0.0% (n=65) | 2/6 | 1.0000 |
| US 20 days | Technical + Rates + FX | -0.6% | +3.0% (n=68) | -8.3% (n=19) | -7.2% (n=22) | +2.1% (n=65) | 3/6 | 1.0000 |
| US 20 days | Technical + VIX + FX | -2.9% | +1.6% (n=68) | -12.4% (n=19) | -9.6% (n=22) | -0.2% (n=65) | 3/6 | 1.0000 |
| US 20 days | Technical + All | -2.8% | -0.3% (n=68) | -7.8% (n=19) | -9.5% (n=22) | -0.0% (n=65) | 3/6 | 1.0000 |
| TW 5 days | Technical + Rates | -2.5% | -2.6% (n=262) | -2.3% (n=76) | -2.1% (n=134) | -2.9% (n=204) | 2/6 | 1.0000 |
| TW 5 days | Technical + VIX | -0.6% | -0.6% (n=262) | -0.7% (n=76) | -1.2% (n=134) | -0.1% (n=204) | 2/6 | 1.0000 |
| TW 5 days | Technical + FX | -0.1% | +0.1% (n=262) | -0.5% (n=76) | -0.9% (n=134) | +0.6% (n=204) | 2/6 | 1.0000 |
| TW 5 days | Technical + Rates + VIX | -2.6% | -2.6% (n=262) | -2.6% (n=76) | -3.1% (n=134) | -2.1% (n=204) | 2/6 | 1.0000 |
| TW 5 days | Technical + Rates + FX | -1.7% | -0.7% (n=262) | -4.0% (n=76) | -2.6% (n=134) | -0.9% (n=204) | 1/6 | 1.0000 |
| TW 5 days | Technical + VIX + FX | -0.3% | -0.1% (n=262) | -0.9% (n=76) | -1.9% (n=134) | +1.1% (n=204) | 2/6 | 1.0000 |
| TW 5 days | Technical + All | -2.3% | -1.5% (n=262) | -4.2% (n=76) | -3.7% (n=134) | -1.1% (n=204) | 1/6 | 1.0000 |
| TW 20 days | Technical + Rates | -5.0% | -5.7% (n=66) | -3.4% (n=18) | -7.2% (n=33) | -3.3% (n=51) | 2/6 | 1.0000 |
| TW 20 days | Technical + VIX | +0.2% | -0.2% (n=66) | +1.2% (n=18) | +0.9% (n=33) | -0.3% (n=51) | 2/6 | 1.0000 |
| TW 20 days | Technical + FX | -0.3% | -1.4% (n=66) | +2.4% (n=18) | -0.7% (n=33) | -0.1% (n=51) | 1/6 | 1.0000 |
| TW 20 days | Technical + Rates + VIX | -5.2% | -6.0% (n=66) | -3.4% (n=18) | -7.3% (n=33) | -3.5% (n=51) | 2/6 | 1.0000 |
| TW 20 days | Technical + Rates + FX | -2.1% | -3.7% (n=66) | +1.6% (n=18) | -4.1% (n=33) | -0.6% (n=51) | 3/6 | 1.0000 |
| TW 20 days | Technical + VIX + FX | -0.3% | -2.0% (n=66) | +3.8% (n=18) | -0.3% (n=33) | -0.3% (n=51) | 1/6 | 1.0000 |
| TW 20 days | Technical + All | -3.6% | -4.7% (n=66) | -1.0% (n=18) | -5.1% (n=33) | -2.4% (n=51) | 3/6 | 1.0000 |

### Annual comparison

Years refer to forecast start dates. Targets can fall in the following year. Partial years are excluded from win rates. Stability checks exclude years with fewer than eight forecasts. The JSON includes annual and regime intervals, MAE, RMSE and directional accuracy.

#### CA · 5 days

| Model | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 (partial) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Technical + Rates | -13.3% | -2.5% | -8.0% | -3.0% | -2.4% | +6.8% | -1.7% |
| Technical + VIX | -4.5% | -0.4% | +0.0% | -0.1% | -2.9% | +1.1% | +0.4% |
| Technical + FX | -10.0% | +0.3% | -1.7% | -1.7% | +3.2% | -2.4% | +0.1% |
| Technical + Rates + VIX | -12.3% | -4.8% | -9.3% | -1.8% | -6.8% | +5.3% | -0.6% |
| Technical + Rates + FX | -12.5% | -0.8% | -13.5% | -4.3% | -1.1% | +10.6% | -1.5% |
| Technical + VIX + FX | -6.8% | -2.3% | -3.7% | +0.1% | -0.5% | -2.0% | +0.0% |
| Technical + All | -11.4% | -1.9% | -14.4% | -3.4% | -5.1% | +9.8% | -1.2% |

#### CA · 20 days

| Model | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 (partial) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Technical + Rates | -2.5% | +34.4% | -3.5% | -34.5% | -9.9% | +17.7% | -6.4% |
| Technical + VIX | -17.2% | +11.8% | -3.7% | -2.1% | +4.9% | +8.3% | -2.9% |
| Technical + FX | -2.2% | -1.0% | +1.4% | +1.3% | -3.1% | -1.0% | -6.8% |
| Technical + Rates + VIX | -2.9% | +27.2% | -8.2% | -31.6% | -10.6% | +17.8% | -1.3% |
| Technical + Rates + FX | -23.5% | +33.0% | -8.3% | -34.7% | -8.3% | +26.2% | -7.4% |
| Technical + VIX + FX | -15.2% | +0.8% | -0.3% | -0.8% | +6.4% | +10.6% | -5.0% |
| Technical + All | -23.3% | +28.2% | -11.8% | -31.1% | -11.6% | +34.8% | -7.2% |

#### US · 5 days

| Model | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 (partial) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Technical + Rates | -2.7% | +3.7% | +2.9% | -6.5% | +0.7% | +2.3% | -1.3% |
| Technical + VIX | +4.2% | -3.4% | -0.7% | +0.6% | -1.7% | +1.0% | -0.3% |
| Technical + FX | +1.1% | +0.2% | -2.1% | +0.4% | -0.1% | +0.6% | -0.4% |
| Technical + Rates + VIX | -1.7% | -1.8% | +3.2% | -8.2% | -2.5% | +1.7% | -1.8% |
| Technical + Rates + FX | -0.9% | +5.9% | +1.3% | -6.9% | +1.1% | +2.9% | -2.0% |
| Technical + VIX + FX | +4.7% | -1.2% | -2.7% | +0.3% | -1.6% | +1.0% | -0.6% |
| Technical + All | -1.1% | +3.0% | +0.9% | -8.5% | -2.5% | +2.9% | -3.0% |

#### US · 20 days

| Model | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 (partial) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Technical + Rates | -9.7% | +26.5% | -2.3% | -15.6% | +2.5% | +8.2% | -8.2% |
| Technical + VIX | -14.6% | +4.3% | -1.9% | -0.4% | +0.2% | +1.3% | +0.0% |
| Technical + FX | -0.7% | -4.1% | -2.5% | -2.6% | +0.3% | +3.1% | -0.6% |
| Technical + Rates + VIX | -10.2% | +15.9% | -2.3% | -15.6% | -2.0% | +8.3% | -7.5% |
| Technical + Rates + FX | -5.4% | +23.7% | -5.2% | -16.8% | +3.3% | +12.1% | -7.1% |
| Technical + VIX + FX | -12.5% | +0.0% | -4.6% | -1.5% | +0.6% | +2.8% | -0.5% |
| Technical + All | -10.5% | +15.9% | -5.0% | -17.1% | +0.3% | +12.7% | -7.9% |

#### TW · 5 days

| Model | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 (partial) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Technical + Rates | -7.9% | -3.6% | +0.6% | -11.1% | -3.3% | +0.9% | +0.7% |
| Technical + VIX | -2.1% | +0.5% | -0.8% | +1.1% | -2.0% | -0.7% | -0.0% |
| Technical + FX | -1.0% | +3.6% | -2.6% | -0.9% | +0.2% | -0.5% | +0.5% |
| Technical + Rates + VIX | -5.8% | -3.1% | +0.2% | -10.0% | -6.4% | +1.0% | +0.6% |
| Technical + Rates + FX | -4.3% | -0.3% | -3.3% | -8.6% | -0.3% | +0.5% | +0.5% |
| Technical + VIX + FX | +0.5% | +3.9% | -2.9% | -0.8% | -2.4% | -1.5% | +0.4% |
| Technical + All | -3.5% | -0.4% | -3.2% | -10.1% | -3.9% | +0.2% | +0.3% |

#### TW · 20 days

| Model | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 (partial) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Technical + Rates | -11.1% | -28.9% | +17.1% | -32.9% | -9.5% | +8.1% | -4.5% |
| Technical + VIX | +3.4% | -4.3% | -1.0% | -0.7% | -3.4% | +1.1% | +1.8% |
| Technical + FX | +3.9% | -1.1% | -0.9% | -5.2% | -1.2% | -4.0% | +2.1% |
| Technical + Rates + VIX | -7.6% | -35.4% | +16.3% | -31.8% | -16.6% | +11.3% | -4.0% |
| Technical + Rates + FX | +3.0% | -55.8% | +14.5% | -26.2% | -1.5% | +4.8% | -1.8% |
| Technical + VIX + FX | +5.6% | -6.6% | -1.4% | -4.2% | -5.3% | -2.3% | +3.9% |
| Technical + All | +1.3% | -42.5% | +12.4% | -33.1% | -7.9% | +5.9% | -1.9% |

The model uses information available at the forecast date for [time series validation](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.TimeSeriesSplit.html). Market conditions use observed prices because the [NBER dates economic cycles retrospectively](https://www.nber.org/research/business-cycle-dating).

## Principal component analysis

Standardized daily log returns cover 756 shared dates from 2023-09-08 to 2026-12-18. PC1, PC2 and PC3 respectively explain 58.9% / 32.3% / 8.9% of the variance.

| Component | Canada | US | Taiwan |
|---|---:|---:|---:|
| PC1 | +0.688 | +0.695 | +0.207 |
| PC2 | -0.183 | -0.110 | +0.977 |
| PC3 | -0.702 | +0.710 | -0.052 |

Component weights measure relationships between returns. They do not represent stock holdings or imply causation. Taiwan closes before North America, so same-day returns reflect different information. The forecasting models exclude cross-market PCA.

## Methods and limitations

The stochastic oscillator uses recursive smoothing (9, 3, 3) with initial K and D of 50. K above 80 indicates strong momentum. RSI and ATR use 14 periods and Wilder smoothing. Each model standardizes features, retains 90% of variance through PCA and applies ridge regression with alpha = 10. Every training outcome predates the forecast.

Backtests start in 2020 and span at least five years. Forecasts are spaced one horizon apart. The models exclude volume, news, index holdings and trading costs. This report is for research only and does not provide investment advice.

## Sources

- [S&P/TSX Composite · Yahoo Finance](https://finance.yahoo.com/quote/%5EGSPTSE/history/)
- [S&P 500 · Yahoo Finance](https://finance.yahoo.com/quote/%5EGSPC/history/)
- [Taiwan Weighted Index · Yahoo Finance](https://finance.yahoo.com/quote/%5ETWII/history/)
- [Nasdaq Composite · Yahoo Finance](https://finance.yahoo.com/quote/%5EIXIC/history/)
- [S&P/TSX Composite](https://www.spglobal.com/spdji/en/indices/equity/sp-tsx-composite-index/)
- [Taiwan Stock Exchange indices](https://www.twse.com.tw/zh/indices/indices/series.html)
- [Time series splits in scikit-learn](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.TimeSeriesSplit.html)
