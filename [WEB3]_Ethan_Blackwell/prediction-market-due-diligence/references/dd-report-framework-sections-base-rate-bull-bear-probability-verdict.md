# Due Diligence Report Framework

Structured template for analyzing prediction market opportunities. Each section is mandatory.

---

## 1. Market Question

- **Question**: Exact market question as stated on Polymarket/Manifold
- **Resolution Criteria**: What must happen for YES to resolve? Who resolves? Any ambiguity?
- **Resolution Date**: Deadline. Time remaining affects edge decay.
- **Current Market Price**: YES% as of analysis date
- **Liquidity**: Total volume. Low liquidity = wider spreads, harder to exit.

---

## 2. Base Rate Analysis

Find the historical frequency of similar events. This anchors your estimate before adding specifics.

- **Reference Class**: What category of events is this? (e.g., "Fed rate cuts in 12-month windows post-inflation spike")
- **Historical Frequency**: X out of N similar cases resolved YES
- **Base Rate**: X/N = ___%
- **Adjustments**: Why might this case differ from the reference class? (up/down adjustments with reasoning)

---

## 3. Bull Case (YES)

Top 3–5 arguments for YES. Prioritize evidence over narrative.

| # | Argument | Evidence | Source | Weight |
|---|----------|----------|--------|--------|
| 1 | | | | High/Med/Low |
| 2 | | | | |
| 3 | | | | |

---

## 4. Bear Case (NO)

Top 3–5 arguments for NO. Steel-man the opposing view.

| # | Argument | Evidence | Source | Weight |
|---|----------|----------|--------|--------|
| 1 | | | | High/Med/Low |
| 2 | | | | |
| 3 | | | | |

---

## 5. Key Uncertainties

Factors unknown at time of analysis that could swing the outcome. Not arguments — genuine unknowns.

- **Unknown 1**: [What we don't know] → Impact if true: [+X% / -X%]
- **Unknown 2**: ...
- **Tail Risk**: Low-probability event that would completely invert the bet

---

## 6. Probability Estimate

| Method | Estimate |
|--------|----------|
| Base Rate (Section 2) | __% |
| Fermi / Decomposition | __% |
| Pre-Mortem Adjustment | __% |
| **Weighted Average** | **__%** |

- **Market Price**: __%
- **Edge**: Estimate − Market = +/−__%
- **Edge Threshold**: Only bet if |edge| ≥ 5% (low liquidity) or ≥ 3% (high liquidity)

---

## 7. Verdict

```
[ ] BET YES  — Edge: +__%, Confidence: High/Med
[ ] BET NO   — Edge: +__%, Confidence: High/Med
[ ] SKIP     — Reason: insufficient edge / too uncertain / liquidity too low
```

**Position Size**: Use Kelly fraction = edge / odds. Cap at 5% bankroll per market.
**Exit Trigger**: Re-evaluate if [specific event] occurs before resolution.
