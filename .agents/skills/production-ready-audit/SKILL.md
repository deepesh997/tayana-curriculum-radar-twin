---
name: production-ready-audit
description: >-
  Audits and hardens web apps, APIs, and vibe-coded projects against a complete
  48-item production readiness checklist (Performance, UX, Security, Scalability,
  and Reliability). Use when asked to check production readiness, perform a
  go-live audit, harden an app before deployment, review security/backups/logging/speed/UX,
  or prepare a prototype for real users.
---

# Production-Ready Audit & Hardening Skill (48-Item Checklist)

Use this skill to systematically **audit**, **report**, and **harden** any web application, API, or vibe-coded project before shipping to real users.

The complete **48-item checklist** (Part 1: 32 items + Part 2: 16 items) lives in [references/checklist-48.md](references/checklist-48.md). **Always read that file before executing an audit or hardening pass** so not a single item is skipped.

---

## Core Sequencing Rule (Do Not Build Everything on Day One)

Follow the strict priority order below when recommending or implementing fixes:

1. **Phase 1 — Secure & Backups First** (Non-negotiable before real users or public URLs)
   - Keep API keys on server, prevent SQL injection, turn on Row Level Security (RLS), verify webhook signatures, keep dependencies updated
   - Auth (Argon2id / managed auth like Supabase Auth), RBAC, 2FA, secure cookies, rate limiting
   - Keep servers stateless + automated backups
2. **Phase 2 — Error Tracking & Reliability** (Catch failures before users report them)
   - Health checks, API timeouts, structured logging (no silent `except: pass`), error tracking / alerts
   - Integration tests, staging site, feature flags, automated rollbacks, p95 latency monitoring, OpenTelemetry tracing (when multi-service)
3. **Phase 3 — Make It Fast** (After correctness & safety)
   - Database indexes, fix N+1 queries, connection pooling, API pagination, debounce search
   - Brotli/gzip compression, CDN, code splitting, lazy-load images, WebP conversion, Redis caching (when traffic warrants it)
4. **Phase 4 — Make It Look Good (UX Polish)**
   - Skeleton loaders, proper empty states, clear form errors, toast messages, undo button
   - Responsive layouts, prevent layout shifts (CLS), optimistic UI, dark mode, smooth page transitions
5. **Phase 5 — Make It Scalable** (Only once traffic/load grows)
   - Move heavy work to job queues, circuit breakers, idempotency keys, horizontal scaling, load balancing

---

## Workflow

### Step 1: Load the Full 48-Item Checklist
Read `references/checklist-48.md` in full.

### Step 2: Gather Evidence (Never Guess)
Inspect the repository, config files, database, and live deployment status before marking any item:
- **Codebase & config:** Auth middleware, secrets handling, `.gitignore`, `.env.example`, DB queries, `timeout=` usage, compression headers, logging (`logging` / structured JSON), error tracking (Sentry/OTel), pagination, debounce, skeleton loaders, empty states, toasts, undo actions, responsive CSS (`@media`), dark mode, tests, CI/CD configs, `requirements.txt` / `package.json`.
- **Database (when accessible, e.g., Postgres/Supabase):** Check RLS (`pg_tables.rowsecurity`), indexes (`pg_indexes`), row counts, backup config, and pooling.
- **Deployment / Runtime:** Check `/health`, required env vars (names/presence only — **never print secret values**), staging environment, and TLS/CDN/edge compression.

### Step 3: Score Every Single Item
Assign one exact status to **each of the 48 items**:
- **Done** — Verified in code, DB, or live runtime with concrete evidence.
- **Partial** — Exists partially or handled only by hosting edge; state the exact gap.
- **Missing** — Not implemented yet; state the risk/impact.
- **N/A** — Does not apply to this app yet (e.g., WebP on a text-only dashboard, Redis for low traffic, webhook signatures with no webhooks). Briefly explain why.

### Step 4: Output Structured Audit Report
Always present:
1. **Overall Scorecard:** counts for `Done`, `Partial`, `Missing`, `N/A` (must sum to **48**).
2. **Part 1 Table (32 items)** grouped by section (*Make It Fast*, *Make It Look Good*, *Make It Secure*, *Make It Scalable*, *Make It Reliable*).
3. **Part 2 Table (16 items)** grouped by section (*Make It Fast*, *Make It Look Good*, *Make It Secure*, *Make It Reliable*).
4. **Top Priority Next Steps** ordered by Phases 1 → 5, naming exact file paths and smallest high-impact changes first.

### Step 5: Hardening Mode (When Asked to Fix Items)
When implementing checklist items:
- Work **one phase at a time** (default to Phase 1/2 gaps unless the user picks a specific item).
- Never expose or commit secrets (`.env`, API keys, tokens).
- Never silently swallow errors (`except Exception: return False` must log the failure with context).
- Prefer managed platform capabilities over rolling fragile custom crypto/infra (e.g., Supabase Auth/RLS/backups, managed pooling, hosting edge TLS/CDN).
- Verify every implemented fix with automated tests or live checks, then report updated status.
