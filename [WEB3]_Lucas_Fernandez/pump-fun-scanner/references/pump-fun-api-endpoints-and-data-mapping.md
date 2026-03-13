# pump.fun API Endpoints & Data Mapping

## pump.fun Program ID
```
6EF8rrecthR5Dkzon8Nwu78hRvfCKubJ14M5uBEwF6P
```

---

## Primary: Helius DAS API

**Endpoint:** `https://mainnet.helius-rpc.com/?api-key={HELIUS_API_KEY}`
**Free tier:** 100K requests/day — no credit card needed
**Register:** https://dev.helius.xyz

### Key RPC Methods

#### getAssetsByAuthority — find tokens by program authority
```json
POST https://mainnet.helius-rpc.com/?api-key={KEY}
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "getAssetsByAuthority",
  "params": {
    "authorityAddress": "6EF8rrecthR5Dkzon8Nwu78hRvfCKubJ14M5uBEwF6P",
    "page": 1,
    "limit": 100
  }
}
```
Response fields: `id` (mint address), `content.metadata` (name, symbol), `authorities`, `ownership`

#### getSignaturesForAddress — get recent transactions for pump.fun program
```json
POST https://mainnet.helius-rpc.com/?api-key={KEY}
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "getSignaturesForAddress",
  "params": [
    "6EF8rrecthR5Dkzon8Nwu78hRvfCKubJ14M5uBEwF6P",
    { "limit": 100, "commitment": "confirmed" }
  ]
}
```

#### searchAssets — filter tokens by criteria
```json
POST https://mainnet.helius-rpc.com/?api-key={KEY}
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "searchAssets",
  "params": {
    "ownerAddress": "{CREATOR_WALLET}",
    "tokenType": "fungible",
    "page": 1,
    "limit": 50
  }
}
```

---

## Secondary: pump.fun Frontend API (metadata only)

**Base URL:** `https://frontend-api.pump.fun`
**⚠️ WARNING:** Unofficial API — no SLA, may change without notice. Use only for metadata enrichment.
**Rate limit:** ~60 req/min (estimated, not documented)

### Endpoints

#### GET /coins — recent launches
```
GET https://frontend-api.pump.fun/coins?offset=0&limit=50&sort=created_timestamp&order=DESC&includeNsfw=false
```
Response fields per coin:
- `mint` — token mint address
- `name`, `symbol`, `description`, `image_uri`
- `created_timestamp` — Unix ms
- `creator` — creator wallet address
- `market_cap` — current market cap in SOL
- `usd_market_cap`
- `bonding_curve` — bonding curve account address
- `associated_bonding_curve`
- `virtual_sol_reserves`, `virtual_token_reserves` — for curve % calc
- `complete` — boolean: graduated to Raydium?
- `raydium_pool` — pool address (null if not graduated)
- `king_of_the_hill_timestamp` — null if not reached

#### GET /coins/{mint} — token detail
```
GET https://frontend-api.pump.fun/coins/{MINT_ADDRESS}
```
All fields above + `total_supply`, `website`, `twitter`, `telegram`

#### GET /coins/{mint}/trades — recent trades
```
GET https://frontend-api.pump.fun/coins/{MINT_ADDRESS}/trades?limit=200&minimumSize=0
```
Response fields per trade:
- `signature` — tx signature
- `mint`
- `sol_amount`, `token_amount`
- `is_buy` — boolean
- `user` — buyer/seller wallet
- `timestamp`

---

## Fallback: DexScreener API (post-graduation only)

**Use when:** `complete == true` AND `raydium_pool != null`
```
GET https://api.dexscreener.com/latest/dex/tokens/{MINT_ADDRESS}
```
Returns price, volume, liquidity, 24h change.

---

## Data Mapping Table

| Field | Source | Purpose |
|-------|--------|---------|
| Bonding curve % | pump.fun API (`virtual_sol_reserves`) | Graduation proximity |
| Creator address | pump.fun API (`creator`) | Input for reputation scoring |
| Creator token history | Helius `searchAssets` | Count prior deploys |
| Holder count | Helius `getTokenAccounts` | Distribution analysis |
| Top holder % | Helius token accounts | Whale concentration check |
| Trade velocity | pump.fun `/trades` | Momentum scoring |
| Unique buyers | pump.fun `/trades` (dedupe `user`) | Buy pressure quality |
| Name/symbol | pump.fun API | Copy-cat red flag check |
| Post-graduation price | DexScreener | Exit reference (out of scope) |

---

## Bonding Curve Progress Calculation
```python
# virtual reserves approach
sol_in_curve = virtual_sol_reserves / 1e9  # lamports to SOL
# pump.fun graduation threshold ~85 SOL
graduation_pct = min((sol_in_curve / 85.0) * 100, 100)
```
Note: graduation threshold may vary (~79-85 SOL range observed). Treat as approximation.
