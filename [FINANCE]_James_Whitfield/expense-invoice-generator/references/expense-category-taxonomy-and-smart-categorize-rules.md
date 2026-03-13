# Expense Category Taxonomy & Smart Categorize Rules

## Category Taxonomy

Used by LLM to classify each expense line item.

| Icon | Category | Common keywords / merchant names |
|------|----------|----------------------------------|
| 🚗 | **Transport** | taxi, grab, uber, gojek, lyft, bus, train, mrt, flight, airline, parking, toll, fuel, petrol, gasoline, car rental |
| 🏨 | **Accommodation** | hotel, hostel, airbnb, resort, motel, serviced apartment, inn, lodge, booking.com |
| 🍜 | **Meals & Dining** | breakfast, lunch, dinner, coffee, café, restaurant, snacks, food, drink, beverage, client dinner, team lunch, kfc, mcdonald |
| 💼 | **Business Supplies** | meeting room, printing, photocopy, stationery, pen, paper, postage, courier, fedex, dhl, office supplies |
| 🎭 | **Entertainment** | team building, team outing, client entertainment, gifts, flowers, event, concert, karaoke |
| 📱 | **Technology** | software, subscription, saas, domain, hosting, vps, server, equipment, laptop, mouse, keyboard, app store, google play, aws, figma, notion, slack |
| 🏥 | **Health & Medical** | insurance, medical, clinic, hospital, pharmacy, medicine, health check |
| 📦 | **Shopping** | personal items, household, clothing, supermarket, convenience store, grab mart |
| 📝 | **Office & Overhead** | rent, utilities, electricity, water, internet, wifi, phone bill, co-working space |
| ❓ | **Other** | anything that does not match the above |

---

## Smart Categorize Rules

### Rule 1 — Keyword Matching (primary)
- Scan merchant name + description for keywords above (case-insensitive).
- First match wins. Example: "Grab" → Transport.

### Rule 2 — Context Clues (secondary)
- "dinner with client" or "client lunch" → Meals, with sub-tag `business_purpose: true`
- "gift for client" → Entertainment, flag as `business_purpose: true`
- "AWS monthly" → Technology > Subscription

### Rule 3 — Amount Heuristics
- Single item > **$500 (or equivalent)** → add flag `large_item: true`, prompt user to confirm category before finalizing.
- Amounts ending in `.00` or round thousands (e.g., 5,000,000 VND) → likely invoiced item, not petty cash. Suggest "Business Supplies" or ask.

### Rule 4 — Ambiguous Items
- If confidence < high (e.g., item matches 2+ categories equally), ask user **once**:
  > "I'm not sure how to categorize '[item]'. Is it [Option A] or [Option B]?"
- Remember the user's answer for the rest of the session.
- Do **not** re-ask the same type of item in the same session.

### Rule 5 — Unknown / No Match
- Assign `❓ Other` automatically. Do not stall or ask unless the item is large (Rule 3).

---

## Subcategory Tags (optional metadata)
These tags help report grouping but are not required:

```
transport.mode: [flight | ground | ride_hail | public]
meals.type:     [solo | team | client]
tech.type:      [hardware | software | subscription]
business_purpose: true | false
reimbursable:   true | false   ← user can set per-item
```
