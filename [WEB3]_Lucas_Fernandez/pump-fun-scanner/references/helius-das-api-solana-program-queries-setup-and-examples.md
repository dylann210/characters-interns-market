# Helius DAS API — Solana Program Queries: Setup & Examples

## Registration
1. Go to https://dev.helius.xyz
2. Sign up free (no credit card)
3. Create a new project → copy API key
4. Free tier: **100,000 credits/day** (most RPC calls = 1 credit)

---

## Base URL
```
https://mainnet.helius-rpc.com/?api-key={HELIUS_API_KEY}
```

All requests: `POST`, `Content-Type: application/json`

---

## Relevant Methods for pump.fun Scanning

### 1. getSignaturesForAddress — recent program activity
Fetch latest transactions involving the pump.fun program to detect new launches.

```python
import requests

def get_recent_pumpfun_txns(api_key: str, limit: int = 100) -> list:
    PUMP_PROGRAM = "6EF8rrecthR5Dkzon8Nwu78hRvfCKubJ14M5uBEwF6P"
    payload = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": "getSignaturesForAddress",
        "params": [PUMP_PROGRAM, {"limit": limit, "commitment": "confirmed"}]
    }
    r = requests.post(
        f"https://mainnet.helius-rpc.com/?api-key={api_key}",
        json=payload, timeout=15
    )
    r.raise_for_status()
    return r.json().get("result", [])
```

Response per item: `{ "signature": "...", "slot": 123, "blockTime": 1700000000, "err": null }`

---

### 2. getTransaction — parse transaction details
Decode a specific tx to extract mint address and instruction type.

```python
def get_transaction(api_key: str, signature: str) -> dict:
    payload = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": "getTransaction",
        "params": [signature, {"encoding": "jsonParsed", "maxSupportedTransactionVersion": 0}]
    }
    r = requests.post(
        f"https://mainnet.helius-rpc.com/?api-key={api_key}",
        json=payload, timeout=15
    )
    r.raise_for_status()
    return r.json().get("result", {})
```

---

### 3. getTokenAccounts — holder distribution
Count holders and top concentration for a given mint.

```python
def get_token_accounts(api_key: str, mint: str, limit: int = 100) -> list:
    payload = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": "getTokenAccounts",
        "params": {
            "mint": mint,
            "limit": limit,
            "options": {"showZeroBalance": False}
        }
    }
    r = requests.post(
        f"https://mainnet.helius-rpc.com/?api-key={api_key}",
        json=payload, timeout=15
    )
    r.raise_for_status()
    return r.json().get("result", {}).get("token_accounts", [])
```

Response per account: `{ "address": "...", "owner": "...", "amount": "1000000", "decimals": 6 }`

---

### 4. searchAssets — creator wallet token history
Find all tokens ever deployed by a creator address.

```python
def get_creator_tokens(api_key: str, creator_wallet: str) -> list:
    payload = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": "searchAssets",
        "params": {
            "creatorAddress": creator_wallet,
            "tokenType": "fungible",
            "page": 1,
            "limit": 100
        }
    }
    r = requests.post(
        f"https://mainnet.helius-rpc.com/?api-key={api_key}",
        json=payload, timeout=15
    )
    r.raise_for_status()
    return r.json().get("result", {}).get("items", [])
```

---

## Rate Limits & Best Practices

| Tier | Credits/day | Notes |
|------|-------------|-------|
| Free | 100,000 | Resets daily at midnight UTC |
| Starter | 1M | ~$10/mo |

**Cost per call:**
- Standard RPC (`getSignaturesForAddress`, `getTransaction`): 1 credit
- DAS methods (`searchAssets`, `getTokenAccounts`): 1-5 credits
- Avoid calling `getTransaction` for every signature — filter by blockTime first

**Batching:** Use `getMultipleAccounts` where possible to reduce round trips.

**Caching strategy:**
```python
# Cache creator reputation results (changes slowly)
CACHE_TTL = {
    "creator_tokens": 3600,   # 1 hour
    "token_holders": 300,     # 5 min
    "bonding_curve": 60,      # 1 min (changes fast)
}
```

---

## Error Handling

```python
import time

def helius_request_with_retry(api_key: str, payload: dict, max_retries: int = 3) -> dict:
    url = f"https://mainnet.helius-rpc.com/?api-key={api_key}"
    for attempt in range(max_retries):
        try:
            r = requests.post(url, json=payload, timeout=15)
            if r.status_code == 429:
                # Rate limited — wait and retry
                time.sleep(2 ** attempt)
                continue
            r.raise_for_status()
            result = r.json()
            if "error" in result:
                raise ValueError(f"RPC error: {result['error']}")
            return result
        except requests.Timeout:
            if attempt == max_retries - 1:
                raise
            time.sleep(1)
    return {}
```

Common errors:
- `429 Too Many Requests` → back off exponentially
- `{"error": {"code": -32600}}` → invalid request format
- `{"error": {"code": -32009}}` → slot not found (use `confirmed` not `finalized`)
- Connection timeout → retry with 15s timeout (Solana RPC can be slow)
