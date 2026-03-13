# Example: Scan New Launches — Last 6 Hours

## User Input

> "Scan pump.fun for new launches in the last 6 hours"

## Agent Action

Runs:
```bash
cd skill_new/pump-fun-scanner/scripts && python3 pump-fun-fetch-new-launches.py --hours 6 --limit 30 --output output/
```

Output: `scripts/output/pump-fun-launches-20260312-143022.json` (30 tokens found)

## Agent Response

Found **28 tokens** launched in the last 6 hours. Sorted by bonding curve progress:

| Token | Symbol | Bonding % | Mkt Cap (USD) | Age | Status |
|-------|--------|-----------|---------------|-----|--------|
| Pepe London | PEPLND | 84% | $62,400 | 1h 12m | ⚠️ CLOSE TO GRADUATION |
| Wojak Returns | WOJR | 71% | $38,900 | 2h 05m | Active |
| Galaxy Brain | GBRAIN | 58% | $21,700 | 3h 44m | Active |
| Tokyo Doge | TKDOGE | 52% | $18,300 | 4h 10m | Active |
| Moon Hamster | MHMSTR | 41% | $11,200 | 1h 55m | Active |
| Ape United | APEU | 33% | $8,600 | 5h 22m | Active |
| Sigma Cat | SIGCAT | 97% | $74,100 | 0h 48m | 🎓 GRADUATED — use dexscreener |
| Chad Protocol | CHADP | 18% | $3,200 | 5h 58m | Active |
| ... | ... | ... | ... | ... | ... |

**Optimal snipe zone (50–80% bonding):** WOJR, GBRAIN, TKDOGE

---

**GRADUATED tokens** (complete = true): Already on Raydium. Use `dexscreener` skill for on-chain audit.

**CLOSE TO GRADUATION** (>80% bonding, not yet complete): High competition, slippage risk. Entry window is narrow.

---

> Want me to run a full snipe report with creator scoring? Or audit a specific token?
