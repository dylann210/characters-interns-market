# Example: Amazon ASIN Gap Analysis — Rainforest API Key Setup + Full Analysis

**Scenario:** User wants to analyze Amazon reviews by ASIN. No API key set yet — skill shows setup guide, then runs full analysis after key is configured.

---

## Conversation

**User:** Analyze Amazon reviews for ASIN B08C4KWM9T

---

**Character:**
> ASIN detected in input → **Amazon**. Platform resolved automatically.

**Character (Intake Q2):**
> Bạn có muốn so sánh với ASIN đối thủ nào không?

**User:** Không cần, phân tích B08C4KWM9T thôi

---

**Character:**
> Intake complete. Mode: **DIRECT** | Platform: **Amazon** | ASIN: B08C4KWM9T
> Kiểm tra API key...

---

## Attempt 1 — No API Key

```bash
python3 skill_new/review-gap-analyzer/scripts/fetch-amazon-reviews-via-rainforest-api.py \
  --asin B08C4KWM9T
```

**Output:**
```
❌ RAINFOREST_API_KEY not set.

Amazon analysis requires Rainforest API.

Cost: ~$0.001 per request
  → 200 reviews = ~$0.20 per analysis run
  → Free tier: 100 requests/month (enough to test)

Setup (one-time, ~2 minutes):
  1. Go to: https://rainforestapi.com → Sign up (free)
  2. Copy your API key from the dashboard
  3. Run in terminal:
       export RAINFOREST_API_KEY=your_key_here
     To persist across sessions, add to ~/.zshrc or ~/.bashrc

After setup, re-run your request.
```

---

**Character:**
> Amazon cần Rainforest API key để fetch reviews. Chi phí khoảng **$0.20 cho 200 reviews** (free tier 100 req/tháng).
> Bạn có muốn setup không? Chỉ mất ~2 phút.

**User:** Ok, đã setup xong

---

## Attempt 2 — API Key Set

```bash
export RAINFOREST_API_KEY=demo_key_abc123

python3 skill_new/review-gap-analyzer/scripts/fetch-amazon-reviews-via-rainforest-api.py \
  --asin B08C4KWM9T --limit 200 --stars 1,2
```

**API call made:**
```
GET https://api.rainforestapi.com/request
  ?api_key=demo_key_abc123
  &type=product_reviews
  &asin=B08C4KWM9T
  &filter_by_star=critical
  &page=1
```

**Fetched:** 200 reviews | **Confidence:** HIGH (≥ 100 reviews)

---

## Output

```markdown
## Gap Analysis: ASIN B08C4KWM9T on Amazon
**Date:** 2026-03-10 | **Reviews analyzed:** 200 | **Competitors:** B08C4KWM9T

✅ Confidence: HIGH — 200 reviews analyzed. Statistical patterns reliable.

---

### Gap #1: Battery Life Misrepresented — Score: 9.1/10
**Frequency:** 74 reviews (37%)
**Category:** core_functionality
**Evidence quotes:**
- "Listed as 8 hours. Gets maybe 4. Returned immediately."
- "Don't believe the battery claims — I timed it, got 3.5h on moderate volume"
- "False advertising. 8h battery is a lie. Reported to Amazon."
**Product Opportunity:** Honest battery spec with volume-level breakdown (e.g. "6h at 70% volume")
**Messaging Angle:** "Lab-tested 6h battery at 70% volume — real numbers, no inflated claims"

---

### Gap #2: Pairing Issues on Android — Score: 7.8/10
**Frequency:** 56 reviews (28%)
**Category:** core_functionality
**Evidence quotes:**
- "Pairs fine with iPhone but my Samsung won't hold connection"
- "Had to re-pair every single day on Android. Useless."
- "Bluetooth drops every few minutes on my Pixel 7"
**Product Opportunity:** Android-specific firmware fix; compatibility testing with top Android devices
**Messaging Angle:** "Android-optimized pairing — tested on Samsung, Pixel, OnePlus"

---

### Gap #3: No Carry Case Included — Score: 6.5/10
**Frequency:** 42 reviews (21%)
**Category:** value_mismatch
**Evidence quotes:**
- "At this price point, no case? My $20 earbuds came with one."
- "Arrived in a flimsy box, nothing to carry them in. Disappointed."
- "Had to buy a separate case. Feels cheap for $60 earbuds."
**Product Opportunity:** Bundle with a case, or reduce price to match value perception
**Messaging Angle:** "Comes with premium carry case — ready to go out of the box"

---

### Gap #4: Mic Quality Poor on Calls — Score: 6.1/10
**Frequency:** 38 reviews (19%)
**Category:** core_functionality
**Evidence quotes:**
- "People always ask me to repeat myself on calls"
- "Mic picks up way too much background noise — unusable at coffee shops"
- "Great for music, terrible for anything else"
**Product Opportunity:** AI noise cancellation for mic; clear positioning as music-only if mic won't improve
**Messaging Angle:** "Dual-mic with AI noise cancellation — crystal clear on every call"

---

### Gap #5: Ear Tips Sizing — Score: 4.9/10
**Frequency:** 28 reviews (14%)
**Category:** ux_usability
**Evidence quotes:**
- "Only comes with one tip size, doesn't fit my ears at all"
- "Falls out constantly during runs — no S/M/L options"
- "Ear tips are too small, painful after 20 minutes"
**Product Opportunity:** Include S/M/L tip sizes in package
**Messaging Angle:** "3 sizes of ear tips included — fits every ear shape"

---

### Strategic Summary
**Universal gaps** (this product consistently fails): Battery honesty, Android pairing, no carry case
**Quick wins** (high frequency + easy to fix): Bundle carry case, ship S/M/L ear tips
**Messaging priority:**
1. Honest battery specs with real test data (directly counters #1 complaint)
2. Android compatibility guarantee
3. Carry case inclusion as differentiator
```

---

## Multi-Competitor Follow-Up

**Character:**
> Muốn tìm gap thị trường rộng hơn? Chạy phân tích tương tự cho ASIN đối thủ:

```bash
# Competitor 1
python3 skill_new/review-gap-analyzer/scripts/fetch-amazon-reviews-via-rainforest-api.py \
  --asin B09XYZ1111 --limit 200 --stars 1,2

# Competitor 2
python3 skill_new/review-gap-analyzer/scripts/fetch-amazon-reviews-via-rainforest-api.py \
  --asin B07ABC2222 --limit 200 --stars 1,2
```

> Sau đó merge kết quả để tìm **universal gaps** — những điểm yếu mà toàn bộ thị trường chưa giải quyết được.

---

## Save to State

```bash
python3 skill_new/review-gap-analyzer/scripts/save-gap-analysis-results-by-product-category.py \
  --category "wireless-earbuds-amazon-us" \
  --data '{
    "date": "2026-03-10",
    "platform": "amazon",
    "competitors": ["B08C4KWM9T"],
    "review_count": 200,
    "confidence": "HIGH",
    "gaps": [
      {"theme": "Battery Life Misrepresented", "score": 9.1, ...},
      {"theme": "Pairing Issues on Android", "score": 7.8, ...},
      {"theme": "No Carry Case Included", "score": 6.5, ...},
      {"theme": "Mic Quality Poor on Calls", "score": 6.1, ...},
      {"theme": "Ear Tips Sizing", "score": 4.9, ...}
    ]
  }'
```

**State entry created:** `wireless-earbuds-amazon-us` → saved for future COMPARE runs.
