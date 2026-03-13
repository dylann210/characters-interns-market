# Intake Flow: First-Run Profile Setup & Mode Routing

## First-Run Setup

Runs **once** when `state/user-profile.json` does not exist or is empty.
After completion, skip entirely and load profile from file.

### Setup Conversation Flow

```
Step 1 → "What currency do you primarily use? (e.g. USD, VND, SGD)"
         → save as: default_currency

Step 2 → "Your name or business name? (shown on invoices)"
         → save as: name

Step 3 → "Your address? (optional — press Enter to skip)"
         → save as: address  (null if skipped)

Step 4 → "Bank / payment details for invoices? (optional — e.g. account number, PayPal, Wise)"
         → save as: bank_info  (null if skipped)

→ Write to state/user-profile.json
→ Confirm: "Profile saved! You won't need to set this up again."
→ Continue to mode routing
```

### user-profile.json Schema

```json
{
  "name": "John Doe",
  "default_currency": "USD",
  "address": "123 Main St, Singapore 123456",
  "bank_info": "DBS Bank | Acc: 123-456-789 | PayNow: +6591234567",
  "created_at": "2026-03-11"
}
```

### Profile Update Trigger

If user says any of:
- "update profile", "change my name", "update bank info", "edit profile"

→ Re-run setup from Step 1 (or show current values and ask which field to update).

---

## Mode Routing

After profile is confirmed, detect user intent from the first message.

### Decision Tree

```
User message arrives
        │
        ▼
Profile exists? ──NO──► Run first-run setup ──► continue below
        │
       YES
        │
        ▼
Scan message for intent keywords
        │
   ┌────┴────┐
   │         │
EXPENSE    INVOICE
intent     intent
   │         │
   ▼         ▼
MODE 1    MODE 2
```

### MODE 1 — Expense Report keywords
```
english: expense, expenses, report, spent, spending, cost, trip cost,
         travel expenses, reimbursement, how much did i spend
vietnamese: chi phí, báo cáo chi tiêu, tốn, tổng chi, chuyến đi
```

### MODE 2 — Invoice Generator keywords
```
english: invoice, quotation, quote, bill, charge, billing, receipt,
         send invoice, create invoice, invoice for client
vietnamese: hóa đơn, báo giá, xuất hóa đơn, lập hóa đơn, tính tiền
```

### Ambiguous — Ask Once
If message matches neither or matches both equally:
> "Got it! Should I create an **expense report** (summarize what you spent) or an **invoice** (bill a client)?"

Remember answer for the rest of the session — do not re-ask.

---

## Mode 1 — Expense Report Intake

After routing to Mode 1:

1. Ask for expense period if not stated: "What date range? (e.g. 'March 1–10' or 'last week')"
2. Accept expenses in any format:
   - Bullet list: `- Grab 45k, dinner 120k, hotel $80`
   - Natural prose: "I spent $12 on coffee and $45 on taxi yesterday"
   - Table paste: user pastes raw data
3. Parse, categorize, confirm with user if ambiguous items exist.
4. Generate report (DOCX via script or plain text summary).

---

## Mode 2 — Invoice Intake

After routing to Mode 2:

1. Ask for client name if not in message.
2. Ask for line items: "List your services/products (description, quantity, unit price)."
3. Ask payment terms: "Payment terms? (Net 30, due on receipt, 50/50, etc.) — or skip for Net 30 default."
4. Ask VAT/tax if applicable: "Any tax? (e.g. 10% VAT) — or skip for none."
5. Optional notes: "Any notes to add to the invoice?"
6. Generate invoice DOCX via script.

---

## State Files Reference

| File | Purpose |
|------|---------|
| `state/user-profile.json` | Persistent sender profile (name, currency, bank info) |
| `state/invoice-counter.json` | Last invoice sequence number per date |
| `output/` | Generated DOCX / HTML files saved here |
