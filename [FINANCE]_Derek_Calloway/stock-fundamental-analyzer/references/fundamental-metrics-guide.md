# Fundamental Metrics Guide

Reference for interpreting and comparing 9 core fundamental metrics in valuation commentary.

---

## Valuation Metrics

### P/E (Price-to-Earnings)
**Formula:** Stock Price / Earnings Per Share (EPS)

| Range | Interpretation |
|-------|---------------|
| < 15 | Cheap / undervalued |
| 15–25 | Fair value |
| > 25 | Expensive / growth premium |

- Varies significantly by sector: tech tolerates 30–50x, utilities 10–15x
- Negative P/E = company losing money (use other metrics)
- Forward P/E uses projected EPS — more forward-looking than trailing P/E
- Avoid comparing P/E across sectors

### P/B (Price-to-Book)
**Formula:** Stock Price / Book Value per Share

| Range | Interpretation |
|-------|---------------|
| < 1 | Trading below net asset value |
| 1–3 | Normal range |
| > 3 | Intangible-heavy or premium brand |

- Critical for banks, insurance, REITs (asset-heavy)
- Less relevant for software/tech (intangible assets not on balance sheet)
- P/B < 1 may signal distress OR deep value opportunity — investigate further

### EV/EBITDA (Enterprise Value / EBITDA)
**Formula:** (Market Cap + Debt − Cash) / EBITDA

| Range | Interpretation |
|-------|---------------|
| < 8 | Cheap |
| 8–12 | Fair |
| > 15 | Premium |

- **Best cross-sector valuation multiple** — removes debt structure and tax differences
- Use when comparing companies with different leverage levels
- Negative EBITDA = unprofitable, ratio meaningless

---

## Profitability Metrics

### ROE (Return on Equity)
**Formula:** Net Income / Shareholders' Equity × 100

| Range | Interpretation |
|-------|---------------|
| < 10% | Below average |
| 10–15% | Average |
| > 15% | Good |
| > 20% | Excellent |

- Always compare within sector — banks 10–15% is normal; tech 25%+ is expected
- Artificially high ROE possible if equity is negative (heavy buybacks or losses)
- Pair with debt levels: high ROE + high leverage = risky

### Gross Margin
**Formula:** (Revenue − Cost of Goods Sold) / Revenue × 100

Typical ranges by sector:
- Software/SaaS: 60–80%
- Technology hardware: 35–55%
- Healthcare: 50–70%
- Retail: 20–40%
- Manufacturing: 15–35%

- Measures **pricing power** and production efficiency
- Declining gross margin = cost pressure or pricing competition
- Compare trend over time, not just current snapshot

### Net Margin
**Formula:** Net Income / Revenue × 100

- Always lower than gross margin (operating + interest + tax costs reduce it)
- Wide gap between gross and net = high operating costs or heavy debt service
- Negative net margin = company not yet profitable (common in growth phase)
- Software: 20–35% net margin = healthy; Retail: 2–5% is normal

---

## Financial Health

### Debt/Equity (D/E)
**Formula:** Total Debt / Shareholders' Equity

| Range | Interpretation |
|-------|---------------|
| < 0.5 | Conservative |
| 0.5–1.5 | Normal |
| > 2 | Heavily leveraged |

- Capital-intensive sectors (utilities, telecom, REITs) operate at D/E 2–4 by design
- Tech companies typically maintain D/E < 0.5
- Rising D/E trend = increasing financial risk

### Current Ratio
**Formula:** Current Assets / Current Liabilities

| Range | Interpretation |
|-------|---------------|
| < 1 | Liquidity risk — may struggle to meet short-term obligations |
| 1–1.5 | Adequate |
| > 1.5 | Healthy liquidity |
| > 3 | May indicate inefficient use of assets |

- Snapshot of short-term solvency
- Retailers with fast inventory turns can operate at < 1 safely
- Declining current ratio + rising debt = warning signal

---

## Growth Metric

### Revenue Growth YoY
**Formula:** (Revenue Current Year − Revenue Prior Year) / Revenue Prior Year × 100

| Range | Interpretation |
|-------|---------------|
| < 0% | Declining / contraction |
| 0–5% | Slow / mature |
| 5–15% | Moderate |
| 15–25% | Fast growing |
| > 25% | High growth |

- Pair with margin trends: high growth + margin expansion = ideal
- High growth + margin compression = scaling issues
- Large-cap companies rarely sustain > 20% YoY

---

## Peer Comparison Framework

When comparing ticker vs sector peers, evaluate each metric directionally:

| Metric | Better Direction | Notes |
|--------|-----------------|-------|
| P/E | Lower = cheaper | Only valid within same sector |
| P/B | Lower = cheaper | Weight heavily for financials |
| EV/EBITDA | Lower = cheaper | Best cross-sector comparator |
| ROE | Higher = more efficient | Watch for leverage-inflated ROE |
| Gross Margin | Higher = stronger pricing power | Compare within sector |
| Net Margin | Higher = leaner operation | |
| D/E | Moderate = balanced | Context-dependent by sector |
| Current Ratio | Higher = safer liquidity | |
| Revenue Growth | Higher = faster growth | Paired with profitability trend |

---

## Commentary Templates

Use these patterns for generating valuation summaries:

**Valuation premium:**
> "{TICKER} trades at P/E {X} vs sector median {Y} — {slight/significant} premium {justified/not justified} by {ROE}% ROE and {net_margin}% net margin"

**Undervalued signal:**
> "{TICKER}'s EV/EBITDA of {X} is below sector average {Y}, while ROE of {Z}% exceeds peers — potential value opportunity"

**Balance sheet strength:**
> "{TICKER}'s D/E of {X} is among the lowest in {sector} — conservative balance sheet with room for future leverage"

**Growth premium:**
> "{TICKER}'s {Y}% YoY revenue growth commands a premium P/E of {X}, trading above peers at {peer_pe}x"

**Red flag:**
> "Current ratio of {X} below 1.0 with rising D/E — monitor liquidity in next earnings report"
