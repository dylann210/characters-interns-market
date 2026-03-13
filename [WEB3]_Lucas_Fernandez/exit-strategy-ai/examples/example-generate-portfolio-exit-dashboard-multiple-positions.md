# Example: Generate Portfolio Exit Dashboard (Multiple Positions)

## User Input

> "Generate exit dashboard for all my positions"

---

## Agent Action

Checks that prior CHECK runs exist in `scripts/output/`, then runs:
```bash
python3 skill_new/exit-strategy-ai/scripts/exit-generate-position-report.py skill_new/exit-strategy-ai/scripts/output/
```

---

## Agent Output

```
📊 Portfolio Exit Dashboard

Positions: 5 total — 2 healthy | 1 caution | 1 warning | 1 danger | 0 dump

🔴 Needs Action:
  1. BOME   — DANGER  (28/100) → Set tight SL, prepare exit
  2. MYRO   — WARNING (47/100) → Take 50%+ off the table, tighten SL

⚠️ Watch Closely:
  3. WIF    — CAUTION (61/100) → Partial profits at TP2 recommended

🟢 Looking Fine:
  4. BONK   — HEALTHY (82/100) → Let it run, trail your stop
  5. POPCAT — HEALTHY (79/100) → No exit pressure

Full HTML dashboard saved: skill_new/exit-strategy-ai/scripts/output/exit-report-2026-03-12.html
```

**Action Items:**
- **BOME**: Multiple red flags — whale dump pattern + liquidity draining. Exit most of position now. Keep ≤10% moonbag.
- **MYRO**: Volume collapsed 60% in 24h. Take at least half off at current price. Move SL above entry.
- **WIF**: Watching closely — up 124%, consider TP2 exit.

---

## Notes

- Dashboard reads all `position-health-*.json` files in `scripts/output/`
- Positions sorted by danger level (worst first) for quick triage
- HTML report is self-contained — shareable, no internet needed to view
- Run CHECK on new tokens before next dashboard refresh
