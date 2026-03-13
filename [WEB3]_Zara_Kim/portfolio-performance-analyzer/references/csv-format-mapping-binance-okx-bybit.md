# CSV Format Mapping: Binance / OKX / Bybit

## Exchange Column Schemas

### Binance — Trade History Export
| Column | Example | Notes |
|--------|---------|-------|
| Date(UTC) | 2024-01-15 10:23:45 | UTC timestamp |
| Pair | BTCUSDT | No separator |
| Side | BUY / SELL | Uppercase |
| Price | 42500.00 | Quote currency |
| Executed | 0.05 BTC | Includes unit |
| Amount | 2125.00 USDT | Total value |
| Fee | 2.125 USDT | Fee amount + currency |

### OKX — Trade History
| Column | Example | Notes |
|--------|---------|-------|
| Time | 2024-01-15T10:23:45.000Z | ISO 8601 |
| Instrument | BTC-USDT | Dash separator |
| Side | buy / sell | Lowercase |
| Avg Fill Price | 42500.00 | |
| Filled | 0.05 | Base quantity only |
| Total | 2125.00 | Quote total |
| Fee | -2.125 | Negative = paid |

### Bybit — Trade History
| Column | Example | Notes |
|--------|---------|-------|
| Time | 01/15/2024 10:23:45 | MM/DD/YYYY |
| Symbol | BTCUSDT | No separator |
| Side | Buy / Sell | Title case |
| Price | 42500.00 | |
| Qty | 0.05 | Base quantity |
| Exec Value | 2125.00 | Quote total |
| Fee | 2.125 | Positive = paid |

---

## Unified Schema

```
timestamp     : ISO 8601 UTC string
pair          : string (e.g. "BTC/USDT")
side          : "buy" | "sell"
price         : float
quantity      : float (base currency)
fee           : float
fee_currency  : string (e.g. "USDT")
```

---

## Normalization Rules

### Date Format Conversion
- Binance `Date(UTC)`: parse as `YYYY-MM-DD HH:MM:SS` → convert to ISO 8601
- OKX `Time`: already ISO 8601, strip milliseconds
- Bybit `Time`: parse as `MM/DD/YYYY HH:MM:SS` → reformat

### Pair Splitting (symbol → BASE/QUOTE)
```python
# Known quote currencies in priority order
QUOTE_CURRENCIES = ["USDT", "USDC", "BTC", "ETH", "BNB", "BUSD"]

def split_pair(symbol: str) -> tuple[str, str]:
    for quote in QUOTE_CURRENCIES:
        if symbol.endswith(quote):
            return symbol[:-len(quote)], quote
    return symbol, "UNKNOWN"
# OKX already uses dash: "BTC-USDT" → split on "-"
```

### Side Normalization
- Binance: `BUY` → `buy`, `SELL` → `sell`
- OKX: already lowercase
- Bybit: `Buy` → `buy`, `Sell` → `sell`

### Fee Currency Detection
- Binance: fee column includes currency string, parse last token
- OKX: use `Fee Currency` column if present, else assume quote currency
- Bybit: assume quote currency (USDT for linear contracts)

### Fee Sign Normalization
- OKX fees are negative (e.g. `-2.125`) → take absolute value

---

## Auto-Detect Exchange Logic

Check header row for keywords (case-insensitive):

```python
def detect_exchange(headers: list[str]) -> str:
    header_str = " ".join(headers).lower()
    if "date(utc)" in header_str and "executed" in header_str:
        return "binance"
    if "avg fill price" in header_str or "instrument" in header_str:
        return "okx"
    if "exec value" in header_str or "qty" in header_str:
        return "bybit"
    raise ValueError("Unknown exchange format")
```

---

## Edge Cases

- Multiple fee currencies per file (e.g. BNB rebates on Binance) → normalize to USDT using price at trade time if available, else tag as non-USDT
- Partial fills: treat each row as independent fill; FIFO pairing handles aggregation
- Futures vs Spot: futures rows may have `Contract` or `Expiry` column — ignore for spot-equivalent analysis
