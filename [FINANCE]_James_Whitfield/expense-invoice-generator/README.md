# Expense & Invoice Generator

> Paste raw expenses or describe your work — get a professional DOCX in seconds. No API keys. Fully local.

## What it does

- **MODE 1 — Expense Report:** Paste raw trip/project costs → LLM categorizes → Python generates DOCX with pie chart breakdown
- **MODE 2 — Invoice:** Describe services rendered → LLM structures line items → Python generates numbered invoice DOCX ready to send
- **First-run profile:** Enter your name, company, currency once → stored locally and reused across all future runs

---

## Setup

```bash
pip install python-docx matplotlib numpy
```

No accounts. No API keys. Everything runs on your machine.

---

## Usage

### Expense Report
```
Paste your expenses:
"Flight HAN-SGN 1,200,000 VND, Hotel 3 nights 2,400,000, Grab rides 450,000, Team lunch 680,000"
```
→ Skill categorizes (Travel, Accommodation, Food), runs script, outputs `expense-report-YYYY-MM.docx`

### Invoice
```
"Invoice for: website redesign 40h @ $75/h, logo pack $300, 3 rounds of revisions included"
```
→ Skill generates invoice with auto-number (INV-2026-001), due date +30 days, outputs `invoice-INV-2026-001.docx`

### Update Profile
```
"update profile"
```
→ Re-runs first-run setup to change name, company, bank details, or default currency

---

## Output Structure

**Expense Report DOCX**
```
┌─────────────────────────────────────┐
│  EXPENSE REPORT — March 2026        │
│  Alex Chen | Nexus Consulting       │
├─────────────┬───────────────────────┤
│  Category   │  Amount (USD)         │
├─────────────┼───────────────────────┤
│  Travel     │  $280.00              │
│  Hotel      │  $340.00              │
│  Food       │  $110.00              │
├─────────────┼───────────────────────┤
│  TOTAL      │  $730.00              │
└─────────────┴───────────────────────┘
  [Pie Chart: category breakdown]
```

**Invoice DOCX**
```
┌─────────────────────────────────────┐
│  INVOICE #INV-2026-001              │
│  From: Alex Chen / Nexus Consulting │
│  To:   [Client]   Due: 2026-04-10  │
├──────────────────┬────────┬─────────┤
│  Description     │  Qty   │  Total  │
├──────────────────┼────────┼─────────┤
│  Website redesign│  40h   │ $3,000  │
│  Logo pack       │  1     │   $300  │
├──────────────────┼────────┼─────────┤
│  TOTAL           │        │ $3,300  │
└──────────────────┴────────┴─────────┘
  Payment: Bank transfer | Net 30
```

---

## Data Pipeline

State files written to `state/` directory:
- `user-profile.json` — your identity, currency, payment details, and invoice counter
- `expenses.json` — history of all generated expense reports
- `invoices.json` — history of all generated invoices

---

## Limitations

- **No real-time FX rates** — LLM approximates currency conversion; use for estimates, not accounting records
- **No OCR** — you must type or paste expense text; receipt photos not supported
- **Basic templates** — output is professional and clean, but not a replacement for accounting software (QuickBooks, Xero, etc.)
