# Gamma API — Scanner Endpoints

Subset of Polymarket Gamma API endpoints needed for edge scanner operations.

**Base URL:** `https://gamma-api.polymarket.com`
**Auth:** None required for read-only
**Rate limit:** ~100 req/min

---

## Core Scanner Endpoints

### 1. List Active Markets

```bash
GET /markets?active=true&closed=false&limit=100
```

Primary scan endpoint. Returns paginated list of open markets.

**Key response fields per market:**
```json
{
  "id": "market_id",
  "question": "Will X happen?",
  "slug": "will-x-happen",
  "endDate": "2026-03-15T00:00:00Z",
  "createdAt": "2026-03-01T00:00:00Z",
  "volume": 125000.50,
  "liquidity": 8400.00,
  "outcomes": ["YES", "NO"],
  "outcomePrices": ["0.62", "0.38"],
  "active": true,
  "closed": false,
  "tags": [{"label": "Crypto"}, {"label": "Politics"}]
}
```

**Pagination:** Use `offset` param to page through results.
```bash
GET /markets?active=true&closed=false&limit=100&offset=100
```

---

### 2. Filter by Category (Tag)

```bash
GET /markets?tag={category}&active=true&closed=false&limit=100
```

**Note:** Tag filter support is not guaranteed by documented API. Verify at runtime.

Common tag values (attempt these, fallback if 400/empty):
- `Crypto`
- `Politics`
- `Sports`
- `Science`
- `Economics`

**Fallback if tag filter unsupported:**
```
1. Fetch all active markets (paginate through all results)
2. Filter client-side: markets where tags[].label contains target category
3. Cache results for 5 min to avoid repeated full fetches
```

---

### 3. Single Market Details

```bash
GET /markets/{market_id}
```

Use after initial scan to enrich specific flagged markets.

Returns same fields as list endpoint plus additional detail fields.

---

### 4. Price History (for Momentum Filter)

```bash
GET /prices/{token_id}?interval=1h
```

Needed for **Momentum Divergence** filter — compare current vs 24h-ago price.

**token_id:** Each market outcome has a token ID (YES token, NO token). Extract from market response `clobTokenIds` field if available, or use order book endpoint to derive.

**Intervals:** `1m`, `5m`, `15m`, `1h`, `4h`, `1d`

For 24h delta: fetch `interval=1h` and compare `prices[0]` vs `prices[23]`.

---

### 5. Order Book (for Arb Validation)

```bash
GET /book/{token_id}
```

Use to validate **Pair Cost Arbitrage** signals before acting.

Mid price from API ≠ executable price. Check actual bid/ask spread:
```
executable_yes = best_ask of YES token
executable_no  = best_ask of NO token
real_sum = executable_yes + executable_no
arb_valid = real_sum < 0.97
```

---

## Scanner Workflow

```
1. Fetch all active markets (paginate, limit=100 per page)
2. For each market:
   a. Extract: price, volume, createdAt, endDate, tradeCount
   b. Run edge filters (see edge-detection-filters.md)
   c. Flag markets that match ≥1 filter
3. For flagged markets:
   a. Fetch price history → validate Momentum filter
   b. Fetch order book → validate Pair Cost Arb
4. Output ranked list of edge opportunities
```

---

## Rate Limit Management

- ~100 req/min public limit
- Batch: 1 market list page per request (100 markets)
- For 1,000 active markets = 10 list requests + N enrichment calls
- Add 0.7s delay between requests to stay under limit
- Cache market list for 5 min; price/book data for 30s

---

## WebSocket (Optional — Real-time Monitoring)

```
wss://ws-subscriptions-clob.polymarket.com/ws/market
```

Subscribe to specific market price updates instead of polling. Useful for monitoring flagged markets in real time after initial scan identifies them.

---

## Example: Full Market Scan

```bash
# Page 1
curl "https://gamma-api.polymarket.com/markets?active=true&closed=false&limit=100&offset=0"

# Page 2
curl "https://gamma-api.polymarket.com/markets?active=true&closed=false&limit=100&offset=100"

# Price history for specific token
curl "https://gamma-api.polymarket.com/prices/{token_id}?interval=1h"

# Order book for arb validation
curl "https://gamma-api.polymarket.com/book/{token_id}"
```
