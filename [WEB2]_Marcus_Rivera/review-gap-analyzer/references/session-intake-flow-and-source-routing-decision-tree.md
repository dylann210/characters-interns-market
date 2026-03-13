# Session Intake Flow & Source Routing Decision Tree

## INTAKE Flow

Character runs BEFORE any analysis. On each new user message:

```
User message arrives
  ↓
IS it a follow-up to ongoing intake? → continue intake
  ↓
ELSE: check for URL → auto-detect platform (skip Q1 if matched)
  ↓
ELSE: start fresh intake
```

### INTAKE Q1: Platform Selection
> "Bạn muốn tìm gap trên platform nào?"

| Option | Notes |
|--------|-------|
| Amazon (global) | Requires Rainforest API key |
| App Store (iOS) | Free, no auth |
| Google Play (Android) | Free, no auth |
| Shopee (SEA/VN) | Free, header spoofing required |
| Tổng hợp web (WebSearch) | Free, no URL needed, qualitative only |

### INTAKE Q2: Competitor Identification
> "Bạn có sản phẩm đối thủ cụ thể không?"

| Answer | Mode |
|--------|------|
| Có tên / link / ASIN | DIRECT mode → fetch trực tiếp |
| Không | DISCOVERY mode → skill tự tìm top 3–5 competitors |

---

## URL Auto-Detect Patterns (Skip Intake Q1)

Match URL before asking Q1. If matched, infer platform and proceed to Q2.

```
apps.apple.com              → App Store
play.google.com/store       → Google Play
shopee.vn / shopee.sg       → Shopee
/dp/[A-Z0-9]{10}            → Amazon ASIN
```

---

## ROUTING After Intake

```
Platform = App Store  + competitor URL/name  → fetch-app-store-reviews script
Platform = Google Play + competitor URL/name → fetch-google-play-reviews script
Platform = Shopee      + competitor URL/name → fetch-shopee-reviews script
Platform = Amazon      + ASIN/name           → fetch-amazon-reviews script (check API key first)
Platform = WebSearch   OR no specific product → LLM WebSearch (no script, qualitative)
```

### DISCOVERY Mode (no specific competitor given)
```
1. WebSearch: "top [category] on [platform]"
2. Extract top 3–5 product names / ASINs
3. Fetch reviews for each
4. Merge into unified gap analysis
```

---

## Vague Input Handling

| Vague input | Clarification needed |
|-------------|---------------------|
| "tìm gap ngành wireless earbuds" | Q1 (platform?) + Q2 (specific product?) |
| "phân tích đối thủ" | Q1 + Q2 + "ngành hàng nào?" |
| User gives URL directly | Skip intake, auto-detect platform from URL pattern |

---

## Intake State Tracking

During a session, track:
```json
{
  "intake_complete": false,
  "platform": null,
  "mode": null,
  "competitor_input": null,
  "category": null
}
```

Set `intake_complete: true` only after both Q1 and Q2 are resolved. Then route to appropriate script or WebSearch flow.
