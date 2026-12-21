# Tayana Academy — Market & Curriculum Radar Twin Architecture

## 1. System Overview

The **Market & Curriculum Radar Twin** monitors **16 tracks** (**6 Core Track cohorts** + **10 Enterprise ERP/CRM ecosystems**) daily, compares fresh vendor/news/GitHub updates against Tayana Academy's `.xlsx` curriculum baselines, identifies outdated lessons & replacements, benchmarks competitors, scores hiring demand & opportunity, and presents everything in an approval-driven Control Dashboard.

```mermaid
flowchart LR
    subgraph Sources["External Market Sources (35+ Feeds)"]
        RSS["Vendor Blogs & Google News RSS"]
        GH["GitHub Search REST API"]
        Custom["Custom Feeds (rss_config.json)"]
    end

    subgraph Orchestration["Scheduling & Orchestration"]
        Sched["Python IST Scheduler (08:00 IST + stale auto-catchup)"]
        Cron["cron-job.org (Keep-Alive /health + Daily POST)"]
        N8N["n8n Workflow (Alerts & Low-Code Triggers)"]
    end

    subgraph Core["Pro-Code Engine (radar_twin/)"]
        Fetch["fetcher.py\nRSS/Atom & GitHub Ingestion"]
        Track["tracker_loader.py\n.xlsx Curriculum Baseline (272 items)"]
        Analyze["analyzer.py\nDiffing, Impact Scoring, Lifecycle & Courses"]
        Intel["market_intel.py\nCompetitors, Demand, Pain Points, Costing"]
        Report["reporter.py\nMarkdown, Excel & JSON Digest"]
    end

    subgraph Storage["State & Artifacts"]
        State["radar_twin/state/\napprovals · activity_log · scheduled_tasks · seen_items · rss_config"]
        Output["radar_twin/output/\ndaily_digest_latest.json · .md · .xlsx · drafts/"]
        Supa["Supabase Postgres (Optional Cloud Sync)"]
    end

    subgraph UI["Control Dashboard (dashboard_server.py)"]
        Index["/ — index.html\nExec · Lifecycle · Courses · Intel · Deltas · Costing · Ops"]
        IntelPage["/intel?track=... — intel.html\nTrack Competitor & Demand Detail"]
        CoursePage["/course?id=... — course.html\n8-Topic Specification & Topic 4 Checklist"]
    end

    RSS & GH & Custom --> Fetch
    Sched & Cron & N8N --> Fetch
    Fetch --> Analyze
    Track --> Analyze
    Analyze --> Report
    Analyze --> Intel
    Report --> Output
    Analyze --> State
    State --> Supa
    State & Output & Intel --> UI
```

---

## 2. Folder Structure

```text
C:\market radar digital twin\
├── data\
│   └── baselines\               # Single source of truth for .xlsx curriculum trackers
├── docs\
│   └── ARCHITECTURE.md          # This architecture & data-flow guide
├── radar_twin\
│   ├── __init__.py
│   ├── ecosystems.yaml          # 16 tracks (6 Core Tracks first, then 10 ERP) & 35 feeds
│   ├── fetcher.py               # RSS/Atom + GitHub ingestion, pacing/retry, dedup, RSS config
│   ├── tracker_loader.py        # Parses .xlsx baselines from data/baselines/ (root fallback)
│   ├── analyzer.py              # Classification, impact scoring, lifecycle & course synthesis
│   ├── market_intel.py          # Competitor matrix, demand/opp scores, pain hooks, costing
│   ├── reporter.py              # Generates daily_digest_*.md / .xlsx / latest.json
│   ├── run_radar.py             # CLI & automated scan entrypoint
│   ├── dashboard_server.py      # HTTP server, REST APIs, IST scheduler & stale auto-catchup
│   ├── supabase_sync.py         # Optional Supabase Postgres sync helper
│   ├── static\
│   │   ├── index.html           # Main Control Dashboard
│   │   ├── intel.html           # Dedicated /intel?track=<Track> detail page
│   │   ├── course.html          # Dedicated /course?id=<CourseId> 8-Topic spec page
│   │   └── tayana-logo.png      # Brand logo
│   ├── output\                  # Generated daily digests (.md/.xlsx/.json) & course drafts
│   └── state\                   # Runtime JSON state (approvals, logs, schedules, rss_config)
├── tests\
│   └── test_smoke.py            # Automated smoke tests (config, baselines, RSS, imports)
├── .env / .env.example          # PORT, optional GITHUB_TOKEN
├── .gitignore                   # Enterprise ignore rules (secrets, caches, venvs, IDE, temp)
├── ecosystem.config.js          # PM2 process config
├── Procfile                     # Render / PaaS start command
├── pyproject.toml               # Python project metadata & tool config
├── requirements.txt             # Python dependencies
└── README.md
```

---

## 3. Core Pages & API Endpoints

### Web Pages
| Route | File | Purpose |
|---|---|---|
| `/` | `radar_twin/static/index.html` | Executive Overview (Core Tracks & ERP), Daily Lifecycle, Trending Courses, Competitor Intel, Market Deltas, Costing & Stack, Ops & Logs |
| `/intel?track=<Name>` | `radar_twin/static/intel.html` | Full-screen Competitor Offerings, Hiring Demand, Pain Points, Topic 4 Lab Hook & Linked Courses |
| `/course?id=<Id>` | `radar_twin/static/course.html` | Full 8-Topic Course Specification, Topic 4 Milestone & First Champion Checklist |

### REST API (`dashboard_server.py`)
| Endpoint | Method | Purpose |
|---|---|---|
| `/health` | `GET` | Health check (used by `cron-job.org` keep-alive) |
| `/api/state` | `GET` | Complete dashboard payload (scorecard, courses, intel, deltas, costing, rss_config, logs, schedules) |
| `/api/intel?track=<Name>` | `GET` | Single-track market intelligence detail + `all_tracks` switcher list |
| `/api/course?id=<Id>` | `GET` | Single-course spec + generated Markdown + `all_courses` switcher list |
| `/api/approve` | `POST` | Approve / Start / Reject items or courses, assign champion, update Topic 4 milestone |
| `/api/generate-course-draft` | `POST` | Generate & save 8-Topic Markdown spec under `radar_twin/output/drafts/` |
| `/api/run-radar` | `POST` | Trigger a live 16-track market scan |
| `/api/schedule` | `POST` | Toggle, `run_now`, or `add` scheduled tasks |
| `/api/rss-config` | `POST` | Save RSS feed parameters (`timeout_sec`, `max_items_per_feed`, `lookback_days`, `dedup_enabled`) or add/remove custom feeds |
| `/api/export-approved` | `GET` | Compile Executive Daily Report Markdown |
| `/api/download/xlsx` · `/md` | `GET` | Download latest Excel or Markdown digest |

---

## 4. Environment, Run & Costing

- **Environment variables (`.env`):**
  - `PORT` (default `8765` locally; injected automatically by Render)
  - `GITHUB_TOKEN` (optional; increases GitHub Search API rate limit)
- **Run locally:**
  ```powershell
  cd "C:\market radar digital twin"
  python -m radar_twin.dashboard_server --host 127.0.0.1 --port 8765
  ```
- **Operating cost:** **`$0/mo`** on Free Tier (deterministic Python = `0` LLM tokens, public RSS/GitHub APIs, Render Free Tier + `cron-job.org` keep-alive), or **`$7/mo`** on Render Starter for native 24/7 always-on hosting.
