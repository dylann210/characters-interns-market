# FRED API & Economic Indicator Reference

## FRED API Overview

- **Provider:** Federal Reserve Bank of St. Louis (US Government)
- **Base URL:** `https://api.stlouisfed.org/fred/`
- **Auth:** API key via `FRED_API_KEY` env var
- **Rate limit:** 120 requests/minute
- **Python lib:** `fredapi` (`pip install fredapi`)
- **Registration:** https://fred.stlouisfed.org/docs/api/api_key.html (free)

```python
from fredapi import Fred
fred = Fred(api_key=os.environ['FRED_API_KEY'])
data = fred.get_series('FEDFUNDS')  # returns pandas Series
```

---

## 8 Series Used

| # | Series ID | Name | Frequency | Unit | Meaning |
|---|-----------|------|-----------|------|---------|
| 1 | FEDFUNDS | Federal Funds Rate | Monthly | % | Fed's primary monetary policy tool — the overnight lending rate between banks |
| 2 | CPIAUCSL | CPI All Urban Consumers | Monthly | Index | Headline inflation — calculate YoY% for meaningful comparison |
| 3 | CPILFESL | Core CPI (Less Food & Energy) | Monthly | Index | Core inflation — what Fed actually watches when making rate decisions |
| 4 | GDP | Gross Domestic Product | Quarterly | Bil. $ | Economic growth — compare QoQ annualized |
| 5 | UNRATE | Unemployment Rate | Monthly | % | Labor market health indicator |
| 6 | DGS10 | 10-Year Treasury Yield | Daily | % | Benchmark rate for mortgages and corporate bonds |
| 7 | DGS2 | 2-Year Treasury Yield | Daily | % | Reflects near-term Fed expectations |
| 8 | DTWEXBGS | USD Trade Weighted Index | Weekly | Index | USD strength vs. basket of trading partner currencies |

---

## Data Calculations

### CPI → YoY Inflation %
```python
# FRED returns index value, not % — must compute
cpi = fred.get_series('CPIAUCSL', observation_start='2023-01-01')
yoy_pct = ((cpi - cpi.shift(12)) / cpi.shift(12) * 100).dropna()
```

### GDP → QoQ Annualized Growth %
```python
gdp = fred.get_series('GDP', observation_start='2022-01-01')
qoq_annualized = ((gdp / gdp.shift(1)) ** 4 - 1) * 100
```

### Yield Curve Spread (2s10s)
```python
dgs10 = fred.get_series('DGS10', observation_start='2023-01-01')
dgs2  = fred.get_series('DGS2',  observation_start='2023-01-01')
spread = dgs10 - dgs2  # positive = normal, negative = inverted
```

---

## Yield Curve Interpretation

| Spread | Signal | Historical Implication |
|--------|--------|----------------------|
| > 1.5% | Steep — risk-on environment | Strong growth expectations |
| 0–1.5% | Normal | Healthy economy |
| ≈ 0% | Flattening | Caution — slowdown risk |
| < 0% | **Inverted** | Recession signal (historically leads by 12–18 months) |

Notable inversions: 2006–07 (preceded 2008 GFC), 2019 (preceded 2020 recession), 2022–2024.

---

## Macro Impact Matrix

LLM uses this matrix to generate asset impact commentary:

| Indicator Change | Stocks | Gold | USD | Bonds (Price) |
|------------------|--------|------|-----|---------------|
| Fed rate ↑ | Bearish | Bearish | Bullish | Bearish |
| Fed rate ↓ | Bullish | Bullish | Bearish | Bullish |
| CPI ↑ (inflation ↑) | Bearish (growth stocks) | Bullish | Mixed | Bearish |
| CPI ↓ (disinflation) | Bullish | Bearish | Mixed | Bullish |
| GDP ↑ | Bullish | Bearish | Bullish | Bearish |
| GDP ↓ | Bearish | Bullish | Bearish | Bullish |
| Unemployment ↑ | Bearish | Bullish | Bearish | Bullish |
| Unemployment ↓ | Bullish | Bearish | Bullish | Bearish |
| Yield curve inverts | Bearish | Bullish | Bearish | Bullish (flight to safety) |
| USD ↑ | Bearish (exporters, EM) | Bearish | — | Mixed |
| USD ↓ | Bullish (multinationals) | Bullish | — | Mixed |

---

## Data Fetch Parameters

| Series | Look-back | Expected Points |
|--------|-----------|-----------------|
| FEDFUNDS | 3 years | ~36 monthly |
| CPIAUCSL | 3 years (need 12mo lag) | ~36 monthly |
| CPILFESL | 3 years | ~36 monthly |
| GDP | 3 years | ~12 quarterly |
| UNRATE | 2 years | ~24 monthly |
| DGS10 | 2 years | ~500 daily |
| DGS2 | 2 years | ~500 daily |
| DTWEXBGS | 2 years | ~100 weekly |

Total: ~1,210 data points — lightweight, single-pass fetch.

---

## Fed Policy Context (LLM Prompt Anchor)

- **Dual Mandate:** Price stability (target 2% CPI) + maximum employment
- **Key thresholds:** UNRATE < 4.5% = tight labor; CPI > 3% = elevated inflation
- **Inverted curve + high CPI = stagflation risk** (worst-case for equities)
- **FEDFUNDS vs DGS10 gap:** When Fed funds > 10Y yield = policy overtightening signal
