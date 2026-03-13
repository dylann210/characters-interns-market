# Etherscan API Endpoints & Data Mapping

Base URL: `https://api.etherscan.io/api`
Auth: `&apikey={ETHERSCAN_API_KEY}` (reuse from whalecli env)
Rate limit: 5 calls/sec free tier → sleep 0.25s between calls

---

## Endpoints

### 1. ETH Balance
```
GET ?module=account&action=balance&address={addr}&tag=latest
```
Response: `{ result: "1234567890000000000" }` (wei)
Map to: ETH balance = int(result) / 1e18

### 2. Normal Transactions
```
GET ?module=account&action=txlist&address={addr}&startblock=0&endblock=99999999&sort=asc&page=1&offset=10000
```
Key fields: `hash`, `from`, `to`, `value` (wei), `timeStamp` (unix), `gasUsed`, `isError`
Map to: transaction timeline, counterparty analysis, fund flow

### 3. ERC-20 Token Transfers
```
GET ?module=account&action=tokentx&address={addr}&page=1&offset=10000&sort=asc
```
Key fields: `tokenName`, `tokenSymbol`, `contractAddress`, `value`, `tokenDecimal`, `from`, `to`, `timeStamp`
Map to: token holdings, diversity score, transfer history

### 4. NFT Transfers (ERC-721)
```
GET ?module=account&action=tokennfttx&address={addr}&page=1&offset=10000&sort=asc
```
Key fields: `tokenName`, `tokenID`, `contractAddress`, `from`, `to`, `timeStamp`
Map to: NFT activity section (optional enrichment)

### 5. Internal Transactions
```
GET ?module=account&action=txlistinternal&address={addr}&page=1&offset=10000&sort=asc
```
Key fields: `from`, `to`, `value`, `type` (call/delegatecall), `timeStamp`
Map to: DeFi protocol interactions, contract call patterns

---

## Data Mapping Summary

| Endpoint     | Primary Use                        | Secondary Use               |
|--------------|------------------------------------|-----------------------------|
| balance      | Current ETH holdings               | Risk: large dormant balance |
| txlist       | Timeline, tx count, wallet age     | Counterparty fund flow      |
| tokentx      | Token holdings, diversity score    | Mixer detection via contract|
| tokennfttx   | NFT activity                       | Wash trade loop detection   |
| txlistinternal | DeFi interactions               | Contract approval tracking  |

---

## Pagination Strategy
- Default: `page=1&offset=10000` (max per request)
- If result count == 10000 → fetch `page=2`, continue until count < 10000
- Max practical limit: 5 pages (50k txs) to stay within rate limit budget

## Error Handling
- `status: "0"` + `message: "No transactions found"` → empty wallet, not error
- `status: "0"` + `message: "NOTOK"` → invalid address or API error → display "Data unavailable"
- API timeout (>10s) → retry once, then fallback to "Data unavailable" in report
- Invalid Ethereum address (not 0x + 40 hex) → validate before API call, return error early
