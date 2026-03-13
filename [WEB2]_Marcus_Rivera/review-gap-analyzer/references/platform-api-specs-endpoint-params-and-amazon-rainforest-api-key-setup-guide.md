# Platform API Specs: Endpoint Params & Amazon Rainforest API Key Setup Guide

## App Store (iTunes Unofficial API)

```
Endpoint: https://itunes.apple.com/{country}/rss/customerreviews/id={app_id}/sortBy=mostCritical/json

country : us | vn | gb | au | ...
app_id  : extracted from URL → apps.apple.com/.../id{APP_ID}

Auth       : none required
Rate limit : reasonable for one-off use (no enforced limit documented)
```

### App ID Extraction
```
URL: https://apps.apple.com/us/app/some-app/id123456789
app_id = 123456789
```

---

## Google Play (google-play-scraper)

```
Install : pip install google-play-scraper

Function: reviews(
    app_id,
    lang='en',
    country='us',
    sort=Sort.NEWEST,
    filter_score_with=1   # 1 = 1-star reviews only
  )

app_id  : extracted from URL → play.google.com/store/apps/details?id={APP_ID}
```

### App ID Extraction
```
URL: https://play.google.com/store/apps/details?id=com.example.app
app_id = com.example.app
```

---

## Shopee

```
Endpoint : https://shopee.{tld}/api/v2/item/get_ratings

Params:
  itemid  : from URL path
  shopid  : from URL query param or page data
  filter  : 1  (1-star reviews)
  offset  : 0
  limit   : 50

Headers (required — spoof browser):
  User-Agent : Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) ...
  Referer    : https://shopee.vn/
```

### itemid + shopid Extraction
```
URL: https://shopee.vn/Product-Name-i.{shopid}.{itemid}
shopid = number before last dot
itemid = number after last dot
```

---

## Amazon (Rainforest API)

```
Endpoint : GET https://api.rainforestapi.com/request

Params:
  api_key          : {RAINFOREST_API_KEY}
  type             : product_reviews
  asin             : {ASIN}
  filter_by_star   : critical   (1–2 star reviews)
  page             : 1          (paginate as needed)

Returns: JSON with reviews[] array
```

### ASIN Extraction
```
URL: https://www.amazon.com/dp/B08XYZ1234
ASIN = B08XYZ1234   (matches /dp/[A-Z0-9]{10})
```

---

## Amazon API Key Setup Guide

Show this inline when `RAINFOREST_API_KEY` env var is missing:

```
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

## Environment Variables Reference

| Variable | Platform | Required |
|----------|----------|----------|
| `RAINFOREST_API_KEY` | Amazon | Yes |
| — | App Store | No |
| — | Google Play | No |
| — | Shopee | No |
