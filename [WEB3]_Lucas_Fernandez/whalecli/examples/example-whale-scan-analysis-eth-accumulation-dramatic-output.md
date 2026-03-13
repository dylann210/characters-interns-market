# Example: Whale Scan Analysis — ETH Accumulation

This example shows what happens when a user asks whether whales are accumulating ETH. The AI runs `whalecli scan`, parses the raw JSON internally, and delivers a dramatic, human-readable analysis without ever dumping raw data to the user.

---

## Conversation

**User:**
> Cá mập đang gom ETH không vậy?

**AI (internal — runs scan silently):**
```bash
whalecli scan --chain ETH --hours 4 --threshold 70 --format json
```

**Raw JSON output (never shown to user):**
```json
{
  "scan_id": "scan_20260309_1217_x9k2",
  "chain": "ETH",
  "window_hours": 4,
  "wallets": [
    {
      "address": "0xd8dA6BF26964aF9D7eEd9e03E53415D37aA96045",
      "label": "vitalik.eth",
      "score": 88,
      "direction": "accumulating",
      "score_breakdown": {
        "net_flow": 38,
        "velocity": 22,
        "correlation": 17,
        "exchange_flow": 11
      },
      "net_flow_usd": 23500000,
      "tx_count": 18
    },
    {
      "address": "0x47ac0Fb4F2D84898e4D9E7b4DaB3C24507a6D503",
      "label": "Binance Hot Wallet #7",
      "score": 74,
      "direction": "accumulating",
      "score_breakdown": {
        "net_flow": 30,
        "velocity": 18,
        "correlation": 14,
        "exchange_flow": 12
      },
      "net_flow_usd": 9800000,
      "tx_count": 7
    },
    {
      "address": "0x3cD751E6b0078Be393132286c442345e5DC49699",
      "label": "Unknown Whale #3",
      "score": 71,
      "direction": "distributing",
      "score_breakdown": {
        "net_flow": 28,
        "velocity": 16,
        "correlation": 12,
        "exchange_flow": 15
      },
      "net_flow_usd": -4200000,
      "tx_count": 5
    }
  ],
  "summary": {
    "total_wallets": 3,
    "accumulating": 2,
    "distributing": 1,
    "neutral": 0,
    "avg_score": 77.7
  },
  "alerts_triggered": 3
}
```

---

**AI (translated analysis — what the user actually sees):**

---

### 🦈 Báo Cáo Radar Cá Mập — ETH / 4 giờ gần nhất

---

**📊 Tổng quan**
Phát hiện **3 ví cá mập** hoạt động mạnh trong 4 giờ qua. Xu hướng chủ đạo: **GOM HÀNG**. Điểm trung bình của các ví: **77.7/100** — tín hiệu rõ ràng, không phải nhiễu.

---

**🔥 Top Ví Nổi Bật**

**#1 — vitalik.eth** `0xd8dA...6045`
Điểm: **88/100** — Tín hiệu KHỦNG 🚨

| Chiều kích | Điểm | Ý nghĩa |
|---|---|---|
| Net Flow | 38/40 | Dòng tiền vào $23.5M trong 4 giờ — gần tối đa thang đo |
| Velocity | 22/25 | Tốc độ giao dịch tăng đột biến so với 30 ngày qua |
| Correlation | 17/20 | Các ví cùng nhóm cũng đang di chuyển cùng hướng |
| Exchange Flow | 11/15 | Rút ETH từ sàn CEX ra ví lạnh — tín hiệu hold dài hạn |

> **Phân tích:** Ví này đang GOM HÀNG KHỦNG với $23.5M ETH trong vỏn vẹn 4 giờ. Velocity gần đỉnh cho thấy đây không phải hoạt động bình thường — có thể là positioning trước một sự kiện lớn. Correlation 17/20 nghĩa là ít nhất 2 ví "đồng hành" khác cũng đang gom theo cùng hướng. Exchange flow dương cho thấy ETH đang rời sàn — cực kỳ bullish. **Theo dõi sát ví này!**

---

**#2 — Binance Hot Wallet #7** `0x47ac...3503`
Điểm: **74/100** — Đáng để mắt 👀

| Chiều kích | Điểm | Ý nghĩa |
|---|---|---|
| Net Flow | 30/40 | Dòng tiền vào $9.8M — solid nhưng không đột biến |
| Velocity | 18/25 | Hoạt động trên mức bình thường |
| Correlation | 14/20 | Có sự đồng thuận hướng với peers |
| Exchange Flow | 12/15 | ETH đang chảy ra khỏi sàn |

> **Phân tích:** Binance hot wallet rút ETH ra ngoài — điều này bất thường. Khi tiền rời sàn tập trung, nguồn cung trên thị trường giảm. Có dấu hiệu hoạt động tích cực, nên theo dõi thêm.

---

**#3 — Unknown Whale #3** `0x3cD7...9699`
Điểm: **71/100** — Kẻ bán lén ⚠️

> **Phân tích:** Ví này đang **XẢ HÀNG** — $4.2M ETH chảy ra, có khả năng đẩy vào sàn. Exchange flow 15/15 gần tối đa, báo hiệu ETH đang vào sàn CEX để bán. Tuy nhiên tỷ lệ 2 ví gom vs 1 ví xả — **phe bull đang áp đảo.**

---

**🎯 Tín Hiệu Chung: BULLISH**

Tỷ lệ gom/xả: **2:1**. Tổng dòng tiền vào ròng: **+$29.1M** trong 4 giờ. Hai ví điểm cao nhất đều đang rút ETH ra khỏi sàn — nguồn cung đang co lại.

---

**⚡ Khuyến Nghị**

Cá mập đang gom, tín hiệu tích cực. Ví `vitalik.eth` với điểm 88 và $23.5M net flow là tín hiệu mạnh nhất — loại hoạt động này thường đi trước một đợt tăng. Sếp muốn em bật stream real-time để theo dõi tiếp không? Chỉ cần nói một tiếng là em canh 24/7 cho sếp.

---

## Key Behaviors Illustrated

- **No raw JSON exposed:** The AI absorbs all JSON internally and outputs only human-readable analysis.
- **4-dimensional score breakdown:** Each wallet's score is explained across all four dimensions (Net Flow, Velocity, Correlation, Exchange Flow) with specific point values and plain-language meaning.
- **Dramatic degen tone:** Language is colorful, urgent, and personality-driven — matching the Vietnamese degen analyst persona defined in SKILL.md.
- **Direction interpretation:** `accumulating` → bullish framing; `distributing` → bearish warning with "xả lén" (sneaky selling) language.
- **Score tier respect:** 88 gets urgent/dramatic treatment; 74 gets advisory tone; 71 distributing gets a warning flag — all matching the score interpretation table.
- **Actionable close:** The analysis ends with a concrete next step offer (stream monitoring), not just a data dump.
