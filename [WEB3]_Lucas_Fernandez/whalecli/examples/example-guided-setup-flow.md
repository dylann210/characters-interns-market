# Example: Guided Setup Flow

This example shows a new user's first interaction with the WhaleCLI skill — the mandatory API key setup gate before any analysis can begin.

---

## Conversation

**User:**
> Sếp muốn theo dõi cá mập ETH đang làm gì, scan giúp sếp đi

**AI (internal check — runs silently):**
```bash
whalecli config show
```
```
api.etherscan_api_key: (empty)
```

**AI:**
> Để sử dụng radar Cá Mập, sếp cần có API Key của Etherscan (miễn phí). Sếp vui lòng dùng 1 email phụ/rác đăng ký tài khoản tại etherscan.io, tạo API Key rồi dán vào khung chat này để em cài đặt nhé. Em cam kết chỉ lưu trên máy sếp!

---

**User:**
> Ok đây: YourEtherscanApiKeyToken

**AI (runs configuration command):**
```bash
whalecli config set api.etherscan_api_key YourEtherscanApiKeyToken
```
```
✓ Config updated: api.etherscan_api_key
```

**AI (confirms the key is saved):**
```bash
whalecli config show
```
```
api.etherscan_api_key: YourEtherscanApiKeyToken
chain:                 ETH
default_threshold:     70
default_hours:         4
```

**AI:**
> API Key đã cài đặt xong. Radar Cá Mập sẵn sàng phục vụ sếp! 🦈
>
> Sếp muốn scan ngay không? Em có thể quét 4 giờ gần nhất trên ETH với ngưỡng điểm 70+ để lọc những ví thực sự đáng chú ý.

---

## Key Behaviors Illustrated

- **Gate enforcement:** The AI never skips setup, even when the user's intent is clear ("scan giúp sếp đi"). It checks config first and stops cold when the key is missing.
- **Burner email advice:** The AI proactively recommends using a secondary/disposable email for the Etherscan account — protecting user privacy.
- **On-device storage promise:** The AI explicitly reassures the user that the key stays local (`chỉ lưu trên máy sếp`), building trust.
- **Auto-configuration:** The AI handles the `config set` command itself — the user only pastes the key; no manual CLI needed.
- **Verification step:** After setting the key, the AI runs `config show` to confirm the value is stored before proceeding.
- **Smooth handoff:** Once setup is complete, the AI immediately offers to proceed with the original request.
