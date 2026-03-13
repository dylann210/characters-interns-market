# marketing-psychology

A behavioral science skill that answers marketing questions by searching a local database of 70+ mental models — no API, no setup, no external dependencies.

---

## What is this skill?

`marketing-psychology` is an agent skill that applies psychological and behavioral science principles to marketing decisions. Instead of relying on the model's training knowledge alone, the agent **always queries a curated local database first**, then synthesizes an expert answer grounded in the returned models.

The database contains **70+ mental models** across 6 categories, covering persuasion, pricing, conversion, retention, copywriting, and buyer behavior. All data is stored locally in JSON — offline-first, zero API cost.

---

## Who is this for?

| Persona | Role | What they gain |
|---|---|---|
| **Olivia Chen** | Marketing Manager | Evidence-based frameworks for campaign planning, copy, and conversion optimization — cited by model name, not vague advice |
| **Marcus Rivera** | Product Manager (E-commerce) | Pricing psychology, upsell strategies, and decision-architecture insights grounded in behavioral economics |
| **Naomi Brooks** | Customer Success Manager | Retention frameworks (Endowment Effect, Switching Costs, Status-Quo Bias) and churn-reduction tactics drawn from the models database |

---

## Architecture

```
User question (any language)
        |
        v
Agent detects psychology/marketing topic
        |
        v
Agent extracts 1-3 English keywords from question
        |
        v
Agent runs:
  python scripts/search_models.py --query "<keywords>" --top 3
        |
        v
Script loads data/marketing-psychology-mental-models-all-categories-with-tags.json
  → tokenizes query
  → scores each model across name, description, application, tags, challenge_keywords
  → returns top N matches ranked by relevance
        |
        v
Agent reads results
        |
        v
Agent synthesizes expert answer
  → cites models by name
  → applies each model to user's situation
  → provides numbered action steps
  → suggests follow-up queries
```

**Key design principle (Option C):** The agent does NOT answer from memory. Every response is anchored to models the script returned. This prevents hallucination and ensures consistency across queries.

---

## Data

**File:** `data/marketing-psychology-mental-models-all-categories-with-tags.json`

A single JSON array of model objects. Each model has:

```json
{
  "name": "Anchoring Effect",
  "category": "pricing",
  "description": "The first number seen sets a reference point for all subsequent judgments.",
  "application": "Show the highest-tier price first to make lower tiers feel affordable.",
  "tags": ["pricing", "anchor", "reference-point", "perception"],
  "challenge_keywords": ["pricing", "high-ticket", "justify cost", "premium"]
}
```

### Categories (6)

| Category | Description |
|---|---|
| `foundational` | Core mental models: First Principles, Jobs to Be Done, Inversion, Pareto, etc. |
| `buyer` | Consumer decision-making: Loss Aversion, Status-Quo Bias, Paradox of Choice, etc. |
| `pricing` | Pricing psychology: Anchoring, Decoy Effect, Charm Pricing, Weber's Law, etc. |
| `persuasion` | Persuasion techniques: Curiosity Gap, Narrative Transport, Social Proof, Reciprocity, etc. |
| `design` | Design psychology: Hick's Law, Activation Energy, BJ Fogg Model, Friction, etc. |
| `growth` | Growth & retention: Endowment Effect, Switching Costs, Goal-Gradient, IKEA Effect, etc. |

**Local, offline database** — no API key, no internet connection required at runtime.

---

## Scripts

**File:** `scripts/search_models.py`

Zero external dependencies — uses Python stdlib only (`json`, `argparse`, `re`, `os`).

| Command | Purpose |
|---|---|
| `python scripts/search_models.py --query "pricing anchor high tier"` | Search models by keyword (returns top 3 by default) |
| `python scripts/search_models.py --query "churn retention" --top 5` | Return top 5 results |
| `python scripts/search_models.py --query "conversion" --category conversion` | Filter by category |
| `python scripts/search_models.py --list-categories` | List all categories with model counts |

**Scoring algorithm:** Each model is scored by counting keyword matches across `name`, `description`, `application`, `tags`, and `challenge_keywords`. Results are ranked by score descending, top N returned.

### Example output

```
=== Mental Models for: "pricing high tier anchor" ===

[1] Anchoring Effect (category: pricing)
Psychology: The first number seen sets a reference point for all subsequent judgments.
Marketing Application: Show the highest-tier price first to make lower tiers feel affordable.
Tags: pricing, anchor, reference-point, perception
---

[2] Decoy Effect (category: pricing)
...

Found 3 of 74 models.
```

---

## Setup

**Zero setup needed.**

- No `.env` file required
- No API key
- No `pip install` — Python stdlib only
- No external services

Just clone the skill folder and run the script directly:

```bash
python scripts/search_models.py --query "your question keywords"
```

Requires Python 3.7+.

---

## Extending the database

To add new mental models, edit `data/marketing-psychology-mental-models-all-categories-with-tags.json` directly.

Append a new object to the array following this schema:

```json
{
  "name": "Model Name",
  "category": "one-of-the-six-categories",
  "description": "What the psychological principle is and why it works.",
  "application": "How to apply it in a marketing context with a concrete example.",
  "tags": ["tag1", "tag2", "tag3"],
  "challenge_keywords": ["keyword that describes when to use this model"]
}
```

Guidelines:
- `category` must be one of: `foundational`, `buyer`, `pricing`, `persuasion`, `design`, `growth`
- `tags` and `challenge_keywords` are the primary search surface — make them specific and varied
- Keep `description` focused on the psychology, `application` focused on the marketing use case

No script changes needed — the search engine reads the JSON at runtime.

---

## Fallback behavior

If the script is unavailable (wrong working directory, Python not found), the agent falls back to a built-in Quick Reference table in `SKILL.md`. The agent notes in its answer that it is using the fallback reference rather than the database.

---

*Powered by OpenClaw / ZeroClaw*
