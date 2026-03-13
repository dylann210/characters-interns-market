# Example: Shopee VN Product Gap Analysis — State Save + Compare Mode (Two Sessions)

**Scenario:** Vietnamese seller analyzes a competitor product on Shopee. Returns 1 month later to compare trends.

---

## SESSION 1 — First Run

### Conversation

**User:** Phân tích điểm yếu của sản phẩm này trên Shopee: https://shopee.vn/Tai-nghe-Bluetooth-XYZ-Pro-i.123456.789012

---

**Character:**
> URL detected → **Shopee VN** (shopee.vn). Platform resolved automatically.

**Character (Intake Q2):**
> Bạn có muốn so sánh với sản phẩm đối thủ khác không?

**User:** Không, phân tích cái này thôi

---

**Character:**
> Intake complete. Mode: **DIRECT** | Platform: **Shopee VN** | shopid: 123456 | itemid: 789012
> Đang fetch 200 reviews 1–2 sao...

---

### Execution

```bash
python3 skill_new/review-gap-analyzer/scripts/fetch-shopee-product-reviews-via-public-api.py \
  --url "https://shopee.vn/Tai-nghe-Bluetooth-XYZ-Pro-i.123456.789012" \
  --limit 200 --stars 1,2
```

**Fetched:** 156 reviews | **Confidence:** HIGH (≥ 100 reviews)

---

### Output

```markdown
## Gap Analysis: XYZ Pro Bluetooth Earbuds on Shopee VN
**Date:** 2026-02-08 | **Reviews analyzed:** 156 | **Competitors:** XYZ Pro

✅ Confidence: HIGH — 156 reviews analyzed.

---

### Gap #1: Pin yếu hơn quảng cáo — Score: 8.9/10
**Frequency:** 62 reviews (39.7%)
**Category:** core_functionality
**Evidence quotes:**
- "Quảng cáo 8 tiếng, thực tế được 4 tiếng là hết pin"
- "Pin xuống nhanh kinh khủng, mua được 2 tuần đã phải sạc 2 lần/ngày"
- "Mô tả ghi 8h nhưng tôi dùng tầm 3-4h là báo pin thấp rồi"
**Product Opportunity:** Honest battery specs with lab-tested data; or improve battery hardware
**Messaging Angle:** "Pin thực tế 6+ giờ — cam kết đúng như quảng cáo, có kiểm chứng"

---

### Gap #2: Kết nối Bluetooth không ổn định — Score: 7.6/10
**Frequency:** 48 reviews (30.8%)
**Category:** core_functionality
**Evidence quotes:**
- "Nghe được 10 phút lại bị ngắt kết nối, rất bực"
- "Đứng cách điện thoại 2m là drop liên tục"
- "Kết nối Bluetooth 5.0 nhưng hay bị lag hơn tai nghe cũ Bluetooth 4.2"
**Product Opportunity:** Firmware fix for Bluetooth stability; tighter range spec disclosure
**Messaging Angle:** "Kết nối ổn định trong bán kính 10m — không ngắt giữa chừng"

---

### Gap #3: Hộp đựng tai nghe dễ vỡ — Score: 6.4/10
**Frequency:** 31 reviews (19.9%)
**Category:** quality_durability
**Evidence quotes:**
- "Hộp sạc bị nứt sau 3 tuần dùng, chỉ để trong túi quần thôi"
- "Bản lề hộp yếu, mở đóng nhiều là lung lay hết"
- "Chất liệu hộp trông đẹp nhưng thực tế rất giòn"
**Product Opportunity:** Upgrade case material; add drop-test certification in listing
**Messaging Angle:** "Hộp sạc chịu lực — thiết kế bền cho người năng động"

---

### Gap #4: Micro kém khi gọi điện — Score: 5.8/10
**Frequency:** 26 reviews (16.7%)
**Category:** core_functionality
**Evidence quotes:**
- "Nghe nhạc ok nhưng gọi điện bên kia kêu không nghe rõ"
- "Mic nhỏ tiếng lắm, phải la to bên kia mới nghe"
- "Không dùng được để họp online, mic quá tệ"
**Product Opportunity:** Mic upgrade or clearer positioning as music-only earbuds
**Messaging Angle:** "Mic AI khử ồn — rõ tiếng dù gọi ở nơi ồn ào"

---

### Strategic Summary
**Universal gaps:** Pin yếu hơn quảng cáo, kết nối không ổn định
**Quick wins:** Cập nhật mô tả pin thực tế, cải thiện firmware Bluetooth
**Messaging priority:**
1. Honest battery life (counter top complaint)
2. Bluetooth stability promise
3. Durable case materials
```

---

### Save to State

```bash
python3 skill_new/review-gap-analyzer/scripts/save-gap-analysis-results-by-product-category.py \
  --category "wireless-earbuds-shopee-vn" \
  --data '{
    "date": "2026-02-08",
    "platform": "shopee",
    "competitors": ["XYZ Pro"],
    "review_count": 156,
    "confidence": "HIGH",
    "gaps": [
      {"theme": "Pin yếu hơn quảng cáo", "score": 8.9, ...},
      {"theme": "Kết nối Bluetooth không ổn định", "score": 7.6, ...},
      {"theme": "Hộp đựng tai nghe dễ vỡ", "score": 6.4, ...},
      {"theme": "Micro kém khi gọi điện", "score": 5.8, ...}
    ]
  }'
```

**State entry created:** `wireless-earbuds-shopee-vn` → baseline saved.

---
---

## SESSION 2 — 1 Month Later (COMPARE Mode)

### Conversation

**User:** So sánh với lần phân tích trước

---

**Character:**
> Found existing analysis for **wireless-earbuds-shopee-vn** (baseline: 2026-02-08).
> Mode: **COMPARE** — loading history and running fresh fetch...

---

### Execution

```bash
# Step 1: Load history
python3 skill_new/review-gap-analyzer/scripts/load-gap-analysis-history-by-product-category.py \
  --category "wireless-earbuds-shopee-vn" --mode compare

# Step 2: Fresh fetch for latest data
python3 skill_new/review-gap-analyzer/scripts/fetch-shopee-product-reviews-via-public-api.py \
  --url "https://shopee.vn/Tai-nghe-Bluetooth-XYZ-Pro-i.123456.789012" \
  --limit 200 --stars 1,2
```

---

### COMPARE Output

```markdown
## Gap Trend Report: wireless-earbuds-shopee-vn — 2026-02-08 → 2026-03-10

| Gap Theme | Baseline Score | Latest Score | Delta | Status |
|-----------|---------------|--------------|-------|--------|
| Pin yếu hơn quảng cáo | 8.9 | 9.2 | +0.3 | 🔺 Worsened |
| Kết nối Bluetooth không ổn định | 7.6 | 6.1 | -1.5 | 📉 Improving |
| Hộp đựng tai nghe dễ vỡ | 6.4 | 6.5 | +0.1 | ➡ Stable |
| Micro kém khi gọi điện | 5.8 | — | — | ✅ Resolved |
| Trễ âm thanh khi xem video | — | 4.9 | new | 🆕 Newly emerged |

### Key Takeaways
- **Growing problems:** Pin vẫn là vấn đề lớn nhất và đang tệ hơn — seller chưa fix
- **Market resolved:** Micro đã được cải thiện (firmware update tháng 2)
- **New threats:** Audio latency khi xem video — xuất hiện sau bản cập nhật mới
- **Opportunity unchanged:** Pin + case vẫn là gap bền vững = nhu cầu thị trường chưa được đáp ứng

### Recommended Actions
1. Nếu bạn đang làm sản phẩm cạnh tranh: tập trung vào pin thật sự đúng quảng cáo
2. Gap "pin yếu" đang tăng → cơ hội định vị "pin trung thực" ngày càng lớn hơn
3. Theo dõi audio latency — gap mới nổi có thể trở thành vấn đề lớn trong 1–2 tháng tới
```
