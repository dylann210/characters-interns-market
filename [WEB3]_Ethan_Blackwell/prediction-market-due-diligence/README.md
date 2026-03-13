# prediction-market-due-diligence

Deep due diligence for prediction market opportunities. Researches base rates, builds equal-effort bull/bear cases, estimates probability, and compares against market price to identify edge.

## Prerequisites

- Python 3.8+
- Internet access (web search for base rate + evidence)
- Input: Polymarket URL or free-text market question

## Quick Start

```
User: "Do DD on: Will Bitcoin hit $200K by end of 2026? Market at 35¢"
```

Agent runs 6-step flow → generates `output/dd-report.html`

## Report Sections

| Section | Description |
|---------|-------------|
| Base Rate | Historical frequency of similar events (Reference Class Forecasting) |
| Bull Case | 3–5 YES arguments with evidence, source, and strength rating |
| Bear Case | 3–5 NO arguments — same research depth as bull (anti-bias) |
| Key Uncertainties | Unknown factors that could swing the outcome |
| Verdict | Probability estimate vs market price → edge → BET YES / BET NO / SKIP |

## Generate Report Manually

```bash
python3 scripts/generate-dd-report.py --input analysis.json --output output/dd-report.html
```

## Pipeline

```
polymarket-edge-scanner  →  prediction-market-due-diligence  →  polymarket-analysis
     (find targets)               (research & DD)                  (monitor & confirm)
```

This skill sits in the middle: scanner surfaces mispriced markets, this skill researches them deeply, polymarket-analysis monitors position and confirms signals before entry.

## References

- `references/dd-report-framework-sections-base-rate-bull-bear-probability-verdict.md`
- `references/probability-estimation-methods-reference-class-fermi-premortem-tetlock.md`
