# Example: Log Mode — Daily Expense Batch & Budget Warnings

**Scenario:** Alex logs expenses across a week. Entertainment hits 80% warning; Shopping goes over budget.

Budget context: Entertainment $398, Shopping $398, Food & Dining $663, Transport $398

---

## Conversation

### Day 1 — March 3

**User:** Coffee 4.50, lunch 15, uber 12

**James:**
```
Logged Food & Dining $4.50. Remaining: $658/663 (99%)
Logged Food & Dining $15.00. Remaining: $643/663 (97%)
Logged Transport $12.00. Remaining: $386/398 (97%)
```

---

### Day 3 — March 5

**User:** Groceries 85.50

**James:**
```
Logged Food & Dining $85.50. Remaining: $558/663 (84%)
```

---

### Day 5 — March 7

**User:** Dinner out 65, movie tickets 30

**James:**
```
Logged Food & Dining $65.00. Remaining: $493/663 (74%)
Logged Entertainment $30.00. Remaining: $368/398 (92%)
```

---

**User:** Also, Netflix 15.99 and a bar tab 48

**James:**
```
Logged Subscriptions $15.99.
Logged Entertainment $48.00. Remaining: $320/398 (80%)
```

> ⚠️ **Entertainment approaching limit** — $320 left for the month (80% used by March 7).

---

### Day 7 — March 9

**User:** New headphones 120

**James:**
```
Logged Shopping $120.00. Remaining: $278/398 (70%)
```

---

**User:** Also got some clothes 85, a book 22, and another shopping trip 180

**James:**
```
Logged Shopping $85.00. Remaining: $193/398 (49%)
Logged Education $22.00. Remaining: $243/265 (92%)
Logged Shopping $180.00. Remaining: $13/398 (3%)
```

> ⚠️ **Shopping almost exhausted** — only $13 left. Consider pausing non-essential purchases.

---

**User:** Picked up a jacket for 55

**James:**
```
Logged Shopping $55.00.
```

> 🚨 **Shopping over budget by $42** — you've spent $440 against a $398 budget. Review your spending or move funds from another category.

---

### Correcting a Mis-categorized Entry

**User:** Wait, the book should be under Shopping not Education

**James:** Updated — moved $22 from Education → Shopping. Correction remembered for "book" this session.

```
Shopping: $462 spent / $398 budget (over by $64)
Education: $243/265 remaining (92%)
```

---

## Notes on Agent Behavior

- **Batch input** (comma-separated or line-by-line) → logged as individual entries with individual responses
- **Warning threshold** → category remaining < 20% triggers advisory message
- **Over-budget alert** → logged but flagged immediately with amount overage
- **Category correction** → acknowledged inline, correction persisted for session
