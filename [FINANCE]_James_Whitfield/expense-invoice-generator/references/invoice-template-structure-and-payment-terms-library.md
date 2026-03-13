# Invoice Template Structure & Payment Terms Library

## DOCX Invoice Layout

```
┌─────────────────────────────────────────────────────────────────┐
│  INVOICE                                                        │
│  Invoice #: INV-YYYYMMDD-NNN          Date: YYYY-MM-DD         │
├──────────────────────────┬──────────────────────────────────────┤
│  FROM                    │  TO                                  │
│  [sender name]           │  [client name]                       │
│  [address]               │  [client address]                    │
│  [email]                 │  [client email]                      │
│  [phone]                 │                                      │
├──────────────────────────┴──────────────────────────────────────┤
│  #  │  Description         │  Qty  │  Unit Price  │  Amount    │
│  1  │  Logo design         │  1    │  $3,000      │  $3,000    │
│  2  │  Branding kit        │  1    │  $8,000      │  $8,000    │
│ ... │  ...                 │  ...  │  ...         │  ...       │
├─────────────────────────────────────────────────────────────────┤
│                                        Subtotal:  $11,000      │
│                                  VAT/Tax (0%):    $0           │
│                                         TOTAL:    $11,000      │
├─────────────────────────────────────────────────────────────────┤
│  Payment Terms: [term label]                                    │
│  Bank / Payment Info: [from user-profile.json]                  │
│  Notes: [optional free text]                                    │
├─────────────────────────────────────────────────────────────────┤
│  Thank you for your business.                                   │
└─────────────────────────────────────────────────────────────────┘
```

---

## Invoice Number Format

- Pattern: `INV-YYYYMMDD-NNN`
- `NNN` = 3-digit sequence, starts at `001`, increments per session.
- Stored in `state/invoice-counter.json` so it persists across sessions.
- Example: `INV-20260311-001`, `INV-20260311-002`

---

## Field Rules

| Field | Required | Source |
|-------|----------|--------|
| Invoice # | Yes | auto-generated |
| Date | Yes | today's date |
| From (name) | Yes | `user-profile.json` → `name` |
| From (address) | Optional | `user-profile.json` → `address` |
| To (client) | Yes | user provides per invoice |
| Line items | Yes | user provides |
| VAT/Tax % | Optional | user provides (default: 0%) |
| Payment Terms | Optional | user selects from library |
| Bank info | Optional | `user-profile.json` → `bank_info` |
| Notes | Optional | user provides |

---

## Payment Terms Library

| Key | Display Label | Full Text |
|-----|--------------|-----------|
| `due_on_receipt` | Due on receipt | Payment due upon receipt of this invoice. |
| `net_15` | Net 15 | Payment due within 15 days of invoice date. |
| `net_30` | Net 30 | Payment due within 30 days of invoice date. |
| `net_60` | Net 60 | Payment due within 60 days of invoice date. |
| `50_50` | 50/50 split | 50% due upfront, 50% due upon project completion. |
| `milestone` | Milestone-based | Payment to be made per agreed project milestones (see Notes). |
| `cod` | Cash on delivery | Payment due upon delivery of goods/services. |

**Usage:** If user doesn't specify, default to `net_30`. Ask once if unsure.

---

## VAT / Tax Rules

- Default: `0%` (no tax line shown if 0%).
- User can specify: "add 10% VAT" or "include GST 8%".
- Tax label adapts: VAT, GST, PPN, etc. — use whatever label the user says.
- Formula: `Tax Amount = Subtotal × rate`. `Total = Subtotal + Tax Amount`.

---

## Expense Report Layout (Mode 1)

When generating an **expense report** (not invoice), the output structure is:

```
EXPENSE REPORT
Period: [date range]   │   Submitted by: [name]   │   Generated: [date]

Category         │ # Items │ Total Amount
─────────────────┼─────────┼─────────────
Transport        │ 4       │ $120.50
Meals & Dining   │ 7       │ $89.30
Technology       │ 2       │ $49.00
─────────────────┼─────────┼─────────────
GRAND TOTAL      │ 13      │ $258.80

--- Detail ---
[chronological list of every line item]
Date       │ Merchant        │ Category   │ Amount
2026-03-01 │ Grab            │ Transport  │ $8.50
2026-03-01 │ Starbucks       │ Meals      │ $5.00
...
```
