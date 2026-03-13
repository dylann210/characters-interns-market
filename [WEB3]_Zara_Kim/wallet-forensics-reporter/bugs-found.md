## Test Results

- **Test 1: FAIL** — No ETHERSCAN_API_KEY in env; script falls back to interactive `input()` which blocks in CI/non-interactive contexts. Running with deprecated demo key (`YourApiKeyToken`): Etherscan V1 API returns `"status":"0","message":"NOTOK"` (V1 deprecated), but script exits 0 and saves a JSON with 0 balance + 0 txs — no error raised. Existing `output/wallet_0xd8da6b_raw.json` is **mock/fabricated data** (tx hashes are `0xabc1`, `0xabc2`; addresses are `0x1111...`), not real Etherscan data.
- **Test 2: PASS** — Invalid address `0xinvalid` correctly rejected: prints error to stderr, exits code 1.
- **Test 3: PASS** — Analyze script processes mock raw JSON correctly. All metrics computed (wallet age, tx count, top counterparties, risk score 75/100). Exit code 0.
- **Test 4: PASS** — Full pipeline fetch→analyze→generate succeeds (on mock data). HTML file `output/wallet_0xd8da6b_report.html` generated (8443 bytes), all 5 sections present, valid `<!DOCTYPE html>`.
- **Test 5: PASS** — Empty wallet (`[]` txs) analyzed without crash. Report generated with "Data unavailable" and "No tokens held" messages. Exit code 0.

---

## Bugs Found

- [ ] **Bug 1:** `wallet-forensics-fetch-etherscan-data.py` — Etherscan V1 API is deprecated. Endpoint returns `{"status":"0","message":"NOTOK","result":"You are using a deprecated V1 endpoint..."}`. `fetch_balance` silently falls back to `"0"` when status≠"1". `fetch_paginated` prints "no data found" but does **not** raise an error or set non-zero exit code. Script exits 0 with 0 txs — caller has no way to detect failure.

- [ ] **Bug 2:** `wallet-forensics-fetch-etherscan-data.py` — No validation that fetched data is non-empty after fetch. Script exits 0 and writes a "successful" JSON even when balance=0 and all tx arrays are empty due to API failure. Should check and exit 1 if all data is zero/empty for a known active address.

- [ ] **Bug 3:** `output/wallet_0xd8da6b_raw.json` — Pre-committed output file contains fabricated/mock data (tx hashes `0xabc1`/`0xabc2`, counterparty addresses `0x1111...`/`0x2222...`, balance exactly `4.2 ETH`). Gives false impression that the fetch pipeline was successfully tested against live Etherscan API.

- [ ] **Bug 4:** `wallet-forensics-fetch-etherscan-data.py` — When `ETHERSCAN_API_KEY` env var is unset, script calls `input()` interactively. Blocks in CI, Docker, or piped execution. Should require env var only (no interactive fallback), or make interactive fallback explicit and documented.

- [ ] **Bug 5:** `wallet-forensics-analyze-transactions.py` — `compute_wallet_age()` uses `max(1, age_days // 30)` for months when txlist is non-empty. A wallet 1 day old is reported as "1 month" — inflates the denominator in `activity_frequency_per_month` calculation, making new wallets appear less active than they are.

- [ ] **Bug 6:** `wallet-forensics-analyze-transactions.py` — Empty wallet (0 txs, 0 balance) scores `100/100 — Low Risk`. An empty/new wallet has no history and should not be classified as "Low Risk"; should return `"N/A"` or `"Insufficient Data"` tier instead.

- [ ] **Bug 7:** `wallet-forensics-generate-html-report.py` — No explicit "no transactions" message for empty wallets. Transaction Timeline and Top Counterparties sections show generic "Data unavailable" text. A clearer "No transactions found" message would improve UX for empty-wallet reports.
