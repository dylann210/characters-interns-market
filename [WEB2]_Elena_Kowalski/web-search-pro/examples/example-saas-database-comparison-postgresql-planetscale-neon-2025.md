# Example: Tech Stack Research

## Input Prompt

```
Research the best database choices for a SaaS application in 2025.
Compare PostgreSQL, PlanetScale, and Neon.
Focus on: pricing, scalability, developer experience, branching support, and serverless compatibility.
```

---

## Output Report

# Research Report: Best Database Choices for SaaS in 2025

**Date:** 2025-03-01
**Researcher:** Web Search Pro
**Scope:** PostgreSQL (self-hosted & managed), PlanetScale, Neon — evaluated for SaaS production use

---

## Executive Summary

For SaaS applications in 2025, **Neon** emerges as the top pick for serverless-first teams prioritizing developer experience and branching workflows. **PostgreSQL** (via Supabase or Railway) remains the gold standard for teams needing full SQL compatibility with no vendor lock-in. **PlanetScale** is compelling for MySQL workloads at scale but discontinued its free tier in 2024, reducing its appeal for early-stage startups.

**Recommended default:** Neon for greenfield SaaS; PostgreSQL (managed) for enterprises with existing SQL tooling.

---

## Research Methodology

| Item | Detail |
|------|--------|
| Search queries used | 5 / 5 |
| Date range | Jan 2024 – Mar 2025 |
| Source types | Official docs, GitHub issues, Hacker News threads, dev blogs |
| Key search terms | "Neon vs PlanetScale 2025", "PostgreSQL serverless SaaS", "database branching CI/CD", "PlanetScale free tier removed" |

**Sources consulted:**
- neon.tech/docs (official)
- planetscale.com/blog (official)
- postgresql.org (official)
- reddit.com/r/SaaS, r/webdev (community sentiment)
- Hacker News: "Ask HN: What DB are you using for SaaS in 2025?"

---

## Key Findings

### Technology Overview

| Database | Type | Underlying Engine | Managed Options |
|----------|------|------------------|-----------------|
| PostgreSQL | Relational, open-source | PostgreSQL | Supabase, Railway, Neon, AWS RDS |
| PlanetScale | Relational, serverless | MySQL (Vitess) | PlanetScale Cloud only |
| Neon | Relational, serverless | PostgreSQL | Neon Cloud only |

### Current State & Trends (2025)

- **PostgreSQL** remains the #1 most used database per Stack Overflow Developer Survey 2024 (49% of respondents). Ecosystem is mature with broad ORM support (Prisma, Drizzle, SQLAlchemy).
- **PlanetScale** removed its free tier in March 2024. Pricing starts at $39/month. Lost significant indie developer mindshare as a result. Enterprise adoption remains strong for MySQL-native teams.
- **Neon** raised Series B ($46M) in late 2024. Added autoscaling-to-zero, database branching per Git branch, and point-in-time restore. Free tier retained (0.5 GB storage, 191 compute hours/month).

### Best Practices

- Use **connection pooling** (PgBouncer or built-in) for all serverless deployments — Lambda/Edge functions open new connections per invocation.
- Leverage **database branching** (Neon or PlanetScale) to mirror Git feature branches — run migrations in CI against isolated branch, merge to main on PR merge.
- Set **idle timeout** on serverless databases to control cold start vs. cost tradeoff.
- Always use **migrations** (not raw DDL) — track schema changes in version control with tools like `golang-migrate`, Drizzle Kit, or Prisma Migrate.

### Security Considerations

- PostgreSQL: Full row-level security (RLS) support — critical for multi-tenant SaaS.
- Neon: RLS supported; encrypts data at rest (AES-256) and in transit (TLS 1.3).
- PlanetScale: Encrypts data at rest and in transit; supports IP allowlisting and audit logs on enterprise tier.
- **Common pitfall:** Avoid storing plaintext secrets in connection strings — use environment variable injection and secret managers (AWS Secrets Manager, Doppler).

### Performance Insights

- Neon cold start latency: ~300–500ms on first connection after scale-to-zero. Acceptable for background jobs; use minimum replica for user-facing APIs.
- PlanetScale query router adds ~5–15ms overhead vs. direct connection. Acceptable for most web apps.
- PostgreSQL (self-managed): No cold starts; performance tuned via `pg_stat_statements`, `EXPLAIN ANALYZE`.

---

## Comparative Analysis

| Criteria | PostgreSQL (managed) | PlanetScale | Neon |
|----------|---------------------|-------------|------|
| **Engine** | PostgreSQL | MySQL (Vitess) | PostgreSQL |
| **Free tier** | Varies by provider | None (2025) | Yes (generous) |
| **Starting paid price** | ~$0–$25/mo (Railway/Supabase) | $39/mo | $19/mo |
| **Branching (CI/CD)** | No (unless Neon) | Yes | Yes |
| **Serverless / scale-to-zero** | No | Yes | Yes |
| **ORM compatibility** | Excellent (all ORMs) | Good (MySQL ORMs only) | Excellent (all PG ORMs) |
| **Row-level security** | Yes | No | Yes |
| **Vendor lock-in** | Low (portable SQL) | Medium (MySQL-specific) | Low (standard PG) |
| **Multi-region** | Yes (via provider) | Yes | Limited (2025: US/EU) |

---

## Implementation Recommendations

### Quick Start — Neon + Drizzle ORM (Node.js)

```bash
npm install drizzle-orm @neondatabase/serverless drizzle-kit
```

```ts
// db/index.ts
import { neon } from '@neondatabase/serverless';
import { drizzle } from 'drizzle-orm/neon-http';

const sql = neon(process.env.DATABASE_URL!);
export const db = drizzle(sql);
```

```ts
// db/schema.ts
import { pgTable, serial, text, timestamp } from 'drizzle-orm/pg-core';

export const users = pgTable('users', {
  id: serial('id').primaryKey(),
  email: text('email').notNull().unique(),
  createdAt: timestamp('created_at').defaultNow(),
});
```

### Common Pitfalls

1. **Opening too many connections in serverless** — always use `@neondatabase/serverless` HTTP driver, not `pg` TCP driver, in Lambda/Edge environments.
2. **Forgetting to run migrations before deploy** — add `drizzle-kit migrate` to CI pipeline before the app deploy step.
3. **PlanetScale schema changes** — PlanetScale uses non-blocking schema changes via deploy requests; foreign keys are not enforced at DB level, enforce in application layer.
4. **Neon scale-to-zero in production** — disable for latency-sensitive APIs; enable only for dev/staging environments.

---

## Resources & References

| Resource | URL |
|----------|-----|
| Neon documentation | https://neon.tech/docs |
| PlanetScale documentation | https://planetscale.com/docs |
| PostgreSQL 17 release notes | https://www.postgresql.org/docs/17/release-17.html |
| Drizzle ORM + Neon guide | https://orm.drizzle.team/docs/get-started-postgresql |
| "PlanetScale removes free tier" (official) | https://planetscale.com/blog/planetscale-forever |
| HN thread: SaaS DB choices 2025 | https://news.ycombinator.com/item?id=39088 |

---

## Unresolved Questions

- Neon multi-region support roadmap for Asia-Pacific (currently limited) — check neon.tech/changelog for updates.
- PlanetScale's Vitess-based sharding benefits are relevant only above ~10M rows/table; confirm if this threshold applies to your data model.
