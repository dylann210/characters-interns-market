# whalecli — Scoring Algorithm Reference

## Scoring Algorithm

4-dimension whale scoring (0–100 points):

- **Net Flow (0–40):** USD net flow with log10 scaling, wallet age weighting
- **Velocity (0–25):** Current activity vs 30-day baseline (log2 ratio)
- **Correlation (0–20):** Peer wallet direction agreement (min 2 peers)
- **Exchange Flow (0–15):** CEX address registry lookup + direction match

### Score Breakdown in JSON Output

```json
"score_breakdown": {
  "net_flow": 35,
  "velocity": 20,
  "correlation": 15,
  "exchange_flow": 12
}
```

### Interpretation

| Score   | Signal Strength                       |
|---------|---------------------------------------|
| 80–100  | Strong whale signal (high confidence) |
| 60–79   | Moderate activity (worth monitoring)  |
| 40–59   | Low activity (noise)                  |
| 0–39    | Minimal (ignore)                      |

### Direction Values

- `"accumulating"` — net inflow, bullish signal
- `"distributing"` — net outflow, bearish signal
- `"neutral"` — no significant directional bias

---

## Exit Codes

| Code | Meaning |
|------|---------|
| 0 | Success (alerts found or scan complete) |
| 1 | No alerts (scan ran but nothing above threshold) |
| 2 | API error (rate limit, invalid key) |
| 3 | Network error (timeout, connection refused) |
| 4 | Data error (invalid address, wallet not found) |
