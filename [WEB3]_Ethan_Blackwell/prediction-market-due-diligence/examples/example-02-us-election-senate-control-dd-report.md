# Example 02: Which Party Controls US Senate After 2026 Midterms?

**User:** "DD on: Will Republicans retain Senate majority after 2026 midterms? Market at 58¢"

---

## Step 1 — Market Question

- **Question:** Will Republicans control the US Senate after the 2026 midterm elections?
- **Resolution criteria:** Republicans hold ≥ 51 Senate seats after all 2026 races are called
- **Resolution date:** 2026-11-15 (post-election certification)
- **Current market price:** 58% (YES — Republicans retain)
- **Liquidity:** ~$3.4M volume — high liquidity

---

## Step 2 — Base Rate

**Reference class:** "President's party retains Senate majority in midterm elections"
- Historical midterms since 1946: president's party loses Senate seats in 7 of 10 cycles
- When president approval <45%: opposition gains seats 80% of time
- 2026 map: 22 Republican seats up, 12 Democratic — Republicans defending more seats

**Base rate for incumbent president's party losing Senate control:** ~40–45% (Republicans lose)
→ **Base rate Republicans RETAIN:** ~55–60%

**Adjustment:** Trump approval at 43% as of Q1 2026; historical drag applies → adjust down 5%
**Adjusted base rate:** ~52% Republicans retain

---

## Step 3 — Bull Case (YES — Republicans Retain)

| Argument | Evidence | Source | Strength |
|----------|----------|--------|----------|
| Favorable map — Democrats defending swing states | MT, OH, PA Democratic incumbents in Trump +5 states | Cook Political Report | Strong |
| Incumbent Senate advantage | Sitting senators win re-election 85%+ historically | Brookings Senate study | Strong |
| Republican registration surge post-2024 | +2.1M net Republican registrations in battleground states 2024–25 | State election boards | Moderate |
| No major Republican scandal catalyst | No current indictment or ethics crisis for key incumbents | Political tracking | Weak |

---

## Step 4 — Bear Case (NO — Republicans Lose Majority)

| Argument | Evidence | Source | Strength |
|----------|----------|--------|----------|
| President's party loses seats in midterms 75% of time | Historical pattern since 1946 — structural headwind | Congressional Research Service | Strong |
| Trump approval below 45% — midterm drag | 43% approval triggers historic -3 to -6 seat swings for president's party | Gallup / historical correlation | Strong |
| Abortion rights ballot measures energize Democratic base | 2022 and 2024 demonstrated abortion measures boost Democratic turnout +4–6pts | Exit poll analysis | Strong |
| Republican overreach on entitlement cuts | Medicaid/Medicare cut proposals polling -30pts; ads already running in swing states | Kaiser Family Foundation poll | Moderate |

---

## Step 5 — Probability Estimate

| Method | Estimate |
|--------|----------|
| Base Rate (midterm structural pattern) | 52% Republicans retain |
| Fermi: P(hold MT) × P(hold OH) × P(hold PA) × P(no surprise flip) | 60% × 55% × 65% × 90% = 19%... too narrow; seat-level too uncertain |
| Pre-mortem (Democrats win): abortion wave + approval collapse — plausible? | Yes, 2022 showed this pattern → bump down 4% |
| **Weighted Average** | **48%** |

- **Market price:** 58%
- **Edge:** −10¢ (estimate 48% vs market 58% for Republicans retaining)
- **Implied:** Market overpricing Republican retention by ~10¢
- **Threshold:** 3% for high liquidity — threshold met ✅ (shorting YES = BET NO)

---

## Step 6 — Verdict & JSON

**VERDICT: BET NO — Edge: +10¢ on NO side, Confidence: Moderate**

```json
{
  "market": "Will Republicans control the US Senate after the 2026 midterm elections?",
  "resolution_date": "2026-11-15",
  "resolution_criteria": "Republicans hold >= 51 Senate seats after all 2026 races called by major networks",
  "current_market_price": 0.58,
  "base_rate": "President's party loses Senate seats in 75% of midterms historically; Republicans defending 22 of 34 seats; adjusted base rate ~52% Republicans retain",
  "bull_case": [
    {"argument": "Favorable map — Democrats defending swing states", "evidence": "MT, OH, PA Democratic incumbents in Trump +5 states", "source": "Cook Political Report", "strength": "strong"},
    {"argument": "Incumbent Senate re-election rate 85%+", "evidence": "Historical incumbent advantage across all cycles", "source": "Brookings Senate study", "strength": "strong"},
    {"argument": "Republican registration surge post-2024", "evidence": "+2.1M net Republican registrations in battleground states", "source": "State election boards", "strength": "moderate"},
    {"argument": "No major Republican scandal catalyst", "evidence": "No current ethics crisis for key Senate incumbents", "source": "Political tracking", "strength": "weak"}
  ],
  "bear_case": [
    {"argument": "President's party loses seats in midterms 75% of time", "evidence": "Structural pattern since 1946 — CRS documented", "source": "Congressional Research Service", "strength": "strong"},
    {"argument": "Trump approval below 45% triggers seat losses", "evidence": "43% approval; historical -3 to -6 seat swings at this level", "source": "Gallup historical correlation", "strength": "strong"},
    {"argument": "Abortion rights energize Democratic base", "evidence": "2022/2024 abortion measures boosted Dem turnout +4-6pts in battlegrounds", "source": "Exit poll analysis", "strength": "strong"},
    {"argument": "Medicaid/Medicare cut proposals deeply unpopular", "evidence": "Polling -30pts; opposition ads running in MT, OH, PA", "source": "Kaiser Family Foundation poll", "strength": "moderate"}
  ],
  "key_uncertainties": [
    "Whether abortion rights appear on ballots in key swing states",
    "Trump approval trajectory — could recover or decline further",
    "Economic conditions by Oct 2026 — recession would accelerate seat losses",
    "Candidate quality in individual races (MT, OH most volatile)"
  ],
  "probability_estimate": 0.48,
  "edge": -0.10,
  "verdict": "BET NO (short YES) — Market prices Republicans at 58%, estimate 48%. Edge +10¢ on NO side. Confidence: Moderate. Kelly fraction ~13%; cap at 5% bankroll. Re-evaluate if Trump approval rises above 48% or Democratic candidate quality disappoints in key states."
}
```

```bash
python3 scripts/generate-dd-report.py --input analysis.json --output output/us-senate-2026-dd-report.html
```
