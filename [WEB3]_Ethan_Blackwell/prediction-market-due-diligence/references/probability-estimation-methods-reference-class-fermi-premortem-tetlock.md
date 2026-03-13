# Probability Estimation Methods

Three core methods from Tetlock's Superforecasting for estimating event probabilities.

---

## 1. Reference Class Forecasting

**What**: Find a group of historically similar events, calculate how often they resolved YES.

**When to use**: Question has a trackable historical analogue (elections, Fed decisions, sports, corporate events).

**How**:
1. Define the reference class narrowly enough to be relevant, broadly enough to have N ≥ 10 cases
2. Count base rate: X / N
3. Adjust up/down based on specific features of this case (inside view)
4. Weight: base rate 60–70%, inside view 30–40%

**Example**: "Will Fed cut rates at Dec FOMC?"
- Reference class: All FOMC meetings where core PCE was 2.5–3% and unemployment < 4.5%
- Historical: 4 / 11 meetings = 36% base rate
- Inside view: current dot plot signals no cut → adjust down to ~25%

---

## 2. Fermi Estimation (Decomposition)

**What**: Break a complex question into sub-questions, estimate each, multiply/combine.

**When to use**: No clean historical reference class. Question depends on chain of conditions all being true.

**How**:
1. List all necessary conditions for YES to resolve
2. Estimate P(each condition) independently
3. Combine: P(YES) = P(A) × P(B) × P(C) × ...
4. Sanity check: does the product feel right? Adjust for correlations between conditions.

**Example**: "Will Elon Musk announce X acquisition by Q2?"
- P(deal discussions ongoing) = 60%
- P(financing secured | discussions ongoing) = 40%
- P(announced before deadline | financing secured) = 70%
- P(YES) ≈ 0.60 × 0.40 × 0.70 = **17%**

---

## 3. Pre-Mortem Analysis

**What**: Assume the outcome has already happened (YES or NO), then work backwards to explain why.

**When to use**: You have a strong prior but want to stress-test it. Catches overconfidence.

**How**:
1. Pick your current favored outcome (e.g., "NO wins")
2. Imagine it's resolution day and YES resolved instead — write 3 reasons why that happened
3. Repeat for NO resolving when you favored YES
4. If the "wrong" outcome stories feel plausible → widen your probability range toward 50%
5. If stories feel forced → your original estimate holds

**Example**: Favoring NO (30%) on "Will BTC hit $150k by Dec?"
- Pre-mortem YES: ETF inflows accelerated, halving demand spike hit early, macro pivot surprise
- These feel plausible → bump YES to 35–40%, don't stay at 30%

---

## Combining Methods

| Situation | Primary Method | Supplement With |
|-----------|---------------|-----------------|
| Clear historical base | Reference Class | Pre-Mortem |
| Multi-condition chain | Fermi | Pre-Mortem |
| Overconfident prior | Pre-Mortem | Reference Class |
| All three disagree > 15% | Flag as HIGH UNCERTAINTY — consider Skip |
