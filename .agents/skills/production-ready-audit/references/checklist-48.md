# Complete 48-Item Production Readiness Checklist

Every item below must be evaluated during a `production-ready-audit`.
Transcribed from the two-part checklist (*Part 1: 32 prompts* + *Part 2: 16 prompts*).

---

## Part 1 — 32 Items

### Make It Fast (7)
| # | Item | Payoff | What to Verify / How to Implement |
|---|---|---|---|
| 1 | Add Redis caching to my app | so it gets fast | Check for hot read paths or expensive external calls. Start with in-memory/file cache; add Redis once multi-instance or high QPS. |
| 2 | Debounce the search box | so every letter isn't a request | Verify search inputs wait ~250–350 ms after typing stops before firing API/filter queries. |
| 3 | Lazy-load the images | so the page opens instantly | Check `<img>` tags for `loading="lazy"` (and `decoding="async"`). Mark N/A if no content images exist. |
| 4 | Convert photos to WebP | so the size drops | Check image assets for `.webp`/`.avif` (not unoptimized large PNG/JPEG). Mark N/A if app has no photos. |
| 5 | Paginate the API results | so they don't all come at once | Verify both UI tables **and** list APIs support `limit`/`offset` or cursor pagination (default 25–100 items). |
| 6 | Fix the N+1 queries | so the database can rest | Inspect loops executing DB/REST queries per row. Replace with JOINs, `IN (...)` batching, or bulk upserts. |
| 7 | Enable Brotli compression | so files get smaller | Verify `Content-Encoding: br` (or `gzip` fallback) on JSON/HTML/JS/CSS responses in app server or reverse proxy/CDN. |

### Make It Look Good (6)
| # | Item | Payoff | What to Verify / How to Implement |
|---|---|---|---|
| 8 | Add skeleton loaders | so no one sees a blank screen | Verify initial async loads render shimmer/placeholder skeletons instead of blank areas or misleading `0` counts. |
| 9 | Add optimistic UI | so a like shows instantly | Check toggle/approval/like actions: update UI immediately and roll back with an error toast if the server call fails. |
| 10 | Prevent layout shifts | so buttons don't jump | Ensure images/cards/loaders reserve explicit `width`/`height` or `min-height` to keep CLS low. |
| 11 | Make layouts responsive | so it fits every screen | Check `@media` queries / responsive grids across mobile (375px), tablet (768px), and desktop (1280px+); prevent horizontal overflow. |
| 12 | Create proper empty states | so users don't get lost | Verify every list/table/filter shows a clear message + next-step action when zero items match. |
| 13 | Add smooth page transitions | so the app feels like butter | Check lightweight CSS transitions / view transitions without janky reflows or blocking interactivity. |

### Make It Secure (6)
| # | Item | Payoff | What to Verify / How to Implement |
|---|---|---|---|
| 14 | Hash passwords with Argon2id | so a thief can't read them | If storing passwords locally, require Argon2id (never MD5/SHA/plain text). Prefer managed auth (Supabase Auth, Auth0, Cognito). |
| 15 | Keep API keys on the server | so no one steals them | Scan frontend JS/HTML and git history for leaked secrets. Ensure `.env` is gitignored and only server reads secret env vars. |
| 16 | Implement RBAC | so not everyone is an admin | Verify mutating/admin/cost-incurring endpoints enforce roles/permissions server-side (not just hidden buttons in UI). |
| 17 | Prevent SQL injection | so the database stays safe | Verify parameterized queries / ORM / REST JSON payloads everywhere; zero unsafe f-string/concatenated SQL. |
| 18 | Add rate limiting | so bots get stopped | Check IP/user throttling (`429 Too Many Requests`) on login, public APIs, and expensive AI/export endpoints. |
| 19 | Configure secure cookies | so logins don't get stolen | Verify auth/session cookies set `HttpOnly`, `Secure`, and `SameSite=Lax` (or `Strict`) plus short TTL/rotation. |

### Make It Scalable (6)
| # | Item | Payoff | What to Verify / How to Implement |
|---|---|---|---|
| 20 | Implement horizontal scaling | so the load gets shared | Confirm app can run 2+ instances behind a proxy without sticky state or file-lock conflicts. |
| 21 | Move heavy work to a job queue | so users don't wait | Long tasks (AI generation, bulk scraping, large PDF/ZIP builds) should return a job ID and run asynchronously via worker/queue. |
| 22 | Keep servers stateless | so any server can answer | Persist all user data, generated files, logs, and approvals in DB/object storage — never rely on ephemeral container disk. |
| 23 | Add load balancing | so traffic splits evenly | Check cloud/proxy config distributing requests across healthy instances. |
| 24 | Implement circuit breakers | so one falls, not all | Wrap external APIs with backoff, retry caps, fallback caches, and open-circuit protection so outages don't cascade. |
| 25 | Use idempotency keys | so no one pays twice | Ensure payments, webhooks, and retried POST mutations use idempotency keys or DB `UNIQUE` + `on_conflict` upserts. |

### Make It Reliable (7)
| # | Item | Payoff | What to Verify / How to Implement |
|---|---|---|---|
| 26 | Add automated backups | so data is never lost | Verify automated daily DB backups / PITR (or scheduled exports) and confirm restore works. |
| 27 | Implement structured logging | so you find errors fast | Use structured JSON/key-value logging (`logging` module / pino) with request ID, status, duration, and error details. Never swallow exceptions silently. |
| 28 | Add OpenTelemetry tracing | so you see a request's path | Add distributed tracing when running multiple microservices or complex async pipelines. |
| 29 | Set API timeouts | so the app never hangs | Every outbound HTTP/DB/SDK call must define an explicit `timeout=` (e.g., 5–30s; bounded higher for LLM streams). |
| 30 | Add integration tests | so it all works together | Automated tests covering critical flows: auth, CRUD/approvals, DB round-trip, external mocks, and health endpoint. Run in CI. |
| 31 | Implement automated rollbacks | so a bad update goes back | Verify CI/deploy platform rolls back automatically if post-deploy health checks fail. |
| 32 | Monitor p95 API latency | so you see slow users too | Track per-route latency histograms/p95 (not just averages) and alert on sustained spikes. |

---

## Part 2 — 16 Items

### Make It Fast (4)
| # | Item | Payoff | What to Verify / How to Implement |
|---|---|---|---|
| 1 | Put my app on a CDN | so it's fast in every country | Serve static assets and cached responses via CDN/edge (Cloudflare, Render edge, CloudFront, Vercel). |
| 2 | Add database indexes | so data is found instantly | Inspect `pg_indexes` / schema for indexes on foreign keys, `WHERE` filters, and `ORDER BY` columns. |
| 3 | Split my code by page | so the first page loads light | Keep route bundles small (separate HTML pages or dynamic `import()` / route-level code splitting). |
| 4 | Add connection pooling | so the database isn't crowded | Use PgBouncer / Supabase Supavisor / managed pooler or PostgREST HTTPS API for DB connections. |

### Make It Look Good (4)
| # | Item | Payoff | What to Verify / How to Implement |
|---|---|---|---|
| 5 | Add a dark mode | so eyes don't burn at night | Support `prefers-color-scheme: dark` and/or theme toggle with readable contrast across surfaces and modals. |
| 6 | Add toast messages | so users know what happened | Show non-blocking success/info/error toasts after save, approve, reject, copy, delete, or generation actions. |
| 7 | Show clear form errors | so users don't get stuck | Display inline, actionable validation and API error messages (never generic `Error` or silent failure). |
| 8 | Add an undo button | so mistakes can be reversed | Offer undo / revert (e.g., `Reset to Pending` or temporary undo toast) for reversible destructive/status actions. |

### Make It Secure (4)
| # | Item | Payoff | What to Verify / How to Implement |
|---|---|---|---|
| 9 | Add two-factor login | so a stolen password isn't enough | Enable TOTP / WebAuthn MFA for admin and team accounts (via managed auth provider where possible). |
| 10 | Turn on row level security | so users see only their data | On Postgres/Supabase, verify `rowsecurity = true` on every app table + explicit least-privilege policies. |
| 11 | Verify webhook signatures | so fake payments stay out | Validate HMAC/provider signatures (Stripe, GitHub, Slack, etc.) on raw request body before processing. Mark N/A if no inbound webhooks. |
| 12 | Keep dependencies updated | so old bugs can't be used | Pin minimal dependencies, enable Dependabot/Renovate, and run vulnerability checks (`pip-audit` / `npm audit`). |

### Make It Reliable (4)
| # | Item | Payoff | What to Verify / How to Implement |
|---|---|---|---|
| 13 | Add error tracking | so you know before users do | Integrate Sentry / Rollbar / alert webhook for unhandled exceptions, failed scheduled jobs, and 5xx spikes. |
| 14 | Add feature flags | so bad features turn off fast | Gate risky/new features behind env vars or a lightweight flag table so they can be disabled without redeploying. |
| 15 | Add health checks | so a dead server restarts | Expose `GET /health` returning 200 JSON (and optionally dependency readiness like DB configured/reachable) wired to host restart checks. |
| 16 | Set up a staging site | so tests never hit live users | Maintain a separate staging branch/service with isolated env vars and test data before promoting to production. |
