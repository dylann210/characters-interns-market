# Multi-Currency Handling & Conversion Logic

## Currency Detection Rules

### Symbol Detection
| Symbol | Default Currency | Notes |
|--------|-----------------|-------|
| `$` | USD | Unless `default_currency` in profile is CAD/AUD/SGD/etc. |
| `€` | EUR | |
| `£` | GBP | |
| `¥` or `￥` | JPY | Use CNY if context is clearly Chinese |
| `₩` | KRW | |
| `₫` or `đ` | VND | |
| `₹` | INR | |
| `฿` | THB | |
| `Rp` | IDR | |
| `RM` | MYR | |
| `S$` | SGD | |
| `A$` | AUD | |
| `C$` | CAD | |

### Suffix / Context Detection
- `k` or `K` suffix in Vietnamese context → multiply × 1,000, use VND
  - Example: `350k` → `350,000 VND`
- `tr` or `triệu` → multiply × 1,000,000, use VND
  - Example: `1.5tr` → `1,500,000 VND`
- `M` suffix with no explicit currency → millions in default_currency

### Explicit String Detection (highest priority)
- `"12 USD"`, `"15 EUR"`, `"8000 JPY"` → parse directly, no ambiguity
- ISO 4217 codes always win over symbols

### Fallback
- No symbol, no suffix, no explicit code → use `default_currency` from `state/user-profile.json`

---

## Conversion Rules

### Per-Line Storage
- Each line item stores its **original currency** and **original amount**.
- Do NOT silently convert at input time.

### Summary / Total Conversion
- All totals are expressed in `default_currency`.
- Conversion uses **LLM approximate rate** (not live API — skill is offline-capable).
- Always append note: `*(Exchange rates are approximate)*`

### Rate Override by User
User can specify a custom rate mid-session:
> "use rate 1 USD = 25,400 VND"
> "convert at 1 EUR = 1.08 USD"

Store override in session memory. Apply to all subsequent calculations in the same session.

### Mixed-Currency Line Items
When a report/invoice has items in multiple currencies:

```
Line items (original):
  Grab ride        VND 85,000
  Starbucks SG     SGD 7.50
  AWS subscription USD 29.00

Summary (converted to USD, approximate):
  Grab ride        ≈ $3.35   (rate: 1 USD = 25,400 VND)
  Starbucks SG     ≈ $5.58   (rate: 1 USD = 1.345 SGD)
  AWS subscription = $29.00
  ─────────────────────────
  TOTAL            ≈ $37.93 USD
  *(Exchange rates are approximate)*
```

---

## Skill Design Constraints

1. **No hardcoded currencies** — skill works globally. All defaults come from `user-profile.json`.
2. **No live rate API** — offline-capable. Use LLM knowledge for approximate rates. Always mark as approximate.
3. **User override always wins** — if user gives a rate, use it without question.
4. **Transparency** — always show original amounts alongside converted amounts in detailed view.
5. **Round display** — round converted amounts to 2 decimal places (or 0 for currencies like VND/JPY/IDR).
