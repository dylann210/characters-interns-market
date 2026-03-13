## Test Results

- Test 1: PASS — Bitcoin market data fetched; JSON has price, market_cap_usd, total_volume_usd, ath_usd, exchange_count fields; exit 0
- Test 2: PASS — Graceful error "Error: Could not find coin 'xyzfaketoken123'"; exit 1
- Test 3: FAIL — Script exits 0 and saves JSON, but `tvl` field is a list (historical time series array), not a scalar. `change_7d`, `change_30d`, `category`, and `chains` are all null/empty for parent slug "aave". Required fields `tvl > 0` not verifiable as a number.
- Test 4: PARTIAL PASS — With `ETHERSCAN_API_KEY=demo` set: exit 0, contract_verified and top_holders fields returned (but all zeroed due to demo key). Without env var in non-interactive context: `input()` raises EOFError, caught by generic handler, prints unhelpful `Error: EOF when reading a line` instead of the intended "Error: Etherscan API key is required"; exit 1.
- Test 5: PASS — stars, commit_count_30d, contributor_count, last_commit_date all present; exit 0
- Test 6: FAIL — Report generation crashes with `TypeError: '>' not supported between instances of 'list' and 'int'` because `score_defi_metrics()` compares `tvl` (a list from Bug 1) against integers. Exit 1. Note: HTML generates correctly when fed valid scalar TVL data (verified with synthetic JSON).
- Test 7: PASS — With only CoinGecko data (dogecoin), report generates; 3 missing sections show "Data unavailable"; Risk Score calculated (92/100); exit 0

---

## Bugs Found

- [ ] Bug 1: `crypto-project-fetch-defillama-tvl-and-revenue.py` lines 22-32 — `fetch_protocol_tvl()` does `raw.get("tvl")` but the DeFi Llama `/protocol/{slug}` endpoint returns `tvl` as a historical time-series array (`[{"date": ..., "totalLiquidityUSD": ...}, ...]`), never a scalar. Fields `tvlPrevDay`, `change_1d`, `change_7d`, `change_30d` do not exist as top-level keys in the API response either (all return `None`). The script saves a broken JSON with `tvl` as a massive list and all change fields as null. The correct current TVL is `raw["tvl"][-1]["totalLiquidityUSD"]` (last element of the array).

- [ ] Bug 2: `crypto-project-generate-html-due-diligence-report.py` line 92 — `score_defi_metrics()` does `tvl = dl.get("tvl") or 0` then `if tvl > 100_000_000` — crashes with `TypeError: '>' not supported between instances of 'list' and 'int'` when `tvl` is the list produced by Bug 1. No type guard on the `tvl` value.

- [ ] Bug 3: `crypto-project-fetch-etherscan-contract-and-holders.py` lines 16-24 — `get_api_key()` falls back to `input()` when `ETHERSCAN_API_KEY` env var is absent. In non-interactive contexts (pipelines, scripted calls), `input()` raises `EOFError` which bypasses the `sys.exit(1)` in `get_api_key()` and is instead caught by the outer `except Exception as e` handler (line 181), printing the unhelpful message `Error: EOF when reading a line` rather than the intended `Error: Etherscan API key is required`.

- [ ] Bug 4: `crypto-project-fetch-coingecko-market-data.py` line 124, `crypto-project-fetch-defillama-tvl-and-revenue.py` line 87, `crypto-project-fetch-etherscan-contract-and-holders.py` line 164 — `fetched_at` timestamp is malformed: `datetime.now(timezone.utc).isoformat() + "Z"` produces `2026-03-12T07:22:39.313516+00:00Z` — the `+00:00` offset and trailing `Z` are both present, which is invalid ISO 8601 (should be one or the other).

---

## Unresolved Questions

- Test 4 used `ETHERSCAN_API_KEY=demo` (invalid key) so contract_verified=False and empty holders are expected API responses, not bugs. Cannot confirm real holder data without a valid key.
- DeFi Llama API response for "aave" (parent) has `chains: []` and `category: null` — unclear if this is expected for parent protocols vs child slugs like "aave-v3".
