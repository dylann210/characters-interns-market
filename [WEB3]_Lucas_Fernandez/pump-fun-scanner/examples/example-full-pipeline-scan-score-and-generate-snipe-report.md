# Example: Full Pipeline — Scan, Score, Generate Snipe Report

## User Input

> "Generate a full snipe report for today's launches"

## Agent Action

**Step 1 — Fetch launches:**
```bash
cd skill_new/pump-fun-scanner/scripts && python3 pump-fun-fetch-new-launches.py --hours 6 --limit 50 --output output/
```
Result: 47 tokens found → `output/pump-fun-launches-20260312-150041.json`

**Step 2 — Score top 5 creators (by bonding curve %):**
```bash
python3 pump-fun-score-creator-wallet.py 7xKXtg2CW87d97TXJSDpbD5jBkheTqA83TZRuJosgAsU --output output/
python3 pump-fun-score-creator-wallet.py 4mFG8zLvpQnGKgHs3dYqW2Vr9xNzCkBQrX8LpJmUaD1 --output output/
python3 pump-fun-score-creator-wallet.py 9pWXk3Rm7nYtCvZqA5Ds8LbJeNhU2GfKxPw4MsVgT6E --output output/
python3 pump-fun-score-creator-wallet.py 2hNKs6ZqJmTrLpXwV4Cu9Yd7AbBeFgQnMxPv5RsWo3D --output output/
python3 pump-fun-score-creator-wallet.py 6rYJt1KpAmNcWxVqZ8Eu4Ld3ObCgFhSnBvPw7QtMi2F --output output/
```

**Step 3 — Generate HTML report:**
```bash
python3 pump-fun-generate-snipe-report.py output/ --output output/
```
Result: `output/snipe-report-20260312.html`

## Agent Response

**Top 5 Snipe Candidates** (from 47 tokens, last 6h):

| Rank | Token | Symbol | Score | Rating | Bonding % | Creator Score |
|------|-------|--------|-------|--------|-----------|---------------|
| 1 | Wojak Returns | WOJR | 82 | 🔴 HIGH | 71% | 22/25 |
| 2 | Galaxy Brain | GBRAIN | 74 | 🔴 HIGH | 58% | 20/25 |
| 3 | Tokyo Doge | TKDOGE | 68 | 🟠 MEDIUM | 52% | 18/25 |
| 4 | Moon Hamster | MHMSTR | 55 | 🟠 MEDIUM | 41% | 25/25 |
| 5 | Ape United | APEU | 47 | 🟠 MEDIUM | 33% | 15/25 |

**Excluded from rankings:**
- SIGMA CAT (SIGCAT) — GRADUATED, already on Raydium
- CHAD PROTOCOL (CHADP) — Creator score 0/25 (rug pattern detected), AVOID

---

Full HTML report saved to:
```
skill_new/pump-fun-scanner/scripts/output/snipe-report-20260312.html
```

---

> For GRADUATED tokens (SIGCAT), use the `dexscreener` skill to audit on-chain risk,
> liquidity lock status, and holder concentration before entry.
>
> **Not financial advice.** Memecoins carry extreme risk. Size positions accordingly.
