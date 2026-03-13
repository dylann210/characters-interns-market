# WhaleCLI — On-Chain Whale Wallet Tracker

Track whale wallet activity on Ethereum and other chains. Score wallets, detect accumulation/distribution patterns, and stream real-time alerts — all via a single CLI.

**Scope:** Analysis and alerting only. No trade execution.

---

## Installation

### For Developers / Host (Server Admin)

> **CRITICAL:** `whalecli` must be pre-installed in the server/environment **before** shipping to end-users. The AI Agent cannot install it on-the-fly.

**Requirement:** Python environment with `uv` available.

```bash
uv pip install whalecli
```

**Verify installation:**

```bash
whalecli --version
```

The binary must be accessible in `$PATH` for the agent to invoke it. No further configuration is required from the dev side — the end-user's API key is set at runtime.

---

### For End-Users

**Zero setup required.** The AI Agent handles everything automatically.

When you activate the WhaleCLI skill for the first time, the Agent will prompt you:

> *"Để sử dụng radar Cá Mập, sếp cần có API Key của Etherscan (miễn phí). Sếp vui lòng dùng 1 email phụ/rác đăng ký tài khoản tại etherscan.io, tạo API Key rồi dán vào khung chat này để em cài đặt nhé. Em cam kết chỉ lưu trên máy sếp!"*

**What you do:**
1. Get a free API key at [etherscan.io](https://etherscan.io) (free account, takes ~2 minutes).
2. Paste the key into the chat.
3. The Agent stores it locally on your machine and confirms: *"Radar Cá Mập sẵn sàng phục vụ sếp!"*

Your key is **never sent anywhere except Etherscan** — it is stored locally in the `whalecli` config file on your device.

---

## How It Works — The 4-Dimension Scoring System

Every wallet is scored 0–100 using four independent signals. The Agent translates raw scores into plain-language analysis — you never see raw JSON.

| Dimension | Max Points | What It Measures |
|-----------|-----------|-----------------|
| **Net Flow** | 40 | USD net inflow/outflow, scaled logarithmically and weighted by wallet age |
| **Velocity** | 25 | Current transaction activity vs. the wallet's own 30-day baseline |
| **Correlation** | 20 | Agreement with peer wallets (minimum 2 peers required) — herd behavior detection |
| **Exchange Flow** | 15 | Whether funds are moving to/from known CEX addresses in the registry |

### Score Interpretation

| Score | Signal | What the Agent Says |
|-------|--------|-------------------|
| 80–100 | Strong whale signal | Urgent alert — major accumulation or distribution in progress |
| 60–79 | Moderate activity | Worth monitoring — elevated but unconfirmed |
| 40–59 | Low / noise | Not actionable |
| 0–39 | Minimal | Ignored |

### Direction Values

| Direction | Meaning |
|-----------|---------|
| `accumulating` | Net inflow — bullish signal |
| `distributing` | Net outflow — bearish signal (watch for dumps) |
| `neutral` | No significant directional bias |

---

## Key Commands

```bash
# One-shot scan (last 4 hours, ETH, score threshold 70)
whalecli scan --chain ETH --hours 4 --threshold 70 --format json

# Real-time streaming (poll every 60s)
whalecli stream --chain ETH --interval 60 --threshold 70

# Manage tracked wallets
whalecli wallet add 0x... --label "whale1" --chain ETH
whalecli wallet list

# View/update configuration
whalecli config show
whalecli config set api.etherscan_api_key YOUR_KEY
```

Full command reference: [`references/cli-commands-and-agent-integration-pattern.md`](references/cli-commands-and-agent-integration-pattern.md)

---

## References

- [`references/whalecli-scoring-algorithm-dimensions-and-exit-codes.md`](references/whalecli-scoring-algorithm-dimensions-and-exit-codes.md) — Scoring dimensions and exit codes
- [`references/cli-commands-and-agent-integration-pattern.md`](references/cli-commands-and-agent-integration-pattern.md) — Full CLI reference and agent integration pattern
- [`SKILL.md`](SKILL.md) — Agent skill configuration
