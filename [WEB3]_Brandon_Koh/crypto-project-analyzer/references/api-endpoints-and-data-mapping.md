# API Endpoints & Data Mapping

## 1. CoinGecko — Market Data
**Base:** `https://api.coingecko.com/api/v3`
**Auth:** None (free tier)
**Rate limit:** 30 calls/min

### Endpoints
```
GET /coins/{id}
  Params: localization=false&tickers=false&market_data=true&community_data=false
  Response fields used:
    market_data.current_price.usd        → current price
    market_data.market_cap.usd           → market cap
    market_data.total_volume.usd         → 24h volume
    market_data.ath.usd                  → all-time high
    market_data.atl.usd                  → all-time low
    market_data.price_change_percentage_24h
    market_data.price_change_percentage_7d
    market_data.price_change_percentage_30d
    market_cap_rank                      → global MC rank

GET /coins/{id}/tickers
  Response fields used:
    tickers[].market.name               → exchange names list
    tickers[].volume                    → per-exchange volume
  Derived: count distinct exchanges → exchange_count
```

**Fallback:** If `{id}` unknown, try `GET /search?query={symbol}` to find correct ID.

---

## 2. DeFi Llama — TVL & Protocol Fees
**Base:** `https://api.llama.fi`
**Auth:** None
**Rate limit:** No documented limit; use ~10 calls/min to be safe

### Endpoints
```
GET /protocol/{slug}
  Response fields used:
    tvl                    → current TVL (USD)
    tvlPrevDay             → TVL 24h ago
    change_7d              → TVL % change 7 days
    change_30d             → TVL % change 30 days
    category               → protocol category (DEX, Lending, etc.)
    chains[]               → deployed chains

GET /summary/fees/{slug}
  Response fields used:
    total24h               → fees last 24h (USD)
    total7d                → fees last 7 days
    total30d               → fees last 30 days
    revenue24h             → revenue last 24h
    revenue7d              → revenue last 7 days
```

**Fallback:** Protocol may not exist on DeFi Llama (e.g., pure L1 tokens). If 404, set all DeFi fields to `null` and skip DeFi scoring dimension.

---

## 3. Etherscan — On-chain Data
**Base:** `https://api.etherscan.io/api`
**Auth:** `&apikey={ETHERSCAN_API_KEY}` — reuse key from whalecli env
**Rate limit:** 5 calls/sec (free tier)

### Endpoints
```
GET ?module=contract&action=getabi&address={contract_addr}
  Response: status="1" → contract verified; status="0" → not verified

GET ?module=token&action=tokenholderlist&contractaddress={addr}&page=1&offset=20
  Response fields used:
    result[0..9].value    → top 10 holder balances
  Derived: sum(top10) / total_supply → top10_concentration %

GET ?module=account&action=tokentx&contractaddress={addr}&startblock=0&endblock=99999999&sort=desc
  Filter last 30 days by timestamp
  Derived: tx_count_30d → transaction count last 30 days
```

**Fallback:** If contract not on Ethereum (e.g., Solana token), skip Etherscan calls, mark `contract_verified=null`.

---

## 4. GitHub — Development Activity
**Base:** `https://api.github.com`
**Auth:** None (60 req/hour unauthenticated); add `Authorization: token {GH_TOKEN}` if available
**Rate limit:** 60/hour (unauth) / 5000/hour (auth)

### Endpoints
```
GET /repos/{owner}/{repo}
  Response fields used:
    stargazers_count       → star count
    forks_count            → fork count
    open_issues_count      → open issues
    updated_at             → last repo activity

GET /repos/{owner}/{repo}/commits?since={iso_date_30d_ago}&per_page=100
  Derived: length(response) → commit_count_30d
           response[0].commit.author.date → last_commit_date

GET /repos/{owner}/{repo}/contributors?per_page=100
  Derived: length(response) → contributor_count
```

**30d ago ISO date:** `(datetime.now() - timedelta(days=30)).isoformat() + "Z"`

**Fallback:** If no GitHub repo found, set all dev fields to `null`, skip Dev scoring dimension. Weight redistributed equally among remaining dimensions.

---

## Error Handling Strategy

| Scenario | Action |
|---|---|
| API timeout (>10s) | Retry once, then mark as `null` |
| Rate limit hit | Sleep 2s, retry once |
| 404 not found | Mark dimension as `null`, log warning |
| Missing field in response | Default to `0` or `null` per field type |

All `null` dimensions are excluded from Risk Score calculation; remaining dimensions reweighted proportionally.
