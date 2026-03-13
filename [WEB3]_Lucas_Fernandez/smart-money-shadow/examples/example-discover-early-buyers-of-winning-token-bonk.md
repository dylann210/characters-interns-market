# Example: Find Early Buyers of a Winning Token (BONK)

## User Prompt

> "Who bought BONK early? Find the smart money behind it"

---

## Agent Response

Running early buyer discovery for BONK...

```
python3 scripts/smart-money-find-early-buyers.py "DezXAZ8z7PnrnRJjz3wXBoRgixCa6xjnB7YaB1pPB263" --top 20
```

**Top 20 Early Buyers of $BONK**

| # | Wallet | First Buy | Entry Amount | Est. Current Value | Est. ROI |
|---|--------|-----------|-------------|-------------------|---------|
| 1 | 7xKp...mN93 | 2022-12-25 08:14 UTC | 3.2 SOL | ~$41,600 | +12,880% |
| 2 | AbCd...Yz12 | 2022-12-25 09:41 UTC | 1.8 SOL | ~$19,800 | +8,700% |
| 3 | QrSt...Uv34 | 2022-12-25 11:03 UTC | 5.0 SOL | ~$47,500 | +7,420% |
| 4 | WxYz...Ab56 | 2022-12-25 12:55 UTC | 0.9 SOL | ~$7,200 | +6,300% |
| 5 | EfGh...Ij78 | 2022-12-25 14:22 UTC | 2.1 SOL | ~$14,700 | +5,500% |
| 6 | KlMn...Op90 | 2022-12-26 02:11 UTC | 4.4 SOL | ~$26,400 | +4,700% |
| 7 | QrSt...Uv11 | 2022-12-26 07:33 UTC | 1.5 SOL | ~$7,800 | +4,100% |
| 8 | WxYz...Ab22 | 2022-12-26 11:48 UTC | 2.8 SOL | ~$12,600 | +3,500% |
| ... | | | | | |

**Notable pattern:** Wallets 1–3 entered within the first 3 hours of launch. All 3 entered with ≤5 SOL — these are hunters, not whales.

---

**Next steps:**

- "Score wallet 7xKp...mN93 — it entered in hour 1"
- "Score the top 5 wallets from this list"
- "Find who bought WIF early too — see if the same wallets appear"
