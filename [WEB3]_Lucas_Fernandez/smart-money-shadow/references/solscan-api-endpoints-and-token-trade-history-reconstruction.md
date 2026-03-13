# Solscan API Endpoints & Token Trade History Reconstruction

## Solscan Public API v2

- Base URL: `https://public-api.solscan.io/v2`
- Auth: No API key required (free tier)
- Rate limit: ~10 req/min free; upgrade plan for higher limits
- Docs: https://public-api.solscan.io/docs/

## Key Endpoints

### 1. Account Token Holdings
```
GET /account/tokens?address={wallet_address}
```
Returns all SPL tokens currently held by wallet.

Response fields:
- `tokenAddress` — mint address
- `tokenAmount.uiAmount` — current balance
- `tokenSymbol`, `tokenName`

### 2. Transaction History
```
GET /account/transactions?address={wallet_address}&limit=50&offset=0
```
Returns recent transactions (swaps, transfers, etc).

### 3. SPL Token Transfers (Primary for trade history)
```
GET /account/splTransfers?address={wallet_address}&limit=100&offset=0
```
Returns SPL token in/out movements — best source for reconstructing buy/sell.

Response fields per transfer:
- `tokenAddress` — mint
- `amount` — token amount
- `changeType` — `"inc"` (received = buy) or `"dec"` (sent = sell)
- `blockTime` — unix timestamp
- `txHash`

## DexScreener API (Price & ATH Data)

Base URL: `https://api.dexscreener.com`
- No API key needed
- Rate limit: ~300 req/min

### Get token info by mint
```
GET /latest/dex/tokens/{mint_address}
```
Returns:
- `pairs[0].priceUsd` — current price
- `pairs[0].priceChange.h24` — 24h change
- `pairs[0].baseToken.name`, `symbol`

### Search by symbol
```
GET /latest/dex/search?q={symbol}
```
Useful for fallback when mint unknown.

**ATH Note:** DexScreener does not expose ATH directly.
Workaround: use `pairs[0].priceNative` history or cross-reference with Birdeye/GeckoTerminal.
For scoring, use DexScreener 24h high as ATH proxy for recent tokens.

## Helius API (Optional — Enhanced, Faster)

If `HELIUS_API_KEY` env var is set, use Helius instead of Solscan for tx history (10x faster, more reliable).

```
POST https://api.helius.xyz/v0/addresses/{address}/transactions?api-key={key}
Body: {"limit": 100, "type": "SWAP"}
```

Returns parsed swap transactions with:
- `tokenTransfers[].mint`
- `tokenTransfers[].tokenAmount`
- `tokenTransfers[].fromUserAccount` / `toUserAccount`
- `timestamp`

## Trade History Reconstruction Workflow

```python
def reconstruct_trades(wallet: str) -> list[dict]:
    """
    Step 1: Fetch SPL transfers from Solscan
    Step 2: Group by token mint
    Step 3: Match buy (inc) and sell (dec) events
    Step 4: Fetch price data from DexScreener
    Step 5: Calculate ROI per token
    """
    transfers = fetch_spl_transfers(wallet)  # GET /account/splTransfers

    # Group by token
    by_token = {}
    for tx in transfers:
        mint = tx["tokenAddress"]
        if mint not in by_token:
            by_token[mint] = {"buys": [], "sells": []}
        if tx["changeType"] == "inc":
            by_token[mint]["buys"].append(tx)
        else:
            by_token[mint]["sells"].append(tx)

    trades = []
    for mint, data in by_token.items():
        if not data["buys"]:
            continue

        price_info = fetch_dexscreener_price(mint)  # GET /latest/dex/tokens/{mint}
        if not price_info:
            continue

        avg_buy_price = estimate_avg_buy_price(data["buys"], price_info)
        exit_price = estimate_exit_price(data["sells"], price_info)
        ath_price = price_info.get("ath_proxy")  # 24h high as proxy

        trades.append({
            "token_mint": mint,
            "token_name": price_info["name"],
            "buy_price": avg_buy_price,
            "sell_price_or_current": exit_price or price_info["current_price"],
            "ath_price": ath_price or price_info["current_price"],
            "buy_timestamp": data["buys"][0]["blockTime"],
        })

    return trades
```

## Rate Limiting Strategy

```python
import time

def rate_limited_get(url: str, delay: float = 6.5) -> dict:
    """6.5s delay = ~9 req/min, safely under Solscan 10 req/min limit."""
    response = requests.get(url, timeout=15)
    time.sleep(delay)
    return response.json()
```

For batch processing multiple wallets:
- Process wallets sequentially (not parallel) to respect rate limits
- Cache responses locally: avoid re-fetching same wallet within 1h
- If 429 received: exponential backoff starting at 30s
