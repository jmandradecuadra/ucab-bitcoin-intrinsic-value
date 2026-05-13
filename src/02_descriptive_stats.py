"""
02_descriptive_stats.py
========================
Thesis: Determinantes del Valor Intrínseco de Bitcoin (2012–2024)
Author: José Manuel Andrade Cuadra — UCAB MEA

Produces:
  output/tables/stats_levels.csv      — levels: mean, std, skew, kurtosis, JB, ADF
  output/tables/stats_returns.csv     — log-returns: annualised, Sharpe, max drawdown
  output/tables/stats_correlation.csv — pairwise return correlations
  output/tables/btc_annual_returns.csv
"""

import os
import pandas as pd
import numpy as np
from scipy import stats
from statsmodels.tsa.stattools import adfuller

ROOT   = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA   = os.path.join(ROOT, "data", "processed", "panel_2012_2024.csv")
OUTDIR = os.path.join(ROOT, "output", "tables")
os.makedirs(OUTDIR, exist_ok=True)

LABELS = {
    "BTC_USD":   "Bitcoin (USD)",
    "Gold":      "Gold (USD/oz)",
    "Oil_WTI":   "WTI Crude (USD/bbl)",
    "DXY":       "USD Index (DXY)",
    "DJI":       "Dow Jones Industrial",
    "Rate_10yr": "10-yr Treasury Yield (%)",
    "CPI":       "CPI (US, all items)",
}
SHORT = {"BTC_USD":"BTC","Gold":"Gold","Oil_WTI":"Oil","DXY":"DXY",
         "DJI":"DJI","Rate_10yr":"Rate10yr","CPI":"CPI"}

# ── Load ─────────────────────────────────────────────────────────────
df   = pd.read_csv(DATA, index_col=0, parse_dates=True).sort_index()
rets = np.log(df / df.shift(1)).dropna(how="all")

# ── Table 1: Levels ──────────────────────────────────────────────────
lev_rows = []
for col, label in LABELS.items():
    s = df[col].dropna()
    sk, ku   = stats.skew(s), stats.kurtosis(s, fisher=True)
    jb, jbp  = stats.jarque_bera(s)
    adf_res  = adfuller(s, maxlag=10, autolag="AIC")
    lev_rows.append({
        "Variable":      label,
        "N":             len(s),
        "Mean":          round(s.mean(), 4),
        "Median":        round(s.median(), 4),
        "Std Dev":       round(s.std(), 4),
        "Min":           round(s.min(), 4),
        "Max":           round(s.max(), 4),
        "Skewness":      round(sk, 4),
        "Ex. Kurtosis":  round(ku, 4),
        "JB Stat":       round(jb, 2),
        "JB p-val":      round(jbp, 4),
        "ADF Stat":      round(adf_res[0], 4),
        "ADF p-val":     round(adf_res[1], 4),
    })

lev_df = pd.DataFrame(lev_rows).set_index("Variable")
lev_df.to_csv(os.path.join(OUTDIR, "stats_levels.csv"))
print("✓  stats_levels.csv")

# ── Table 2: Log-returns ─────────────────────────────────────────────
ret_rows = []
for col, label in LABELS.items():
    r = rets[col].dropna()
    if len(r) < 10:
        continue
    rsk, rku = stats.skew(r), stats.kurtosis(r, fisher=True)
    rjb, rjbp = stats.jarque_bera(r)
    radf = adfuller(r, maxlag=10, autolag="AIC")
    ann_ret = r.mean() * 252
    ann_vol = r.std() * np.sqrt(252)
    max_dd  = (df[col].dropna() / df[col].dropna().cummax() - 1).min()
    ret_rows.append({
        "Variable":         label,
        "N":                len(r),
        "Daily Mean (%)":   round(r.mean()*100, 4),
        "Daily Std (%)":    round(r.std()*100, 4),
        "Ann. Return (%)":  round(ann_ret*100, 2),
        "Ann. Vol (%)":     round(ann_vol*100, 2),
        "Sharpe (rf=0)":    round(ann_ret/ann_vol, 4) if ann_vol > 0 else None,
        "Min Daily (%)":    round(r.min()*100, 4),
        "Max Daily (%)":    round(r.max()*100, 4),
        "Skewness":         round(rsk, 4),
        "Ex. Kurtosis":     round(rku, 4),
        "JB Stat":          round(rjb, 2),
        "JB p-val":         round(rjbp, 6),
        "ADF Stat":         round(radf[0], 4),
        "ADF p-val":        round(radf[1], 4),
        "Max Drawdown (%)": round(max_dd*100, 2),
    })

ret_df = pd.DataFrame(ret_rows).set_index("Variable")
ret_df.to_csv(os.path.join(OUTDIR, "stats_returns.csv"))
print("✓  stats_returns.csv")

# ── Table 3: Correlation matrix (log-returns) ────────────────────────
corr = rets.rename(columns=SHORT).corr().round(4)
corr.to_csv(os.path.join(OUTDIR, "stats_correlation.csv"))
print("✓  stats_correlation.csv")

# ── Table 4: BTC annual returns ──────────────────────────────────────
btc_annual = (df["BTC_USD"].dropna().resample("YE").last()
              .pct_change().dropna() * 100).round(2)
btc_annual.index = btc_annual.index.year
btc_annual.name = "BTC Annual Return (%)"
btc_annual.to_csv(os.path.join(OUTDIR, "btc_annual_returns.csv"))
print("✓  btc_annual_returns.csv")

print("\n✅  All tables saved →", OUTDIR)
