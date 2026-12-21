from datetime import datetime, timezone
from pathlib import Path
import json
import numpy as np
import pandas as pd
from plotly.offline import get_plotlyjs
from .config import MARKETS
from .indicators import indicators
from .models import forecast, market_pca
from .macro import align_macro, macro_summary
from .comparison import compare_models
from .evaluation import BACKTEST_START, MIN_BACKTEST_YEARS, POLICY as EVALUATION_POLICY, add_stability_assessment


def clean(value):
    if isinstance(value, dict):
        return {k: clean(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [clean(v) for v in value]
    if isinstance(value, (np.integer,)):
        return int(value)
    if isinstance(value, (float, np.floating)):
        return float(value) if np.isfinite(value) else None
    return value


def analyze(frames, manifest, macros=None):
    result = {"generated_at_utc": datetime.now(timezone.utc).isoformat(), "manifest": manifest, "markets": {}, "pca": market_pca(frames)}
    if macros is not None:
        result["macro"] = macro_summary(macros, manifest)
    columns = ["open", "high", "low", "close", "volume", "sma20", "sma60", "sma200", "k", "d", "j", "rsi", "macd", "macd_signal", "macd_hist", "bb_upper", "bb_lower", "volatility_20", "drawdown"]
    for code, prices in frames.items():
        print(f"Analyzing {code}…", flush=True)
        frame = indicators(prices)
        latest = frame.iloc[-1]
        first_year = frame[frame.index.year < frame.index[-1].year]
        ytd = latest.close / first_year.close.iloc[-1] - 1 if not first_year.empty else None
        age = (pd.Timestamp.now(tz=MARKETS[code]["timezone"]).date() - frame.index[-1].date()).days
        summary = {"date": str(frame.index[-1].date()), "close": latest.close, "day_return": latest.return_1, "month_return": latest.return_20, "ytd": ytd, "k": latest.k, "d": latest.d, "rsi": latest.rsi, "volatility": latest.volatility_20, "drawdown": latest.drawdown, "max_drawdown": frame.drawdown.min(), "sma20_gap": latest.sma20_gap, "sma200_gap": latest.sma200_gap, "macd_hist": latest.macd_hist, "atr_pct": latest.atr_pct, "calendar_age_days": age, "stale": age > 4, "trend": "Above both moving averages" if latest.sma20_gap > 0 and latest.sma200_gap > 0 else ("Below both moving averages" if latest.sma20_gap < 0 and latest.sma200_gap < 0 else "Mixed short- and long-term trends")}
        history = frame.tail(1260)
        result["markets"][code] = {**MARKETS[code], "summary": summary, "forecasts": [forecast(frame, h, backtest_start=BACKTEST_START, minimum_years=MIN_BACKTEST_YEARS) for h in [5, 20]], "history": {"dates": history.index.strftime("%Y-%m-%d").tolist(), **{c: history[c].tolist() for c in columns}}}
        if macros is not None:
            aligned, audit = align_macro(frame.index, code, macros)
            comparisons = [compare_models(frame.join(aligned), h, backtest_start=BACKTEST_START, minimum_years=MIN_BACKTEST_YEARS) for h in (5, 20)]
            result["markets"][code]["macro_comparisons"] = comparisons
            used = {r["date"] for comparison in comparisons for r in comparison["records"]} | {summary["date"]}
            result["markets"][code]["macro_alignment"] = {
                key: {field: [value for date, value in zip(source["dates"], values) if date in used]
                      for field, values in source.items()} for key, source in audit.items()}
    if macros is not None:
        result["evaluation"] = {"policy": EVALUATION_POLICY, "cross_market_stable": add_stability_assessment(result["markets"])}
    return clean(result)


def text_report(result):
    lines = ["# Market Pulse research report", "", f"Generated {result['generated_at_utc']} UTC", "", "Each index uses its latest available completed session. Dates may differ. Returns exclude dividends and currency conversion.", "", "| Market | Date | Close | 20-day return | Year to date | K / D | RSI | Annualized volatility |", "|---|---|---:|---:|---:|---:|---:|---:|"]
    pct = lambda n: f"{n:+.2%}" if n is not None else "N/A"
    for market in result["markets"].values():
        s = market["summary"]
        lines.append(f"| {market['name']} | {s['date']} | {s['close']:,.2f} | {pct(s['month_return'])} | {pct(s['ytd'])} | {s['k']:.1f} / {s['d']:.1f} | {s['rsi']:.1f} | {s['volatility']:.1%} |")
    lines += ["", "## Trends and forecasts", "", "Forecasts cover 5 or 20 local trading days from each market’s date. Refresh stale data before interpreting a forecast. The 80% band uses the 10th and 90th percentiles of past out-of-sample errors. Future coverage can vary.", ""]
    for market in result["markets"].values():
        s = market["summary"]
        lines += [f"### {market['name']}", "", f"{s['trend']}. Distance from the 200-day average is {pct(s['sma200_gap'])}. Drawdown from the highest close is {pct(s['drawdown'])}. K is {'above' if s['k'] > s['d'] else 'at or below'} D. The MACD histogram is {'positive' if s['macd_hist'] > 0 else 'zero or negative'}."]
        if s["stale"]:
            lines += [f"These data are {s['calendar_age_days']} days old. Refresh before use."]
        for f in market["forecasts"]:
            m = f["metrics"]
            verdict = "MAE beats both benchmarks" if f["beats_baselines"] else "MAE does not beat both benchmarks"
            lines += [f"- {f['horizon']} trading days. Forecast return {pct(f['return'])}, with an 80% empirical band of {pct(f['low'])} to {pct(f['high'])}. Across {m['n']} non-overlapping out-of-sample forecasts, MAE was {m['mae']:.2%} (no change {m['zero_mae']:.2%}, historical mean {m['mean_mae']:.2%}). Directional accuracy was {m['direction_accuracy']:.1%} (always up {m['always_up_accuracy']:.1%}). {verdict}."]
        lines += [""]
    if "macro" in result:
        lines += ["## Rates, VIX and exchange rates", "", "All eight models share training observations, forecast dates and target dates. Each fit uses training data alone for scaling, PCA and ridge regression. Positive improvement means lower MAE than the technical model. The dashboard keeps the original technical forecast regardless of the test ranking.", "", "| Market / horizon | Model | Forecasts | MAE | Improvement | 95% CI for MAE difference (pp) | Directional accuracy |", "|---|---|---:|---:|---:|---:|---:|"]
        for code, market in result["markets"].items():
            for comparison in market["macro_comparisons"]:
                for key, variant in comparison["variants"].items():
                    metric, improvement = variant["metrics"], variant["improvement"]
                    ci = "—" if key == "technical" else f"[{100*improvement['ci_low']:+.3f}, {100*improvement['ci_high']:+.3f}]"
                    lines.append(f"| {market['region']} {comparison['horizon']} days | {variant['name']} | {comparison['n']} | {metric['mae']:.3%} | {pct(improvement['relative_mae_improvement'])} | {ci} | {metric['direction_accuracy']:.1%} |")
        lines += ["", "The paired circular block bootstrap uses blocks of five forecasts and 4,000 resamples (seed 42). The difference is baseline absolute error minus model absolute error. An interval crossing zero gives no clear evidence of improvement. The Holm adjustment covers 42 overall tests across three markets, two horizons and seven additional models. Annual and regime intervals are unadjusted diagnostics. Some 20-day and bear market groups are small. The JSON file contains time splits, predictions, training date hashes and source dates.", "", "### Macroeconomic data and timing", "", "A fixed snapshot of Leo-CZ/fed-rates-dashboard supplies historical rates. FRED provides updates, with US Treasury yields as a fallback. Series include 2-, 10- and 30-year nominal yields, 10- and 30-year real yields and 10-year breakeven inflation. The fallback computes breakeven inflation as the nominal yield minus the real yield for the same date and maturity. VIX uses Cboe closes. Yahoo CAD=X and TWD=X quote local currency per US dollar. Positive returns indicate a stronger dollar.", "", "The model assumes observations become available at 00:00 UTC two calendar days later. Each local close uses the latest available observation up to ten days old. Actual release times can vary. The analysis uses revised history and cannot reconstruct all data available at the time.", ""]
        if result["manifest"]["macro"]["sources"]["rates"].get("provider") == "US Treasury":
            lines += ["This update used the US Treasury fallback.", ""]
        for key, series in result["macro"]["series"].items():
            lines.append(f"- {key} as of {series['date']} ({series['units']}). The latest value may postdate the model cutoff. See the JSON for dates used.")
        lines += ["", "[Historical rates](https://github.com/Leo-CZ/fed-rates-dashboard) · [FRED](https://fred.stlouisfed.org/) · [US Treasury](https://home.treasury.gov/treasury-daily-interest-rate-xml-feed) · [Cboe VIX history](https://www.cboe.com/tradable_products/vix/vix_historical_data) · [ALFRED data vintages](https://alfred.stlouisfed.org/docs/alfred_capturing_data.pdf)", ""]
    if "evaluation" in result:
        lines += stability_report(result)
    p = result["pca"]
    lines += ["## Principal component analysis", "", f"Standardized daily log returns cover {p['n']} shared dates from {p['start']} to {p['end']}. PC1, PC2 and PC3 respectively explain " + " / ".join(f"{v:.1%}" for v in p["explained_variance"]) + " of the variance.", "", "| Component | Canada | US | Taiwan |", "|---|---:|---:|---:|"]
    for i, row in enumerate(p["weights"]):
        lines.append(f"| PC{i+1} | " + " | ".join(f"{v:+.3f}" for v in row) + " |")
    lines += ["", "Component weights measure relationships between returns. They do not represent stock holdings or imply causation. Taiwan closes before North America, so same-day returns reflect different information. The forecasting models exclude cross-market PCA.", "", "## Methods and limitations", "", "The stochastic oscillator uses recursive smoothing (9, 3, 3) with initial K and D of 50. K above 80 indicates strong momentum. RSI and ATR use 14 periods and Wilder smoothing. Each model standardizes features, retains 90% of variance through PCA and applies ridge regression with alpha = 10. Every training outcome predates the forecast.", "", "Backtests start in 2020 and span at least five years. Forecasts are spaced one horizon apart. The models exclude volume, news, index holdings and trading costs. This report is for research only and does not provide investment advice.", "", "## Sources", ""]
    for market in result["markets"].values():
        lines.append(f"- [{market['name']} · Yahoo Finance](https://finance.yahoo.com/quote/{market['symbol'].replace('^', '%5E')}/history/)")
    lines += ["- [S&P/TSX Composite](https://www.spglobal.com/spdji/en/indices/equity/sp-tsx-composite-index/)", "- [Taiwan Stock Exchange indices](https://www.twse.com.tw/zh/indices/indices/series.html)", "- [Time series splits in scikit-learn](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.TimeSeriesSplit.html)", ""]
    return "\n".join(lines)


def write_reports(result, directory):
    directory = Path(directory)
    directory.mkdir(parents=True, exist_ok=True)
    data = json.dumps(result, ensure_ascii=False, allow_nan=False, separators=(",", ":"))
    template = Path(__file__).with_name("dashboard.html").read_text(encoding="utf-8")
    html = template.replace("__PLOTLY__", get_plotlyjs()).replace("__DATA__", data.replace("<", "\\u003c"))
    (directory / "index.html").write_text(html, encoding="utf-8")
    (directory / "analysis.json").write_text(json.dumps(result, ensure_ascii=False, allow_nan=False, indent=2), encoding="utf-8")
    (directory / "analysis.md").write_text(text_report(result), encoding="utf-8")
    print(f"Report: {directory / 'index.html'}", flush=True)


def stability_report(result):
    lines = ["", "## Stability over time and across market conditions", "", "A close at or above the 200-day average defines a bull market. A lower close defines a bear market. High volatility starts at the 75th percentile of annualized 20-day volatility over the preceding 756 sessions, with a minimum of 252 observations and a one-day lag. Trend and volatility groups overlap. These labels reflect market prices and do not define economic cycles.", "", "The backtest uses fixed forecast dates spaced one horizon apart from early 2020. Training includes only known outcomes.", "", "Passing requires at least 1% lower overall MAE, a positive lower 95% confidence bound and a Holm-adjusted p-value below 0.05. All six groups (bull, bear, high and normal volatility, before 2024 and from 2024 onward) must improve with at least 20 forecasts each. At least two thirds of five or more full years must improve. These are research criteria. Earlier analysis used some recent observations, so this sample cannot serve as a fresh holdout. Failing the screen does not rule out future usefulness.", "", "| Market | Horizon | Test dates / forecasts | Lowest overall MAE | Passed all checks |", "|---|---:|---|---|---|"]
    fmt = lambda value: "—" if value is None else f"{value:+.1%}"
    for code in ('CA', 'US', 'TW'):
        market = result['markets'][code]
        for c in market['macro_comparisons']:
            best = min(c['variants'], key=lambda k: c['variants'][k]['metrics']['mae'])
            passed = [v['name'] for k,v in c['variants'].items() if k != 'technical' and v['stability']['passes']]
            lines.append(f"| {market['region']} | {c['horizon']} days | {c['test_start']} to {c['test_end']} / {c['n']} | {c['variants'][best]['name']} | {', '.join(passed) or 'None'} |")
    lines += ["", "### MAE improvement over the technical model", "", "Positive values indicate lower errors. The bootstrap resamples paired errors and market labels together along the original timeline to preserve the gaps between separate market episodes. Groups under 20 forecasts have point estimates only and cannot pass the stability screen.", "", "| Market / horizon | Model | Overall | Bull | Bear | High volatility | Normal volatility | Years improved | Holm p |", "|---|---|---:|---:|---:|---:|---:|---:|---:|"]
    for code in ('CA', 'US', 'TW'):
        for c in result['markets'][code]['macro_comparisons']:
            for key, v in c['variants'].items():
                if key == 'technical':
                    continue
                gains = [fmt(c['slices'][k]['variants'][key]['improvement']['relative_mae_improvement']) + f" (n={c['slices'][k]['n']})" for k in ('bull','bear','high_volatility','normal_volatility')]
                st = v['stability']
                lines.append(f"| {code} {c['horizon']} days | {v['name']} | {fmt(v['improvement']['relative_mae_improvement'])} | " + ' | '.join(gains) + f" | {st['positive_years']}/{st['eligible_years']} | {st['holm_p']:.4f} |")
    lines += ["", "### Annual comparison", "", "Years refer to forecast start dates. Targets can fall in the following year. Partial years are excluded from win rates. Stability checks exclude years with fewer than eight forecasts. The JSON includes annual and regime intervals, MAE, RMSE and directional accuracy.", ""]
    for code in ('CA', 'US', 'TW'):
        for c in result['markets'][code]['macro_comparisons']:
            years = list(c['annual'])
            lines += [f"#### {code} · {c['horizon']} days", "", '| Model | ' + ' | '.join(y + ('' if c['annual'][y]['complete'] else ' (partial)') for y in years) + ' |', '|---|' + '---:|'*len(years)]
            for key, v in c['variants'].items():
                if key != 'technical':
                    lines.append('| ' + v['name'] + ' | ' + ' | '.join(fmt(c['annual'][y]['variants'][key]['improvement']['relative_mae_improvement']) for y in years) + ' |')
            lines += ['']
    lines += ["The model uses information available at the forecast date for [time series validation](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.TimeSeriesSplit.html). Market conditions use observed prices because the [NBER dates economic cycles retrospectively](https://www.nber.org/research/business-cycle-dating).", ""]
    return lines
