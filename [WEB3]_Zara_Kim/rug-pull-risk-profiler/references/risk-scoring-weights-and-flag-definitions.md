# Risk Scoring Weights & Flag Definitions
# rug-pull-risk-profiler — Reference

---

## Scoring Model

Base score = **100**. Subtract points per flag. Final score → tier.

### Risk Tiers

| Tier | Score Range | Label | Action |
|------|------------|-------|--------|
| SAFE | 80–100 | ✅ SAFE | Low risk, proceed with caution |
| LOW | 60–79 | 🟡 LOW RISK | Monitor, check liquidity |
| MEDIUM | 40–59 | 🟠 MEDIUM RISK | Significant red flags |
| HIGH | 20–39 | 🔴 HIGH RISK | Strong rug indicators |
| CRITICAL | 0–19 | ☠️ CRITICAL | Almost certainly a rug |

---

## Category Weights

### Category 1: Honeypot (-40 max)

| Flag | Deduction | Description |
|------|-----------|-------------|
| `is_honeypot = 1` | -40 | Contract traps buyers; cannot sell |
| `cannot_sell_all = 1` | -20 | Cannot sell 100% of holdings |
| `transfer_pausable = 1` | -15 | Owner can pause all transfers |
| `cannot_buy = 1` | -15 | Buying disabled (selective access) |
| `trading_cooldown = 1` | -10 | Artificial cooldown between trades |

> Cap at -40 total for this category.

### Category 2: Owner Control (-25 max)

| Flag | Deduction | Description |
|------|-----------|-------------|
| `can_take_back_ownership = 1` | -25 | Owner can reclaim renounced ownership |
| `owner_change_balance = 1` | -20 | Owner can modify any wallet balance |
| `hidden_owner = 1` | -15 | Contract has hidden/proxy owner |
| `selfdestruct = 1` | -10 | Contract can self-destruct (rug exit) |
| `external_call = 1` | -5 | Makes external calls (callback risk) |

> Cap at -25 total for this category.

### Category 3: Supply Risk (-20 max)

| Flag | Deduction | Description |
|------|-----------|-------------|
| `is_mintable = 1` | -20 | Owner can mint unlimited tokens |
| `slippage_modifiable = 1` | -15 | Owner can change buy/sell tax anytime |
| `personal_slippage_modifiable = 1` | -10 | Per-wallet tax manipulation |
| `anti_whale_modifiable = 1` | -5 | Max wallet limit can be changed |
| `is_anti_whale = 1` | -3 | Has whale limits (minor flag) |

> Cap at -20 total for this category.

### Category 4: Transparency (-15 max)

| Flag | Deduction | Description |
|------|-----------|-------------|
| `is_open_source = 0` | -15 | Contract NOT verified/open source |
| `is_proxy = 1` | -10 | Proxy contract (logic can be swapped) |
| `is_blacklisted = 1` | -8 | Token is on blacklists |
| `is_whitelisted = 0` | -5 | Not whitelisted on major platforms |
| `is_in_dex = 0` | -3 | Not listed on any DEX |

> Cap at -15 total for this category.

---

## All GoPlusLabs Response Fields

### Security Flags (Boolean: "0" = false, "1" = true)

```
is_open_source          — Contract source code verified on-chain
is_proxy                — Uses proxy/upgradeable pattern
is_mintable             — Owner can create new tokens
can_take_back_ownership — Previously renounced ownership can be reclaimed
owner_change_balance    — Owner can modify token balances
hidden_owner            — Real owner hidden via proxy
selfdestruct            — Has selfdestruct opcode
external_call           — Makes external contract calls
is_honeypot             — Detected honeypot (cannot sell)
transfer_pausable       — Transfers can be paused by owner
cannot_sell_all         — Cannot sell full balance
cannot_buy              — Buying restricted
trading_cooldown        — Time lock between trades
is_anti_whale           — Max wallet/tx limits
anti_whale_modifiable   — Owner can change whale limits
slippage_modifiable     — Tax rates modifiable
personal_slippage_modifiable — Per-wallet tax rates
is_blacklisted          — On blacklist registries
is_whitelisted          — On whitelist registries
is_in_dex               — Listed on DEX
```

### Numeric Fields

```
buy_tax                 — Buy tax percentage (string, e.g. "0.05" = 5%)
sell_tax                — Sell tax percentage
holder_count            — Total unique holders
total_supply            — Total token supply (raw)
lp_holder_count         — Liquidity pool token holders
lp_total_supply         — Total LP tokens
```

### Owner Info

```
owner_address           — Current contract owner
creator_address         — Original deployer
creator_balance         — Creator's token balance
owner_balance           — Owner's token balance
owner_percent           — Owner's % of total supply
```

### DEX Liquidity Info (nested array: `dex`)

```
dex[].name              — DEX name (Uniswap, PancakeSwap, etc.)
dex[].liquidity         — USD liquidity amount
dex[].pair              — Pair contract address
```

### Holder List (nested array: `holders`)

```
holders[].address       — Wallet address
holders[].balance       — Token balance (raw)
holders[].percent       — % of total supply
holders[].is_contract   — Is this a contract (not EOA)
holders[].is_locked     — Is balance locked (vesting/timelock)
holders[].tag           — Label (e.g. "LiquidityPool", "Burn")
```

---

## API Endpoints

### GoPlusLabs Token Security API

**Base URL:** `https://api.gopluslabs.io/api/v1`

**Endpoint:** `GET /token_security/{chain_id}`

**Parameters:**
```
chain_id            — Chain identifier (path param)
contract_addresses  — Token contract address (query param)
```

**Chain IDs:**
```
eth       → 1
bsc       → 56
arbitrum  → 42161
polygon   → 137
avalanche → 43114
```

**Example Request:**
```
GET https://api.gopluslabs.io/api/v1/token_security/1?contract_addresses=0xdac17f958d2ee523a2206206994597c13d831ec7
```

**Example Response:**
```json
{
  "code": 1,
  "message": "OK",
  "result": {
    "0xdac17f958d2ee523a2206206994597c13d831ec7": {
      "is_open_source": "1",
      "is_proxy": "0",
      "is_mintable": "0",
      "is_honeypot": "0",
      "buy_tax": "0",
      "sell_tax": "0",
      "holder_count": "4916982",
      "total_supply": "50000000000",
      "dex": [
        {
          "name": "Uniswap V3",
          "liquidity": "50000000",
          "pair": "0x..."
        }
      ],
      "holders": [
        {
          "address": "0x...",
          "balance": "1000000000",
          "percent": "0.02",
          "is_contract": "0",
          "is_locked": "0",
          "tag": ""
        }
      ]
    }
  }
}
```

**Auth:** No API key required (rate limit: ~30 req/min)

---

### Etherscan Token API

**Base URL:** `https://api.etherscan.io/api`

**Auth:** `ETHERSCAN_API_KEY` env var (reuse from wallet-forensics)

#### Token Holder List

```
GET https://api.etherscan.io/api
  ?module=token
  &action=tokenholderlist
  &contractaddress={addr}
  &page=1
  &offset=20
  &apikey={ETHERSCAN_API_KEY}
```

**Response:**
```json
{
  "status": "1",
  "result": [
    {
      "TokenHolderAddress": "0x...",
      "TokenHolderQuantity": "1000000000000000000"
    }
  ]
}
```

#### Token Info

```
GET https://api.etherscan.io/api
  ?module=token
  &action=tokeninfo
  &contractaddress={addr}
  &apikey={ETHERSCAN_API_KEY}
```

**Response fields:** `tokenName`, `symbol`, `totalSupply`, `divisor`, `tokenType`, `blueCheckmark`, `description`, `website`, `email`, `discord`, `twitter`

---

## Flag-to-Score Mapping Rules

### Processing Order
1. Start with base = 100
2. Apply Honeypot category (cap -40)
3. Apply Owner Control category (cap -25)
4. Apply Supply Risk category (cap -20)
5. Apply Transparency category (cap -15)
6. Floor at 0 (score cannot go negative)
7. Map to tier

### Tax Penalty (Additional)
- `buy_tax > 10%` → -5 additional
- `sell_tax > 10%` → -5 additional
- `sell_tax > 20%` → -10 additional (replaces -5)

### Concentration Penalty (from holder data)
- Top holder > 50% supply → -15
- Top 5 holders > 80% supply → -10
- Top 10 holders > 90% supply → -5

### Liquidity Bonus
- Total DEX liquidity > $1M → +5 (capped, cannot exceed 100)
- Liquidity locked → +5

---

## Quick Reference: High-Priority Red Flags

| Flag | Severity | Why Dangerous |
|------|----------|---------------|
| `is_honeypot = 1` | CRITICAL | Cannot sell = instant rug |
| `owner_change_balance = 1` | CRITICAL | Devs can drain any wallet |
| `can_take_back_ownership = 1` | HIGH | Fake renounce is common rug tactic |
| `is_mintable = 1` | HIGH | Unlimited dilution → price crash |
| `hidden_owner = 1` | HIGH | Concealed control = deliberate deception |
| `selfdestruct = 1` | HIGH | Contract can vanish with funds |
| `transfer_pausable = 1` | HIGH | Freeze all trading |
| `cannot_sell_all = 1` | HIGH | Partial honeypot |
| `is_open_source = 0` | MEDIUM | Unverified code = unknown risks |
| `slippage_modifiable = 1` | MEDIUM | Tax rug via 99% sell tax |
