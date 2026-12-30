"""Local Control Dashboard server for Tayana Academy's Market & Ecosystem Radar Twin."""

from __future__ import annotations

import argparse
import gzip
import hmac
import json
import logging
import os
import threading
import time
import uuid
from collections import deque
from datetime import datetime, timedelta, timezone
from http import HTTPStatus
from http.cookies import SimpleCookie
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from typing import Any, Dict
from urllib.parse import parse_qs, urlparse

import yaml

from .analyzer import build_lifecycle_matrix, synthesize_trending_courses
from .course_factory import (
    generate_factory_package,
    generate_single_topic_pack,
    get_ai_provider_status,
    get_ai_usage_summary,
    list_single_topic_docs,
    read_single_topic_docs,
    save_single_topic_doc,
)
from .course_reviewer import review_topic_doc
from .html_renderer import render_master_course_html
from .fetcher import load_rss_config, save_rss_config
from .market_intel import build_competitor_intel, build_costing_stack, build_course_blueprint
from .run_radar import main as run_radar_main
from .supabase_sync import is_supabase_configured, load_approvals_db, upsert_approvals_db

PKG_DIR = os.path.dirname(os.path.abspath(__file__))
IST = timezone(timedelta(hours=5, minutes=30))
STATIC_DIR = os.path.join(PKG_DIR, "static")
OUTPUT_DIR = os.path.join(PKG_DIR, "output")
DRAFTS_DIR = os.path.join(OUTPUT_DIR, "drafts")
FACTORY_DIR = os.path.join(OUTPUT_DIR, "factory")
STATE_DIR = os.path.join(PKG_DIR, "state")
APPROVALS_PATH = os.path.join(STATE_DIR, "approvals.json")
ACTIVITY_LOG_PATH = os.path.join(STATE_DIR, "activity_log.json")
SCHEDULE_PATH = os.path.join(STATE_DIR, "scheduled_tasks.json")
LATEST_JSON_PATH = os.path.join(OUTPUT_DIR, "daily_digest_latest.json")
CONFIG_PATH = os.path.join(PKG_DIR, "ecosystems.yaml")

_STATE_LOCK = threading.Lock()
_RADAR_LOCK = threading.Lock()
_LOG_LOCK = threading.Lock()
_JOBS_LOCK = threading.Lock()
_FACTORY_JOBS: Dict[str, Dict[str, Any]] = {}
_MAX_FACTORY_JOBS = 100

logger = logging.getLogger("radar_twin.server")
ADMIN_COOKIE_NAME = "radar_admin_token"
_START_TIME = time.monotonic()


def _feature_enabled(env_name: str, default: bool = True) -> bool:
    raw = os.environ.get(env_name)
    if raw is None or not raw.strip():
        return default
    return raw.strip().lower() not in ("0", "false", "no", "off", "disabled")


class _RateLimiter:
    """Thread-safe sliding-window in-memory rate limiter."""

    def __init__(self) -> None:
        self._lock = threading.Lock()
        self._buckets: Dict[str, deque[float]] = {}

    def allow(self, key: str, max_requests: int, window_sec: float = 60.0) -> tuple[bool, int]:
        now = time.monotonic()
        cutoff = now - window_sec
        with self._lock:
            dq = self._buckets.get(key)
            if dq is None:
                dq = deque()
                self._buckets[key] = dq
            while dq and dq[0] <= cutoff:
                dq.popleft()
            if len(dq) >= max_requests:
                retry_after = max(1, int(window_sec - (now - dq[0])) + 1)
                return False, retry_after
            dq.append(now)
            return True, 0


_RATE_LIMITER = _RateLimiter()


def _get_admin_token() -> str:
    return os.environ.get("RADAR_ADMIN_TOKEN", "").strip()


def _token_matches(candidate: str, expected: str) -> bool:
    if not expected:
        return True
    if not candidate:
        return False
    return hmac.compare_digest(candidate.encode("utf-8"), expected.encode("utf-8"))


def _is_compressible_type(content_type: str) -> bool:
    ct = (content_type or "").lower()
    return (
        ct.startswith("text/")
        or "application/json" in ct
        or "application/javascript" in ct
        or "image/svg+xml" in ct
    )


def _gzip_if_accepted(
    data: bytes,
    content_type: str,
    accept_encoding: str,
    min_size: int = 512,
) -> tuple[bytes, bool]:
    if len(data) < min_size or not _is_compressible_type(content_type):
        return data, False
    if "gzip" not in (accept_encoding or "").lower():
        return data, False
    compressed = gzip.compress(data, compresslevel=5)
    if len(compressed) < len(data):
        return compressed, True
    return data, False


def _is_expensive_post(path: str) -> bool:
    return path in (
        "/api/generate-factory-pack",
        "/api/generate-course-draft",
        "/api/run-radar",
        "/api/refresh",
        "/api/jobs/run",
    )


def _default_activity_logs() -> list[Dict[str, Any]]:
    """Return empty log list — never seed simulated success entries."""
    return []


def _to_ist_label(ts: str) -> str:
    if not ts or "IST" in ts:
        return ts
    for fmt, out_fmt in (("%Y-%m-%d %H:%M:%S UTC", "%Y-%m-%d %H:%M:%S IST"), ("%Y-%m-%d %H:%M UTC", "%Y-%m-%d %H:%M IST")):
        try:
            dt = datetime.strptime(ts.strip(), fmt).replace(tzinfo=timezone.utc).astimezone(IST)
            return dt.strftime(out_fmt)
        except ValueError:
            pass
    return ts


def _load_activity_logs() -> list[Dict[str, Any]]:
    with _LOG_LOCK:
        if not os.path.exists(ACTIVITY_LOG_PATH):
            logs = _default_activity_logs()
            os.makedirs(STATE_DIR, exist_ok=True)
            with open(ACTIVITY_LOG_PATH, "w", encoding="utf-8") as f:
                json.dump(logs, f, indent=2, ensure_ascii=False)
            return logs
        try:
            with open(ACTIVITY_LOG_PATH, "r", encoding="utf-8") as f:
                logs = json.load(f)
            for item in logs:
                if "timestamp" in item:
                    item["timestamp"] = _to_ist_label(item["timestamp"])
            return logs
        except Exception:
            return []


def _record_activity(
    task_name: str,
    status: str = "Completed",
    actor: str = "Digital Twin Agent",
    duration_sec: float = 0.0,
    details: str = "",
    log_id: str | None = None,
) -> str:
    lid = log_id or uuid.uuid4().hex[:10]
    now = datetime.now(IST).strftime("%Y-%m-%d %H:%M:%S IST")
    with _LOG_LOCK:
        if os.path.exists(ACTIVITY_LOG_PATH):
            try:
                with open(ACTIVITY_LOG_PATH, "r", encoding="utf-8") as f:
                    logs = json.load(f)
            except Exception:
                logs = []
        else:
            logs = _default_activity_logs()

        existing = next((x for x in logs if x.get("log_id") == lid), None)
        if existing:
            existing["status"] = status
            existing["duration_sec"] = round(duration_sec, 2)
            existing["details"] = details
            existing["timestamp"] = now
        else:
            logs.insert(0, {
                "log_id": lid,
                "timestamp": now,
                "task_name": task_name,
                "actor": actor,
                "status": status,
                "duration_sec": round(duration_sec, 2),
                "details": details,
            })
        logs = logs[:150]
        os.makedirs(STATE_DIR, exist_ok=True)
        with open(ACTIVITY_LOG_PATH, "w", encoding="utf-8") as f:
            json.dump(logs, f, indent=2, ensure_ascii=False)
    return lid


def _default_scheduled_tasks() -> list[Dict[str, Any]]:
    return [
        {
            "task_id": "sched-daily-scan",
            "task_name": "Daily 16-Track Market Scan",
            "cadence": "Daily at 08:00 IST",
            "next_run": "2026-12-22 08:00 IST",
            "engine": "Python + n8n (wYgEWH933bzCHkNR)",
            "status": "Scheduled",
            "description": "Polls all 16 tracks (6 Core + 10 ERP/CRM), deduplicates items, and updates deltas.",
        },
        {
            "task_id": "sched-lifecycle-audit",
            "task_name": "Daily Lifecycle Audit (New / Retire / Replace)",
            "cadence": "Daily at 08:05 IST",
            "next_run": "2026-12-22 08:05 IST",
            "engine": "Python Analyzer",
            "status": "Scheduled",
            "description": "Identifies outdated lessons to retire and maps modern vendor replacements.",
        },
        {
            "task_id": "sched-supabase-sync",
            "task_name": "Supabase Cloud State Sync",
            "cadence": "Daily at 08:10 IST",
            "next_run": "2026-12-22 08:10 IST",
            "engine": "Supabase Postgres (qeqxvyfmanvxymszyfhm)",
            "status": "Scheduled",
            "description": "Syncs ecosystems, deltas, trending courses, and activity logs to cloud DB.",
        },
        {
            "task_id": "sched-exec-brief",
            "task_name": "Executive Daily Report Generation",
            "cadence": "Daily at 08:15 IST",
            "next_run": "2026-12-22 08:15 IST",
            "engine": "Digital Twin Reporter",
            "status": "Scheduled",
            "description": "Compiles approved items, trending courses, and champion progress into .md/.xlsx.",
        },
        {
            "task_id": "sched-weekly-champions",
            "task_name": "Weekly First Champion Progress Review",
            "cadence": "Every Monday at 09:00 IST",
            "next_run": "2026-12-28 09:00 IST",
            "engine": "n8n + Curriculum Twin",
            "status": "Scheduled",
            "description": "Audits Topic 4 milestones across Deepesh, Durgesh, and ecosystem champions.",
        },
        {
            "task_id": "sched-competitor-intel",
            "task_name": "Competitor Intel & Opportunity Scoring",
            "cadence": "Daily at 08:20 IST",
            "next_run": "2026-12-22 08:20 IST",
            "engine": "Python Market Intel",
            "status": "Scheduled",
            "description": "Refreshes competitor course launches, hiring demand scores, and pain reports.",
        },
    ]


def _compute_next_ist_run(cadence: str, fallback: str = "") -> str:
    import re
    now_ist = datetime.now(IST)
    m = re.search(r"(\d{1,2}):(\d{2})", cadence or "")
    hh, mm = (int(m.group(1)), int(m.group(2))) if m else (8, 0)
    if "monday" in (cadence or "").lower():
        days_ahead = (0 - now_ist.weekday()) % 7
        candidate = now_ist.replace(hour=hh, minute=mm, second=0, microsecond=0) + timedelta(days=days_ahead)
        if candidate <= now_ist:
            candidate += timedelta(days=7)
        return candidate.strftime("%Y-%m-%d %H:%M IST")
    if "daily" in (cadence or "").lower():
        candidate = now_ist.replace(hour=hh, minute=mm, second=0, microsecond=0)
        if candidate <= now_ist:
            candidate += timedelta(days=1)
        return candidate.strftime("%Y-%m-%d %H:%M IST")
    return fallback or (now_ist + timedelta(days=1)).strftime("%Y-%m-%d %H:%M IST")


def _load_scheduled_tasks() -> list[Dict[str, Any]]:
    if not os.path.exists(SCHEDULE_PATH):
        tasks = _default_scheduled_tasks()
        os.makedirs(STATE_DIR, exist_ok=True)
        with open(SCHEDULE_PATH, "w", encoding="utf-8") as f:
            json.dump(tasks, f, indent=2, ensure_ascii=False)
    else:
        try:
            with open(SCHEDULE_PATH, "r", encoding="utf-8") as f:
                tasks = json.load(f)
        except Exception:
            tasks = _default_scheduled_tasks()
    existing_ids = {t.get("task_id") for t in tasks}
    for d in _default_scheduled_tasks():
        if d["task_id"] not in existing_ids:
            tasks.append(d)
    for t in tasks:
        t["next_run"] = _compute_next_ist_run(t.get("cadence", ""), t.get("next_run", ""))
    return tasks


def _save_scheduled_tasks(tasks: list[Dict[str, Any]]) -> None:
    os.makedirs(STATE_DIR, exist_ok=True)
    with open(SCHEDULE_PATH, "w", encoding="utf-8") as f:
        json.dump(tasks, f, indent=2, ensure_ascii=False)


def _load_approvals() -> Dict[str, Dict[str, Any]]:
    local: Dict[str, Dict[str, Any]] = {}
    if os.path.exists(APPROVALS_PATH):
        try:
            with open(APPROVALS_PATH, "r", encoding="utf-8") as f:
                local = json.load(f)
        except Exception:
            local = {}
    db = load_approvals_db()
    if db:
        return {**local, **db}
    return local


def _save_approvals(data: Dict[str, Dict[str, Any]]) -> None:
    os.makedirs(STATE_DIR, exist_ok=True)
    with open(APPROVALS_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    upsert_approvals_db(data)


def _load_latest_digest() -> Dict[str, Any]:
    if not os.path.exists(LATEST_JSON_PATH):
        return {
            "run_date": None,
            "baseline_curriculum_items": 0,
            "sources_total": 0,
            "sources_ok": 0,
            "summary": {
                "total_deltas": 0,
                "new_agentic_features": 0,
                "outdated_lesson_alerts": 0,
                "new_client_cases": 0,
            },
            "artifacts": {},
            "deltas": [],
            "source_health": [],
        }
    with open(LATEST_JSON_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


def _load_ecosystems() -> list[Dict[str, Any]]:
    if not os.path.exists(CONFIG_PATH):
        return []
    with open(CONFIG_PATH, "r", encoding="utf-8") as f:
        return yaml.safe_load(f).get("ecosystems", [])


def _build_dashboard_state() -> Dict[str, Any]:
    digest = _load_latest_digest()
    with _STATE_LOCK:
        approvals = _load_approvals()

    enriched_deltas = []
    status_counts = {"Pending": 0, "Approved": 0, "In Progress": 0, "Rejected": 0}
    for d in digest.get("deltas", []):
        item_id = d["item_id"]
        app = approvals.get(item_id, {})
        st = app.get("status", "Pending")
        if st not in status_counts:
            status_counts[st] = 0
        status_counts[st] += 1
        enriched_deltas.append({
            **d,
            "approval_status": st,
            "assigned_champion": app.get("champion", ""),
            "reviewer_notes": app.get("notes", ""),
            "reviewed_at": app.get("updated_at", ""),
        })

    raw_ecosystems = _load_ecosystems()
    ecosystems = [
        {
            "id": e["id"],
            "name": e["name"],
            "priority": e.get("priority", "medium"),
            "roadmap_stage": e.get("roadmap_stage", "2027 Expansion"),
            "default_champion": e.get("default_champion", "First Champion"),
            "platforms": e.get("platforms", []),
        }
        for e in raw_ecosystems
    ]

    competitor_intel = build_competitor_intel(ecosystems, enriched_deltas)
    intel_by_eco = {r["ecosystem"]: r for r in competitor_intel.get("rows", [])}

    raw_courses = synthesize_trending_courses(enriched_deltas)
    trending_courses = []
    for c in raw_courses:
        cid = c["course_id"]
        app = approvals.get(cid, {})
        draft_file = os.path.join(DRAFTS_DIR, f"{cid}.md")
        mkt = intel_by_eco.get(c["ecosystem"], {})
        enriched_course = {
            **c,
            "approval_status": app.get("status", "Pending"),
            "assigned_champion": app.get("champion", c["suggested_champion"]),
            "lesson4_stage": app.get("lesson4_stage", "Not Started"),
            "reviewer_notes": app.get("notes", ""),
            "has_draft": os.path.exists(draft_file),
            "draft_file": draft_file if os.path.exists(draft_file) else "",
            "demand_score": mkt.get("demand_score", 78),
            "hiring_signal": mkt.get("hiring_signal", "High"),
            "market_maturity": mkt.get("market_maturity", "Production Ready"),
            "opportunity_score": mkt.get("opportunity_score", 80),
            "opportunity_quadrant": mkt.get("opportunity_quadrant", "High Growth"),
            "saturation": mkt.get("saturation", "Medium"),
            "rate_band": mkt.get("rate_band", ""),
            "top_roles": mkt.get("top_roles", ""),
            "buyer_pain_points": mkt.get("buyer_pain_points", []),
            "topic4_lab_hook": mkt.get("topic4_lab_hook", ""),
            "pain_signal_count": mkt.get("pain_signal_count", 0),
            "top_pain_themes": mkt.get("top_pain_themes", []),
            "target_buyer": mkt.get("target_buyer", ""),
            "recommended_format": mkt.get("recommended_format", ""),
            "recommended_price": mkt.get("recommended_price", ""),
        }
        bp = build_course_blueprint(enriched_course, mkt)
        enriched_course["blueprint"] = bp["blueprint"]
        enriched_course["total_topics"] = bp["total_topics"]
        enriched_course["total_mins"] = bp["total_mins"]
        zip_path = os.path.join(FACTORY_DIR, f"{cid}_KU_HO_Pack.zip")
        enriched_course["has_factory_pack"] = os.path.exists(zip_path)
        trending_courses.append(enriched_course)

    # Build 10-Ecosystem Readiness Scorecard & C-Suite Highlights
    ecosystem_scorecard = []
    for eco in ecosystems:
        ename = eco["name"]
        e_deltas = [d for d in enriched_deltas if d["ecosystem_name"] == ename]
        e_courses = [c for c in trending_courses if c["ecosystem"] == ename]
        e_approved = sum(1 for x in (e_deltas + e_courses) if x["approval_status"] in ("Approved", "In Progress"))
        # Prefer official vendor announcements over 0-star GitHub repos for executive highlight
        vendor_first = [d for d in e_deltas if not d["title"].startswith("[GitHub]")]
        top_pick = (vendor_first or e_deltas)[0] if (vendor_first or e_deltas) else None
        mkt = intel_by_eco.get(ename, {})
        mkt["linked_courses"] = [
            {
                "course_id": c["course_id"],
                "proposed_title": c["proposed_title"],
                "approval_status": c["approval_status"],
            }
            for c in e_courses
        ]
        ecosystem_scorecard.append({
            "ecosystem": ename,
            "roadmap_stage": eco["roadmap_stage"],
            "champion": eco["default_champion"],
            "market_signals": len(e_deltas),
            "trending_courses": len(e_courses),
            "approved_actions": e_approved,
            "opportunity_score": mkt.get("opportunity_score", 80),
            "opportunity_quadrant": mkt.get("opportunity_quadrant", "High Growth"),
            "market_maturity": mkt.get("market_maturity", "Production Ready"),
            "target_buyer": mkt.get("target_buyer", ""),
            "recommended_format": mkt.get("recommended_format", ""),
            "recommended_price": mkt.get("recommended_price", ""),
            "top_highlight": top_pick["title"] if top_pick else "Monitoring active",
            "top_url": top_pick["url"] if top_pick else "",
        })

    executive_highlights = [
        d for d in enriched_deltas
        if not d["title"].startswith("[GitHub]") or "★)" not in d["title"] or "(0★)" not in d["title"]
    ][:8]

    est_hours_saved = round(digest.get("sources_ok", 0) * 0.5 + len(enriched_deltas) * 0.25, 1)
    costing_stack = build_costing_stack(
        ecosystems,
        digest.get("sources_total", 0),
        est_hours_saved,
        competitor_intel.get("rows", []),
    )

    high_priority = [d for d in enriched_deltas if d["impact"] == "High" and d["approval_status"] == "Pending"]
    outdated = [d for d in enriched_deltas if d["category"] == "OUTDATED_LESSON_ALERT"]
    twin_brief = {
        "headline": f"Monitoring {len(ecosystems)} enterprise ecosystems against {digest.get('baseline_curriculum_items', 0)} existing lessons/agents.",
        "estimated_hours_saved": est_hours_saved,
        "recommendations": [
            f"Review {len(trending_courses)} trending new course opportunities detected across the market.",
            f"Triage {len(high_priority)} High-Impact pending deltas for First Champion assignment.",
            f"Audit {len(outdated)} existing SAP lessons flagged for potential UI/API updates.",
        ],
    }

    lifecycle_matrix = build_lifecycle_matrix(enriched_deltas, digest.get("run_date"))

    activity_logs = _load_activity_logs()
    scheduled_tasks = _load_scheduled_tasks()
    running_tasks = [x for x in activity_logs if x.get("status") == "Running"]
    current_task = running_tasks[0] if running_tasks else (activity_logs[0] if activity_logs else None)

    ai_usage = get_ai_usage_summary(STATE_DIR)
    last_scan_entry = next(
        (
            x for x in activity_logs
            if x.get("status") == "Completed"
            and any(k in str(x.get("task_name", "")).lower() for k in ("market scan", "ecosystem scan", "daily 16-track"))
        ),
        None,
    )
    last_scan_at = (last_scan_entry or {}).get("timestamp") or digest.get("run_date") or ""
    last_doc_gen_at = (
        (ai_usage.get("recent_runs") or [{}])[0].get("timestamp", "")
        if ai_usage.get("recent_runs") else ""
    )

    return {
        "run_date": digest.get("run_date"),
        "report_date": digest.get("run_date"),
        "last_scan_at": last_scan_at,
        "last_doc_gen_at": last_doc_gen_at,
        "baseline_curriculum_items": digest.get("baseline_curriculum_items", 0),
        "sources_total": digest.get("sources_total", 0),
        "sources_ok": digest.get("sources_ok", 0),
        "summary": digest.get("summary", {}),
        "approval_counts": status_counts,
        "artifacts": digest.get("artifacts", {}),
        "ecosystems": ecosystems,
        "ecosystem_scorecard": ecosystem_scorecard,
        "executive_highlights": executive_highlights,
        "trending_courses": trending_courses,
        "lifecycle_matrix": lifecycle_matrix,
        "competitor_intel": competitor_intel,
        "costing_stack": costing_stack,
        "rss_config": load_rss_config(STATE_DIR),
        "ai_provider": get_ai_provider_status(),
        "ai_usage": ai_usage,
        "activity_logs": activity_logs,
        "scheduled_tasks": scheduled_tasks,
        "current_task": current_task,
        "twin_brief": twin_brief,
        "deltas": enriched_deltas,
        "source_health": digest.get("source_health", []),
        "n8n": {
            "workflow_name": "Monitor 10 Enterprise Ecosystems Daily",
            "workflow_id": "wYgEWH933bzCHkNR",
            "workflow_url": "https://n8n.tayanasolutions.com/workflow/wYgEWH933bzCHkNR",
            "data_table": "market_radar_deltas",
            "data_table_id": "apRz3w5YknOiWtA5",
        },
        "radar_running": _RADAR_LOCK.locked(),
    }


def _build_approved_markdown() -> str:
    state = _build_dashboard_state()
    today = datetime.now(IST).strftime("%Y-%m-%d")
    approved_courses = [c for c in state["trending_courses"] if c["approval_status"] in ("Approved", "In Progress")]
    approved = [d for d in state["deltas"] if d["approval_status"] in ("Approved", "In Progress")]
    lines = [
        f"# Tayana Academy — Daily Digital Twin Update ({today})",
        "",
        f"- **Approved Trending Courses:** {len(approved_courses)}",
        f"- **Approved / In-Progress Market Deltas:** {len(approved)}",
        f"- **Baseline Curriculum Indexed:** {state['baseline_curriculum_items']} lessons/agents",
        "",
    ]
    if approved_courses:
        lines.extend(["## Approved Trending Courses", ""])
        for idx, c in enumerate(approved_courses, start=1):
            lines.append(
                f"{idx}. **[{c['approval_status']} | {c['ecosystem']} | Trend {c['trend_score']}/100]** "
                f"{c['proposed_title']} — Champion: **{c['assigned_champion']}**"
            )
            lines.append(f"   - {c['why_trending']}")
        lines.append("")

    if not approved and not approved_courses:
        lines.append("_No items approved yet. Approve trending courses or deltas in the Control Dashboard to generate the daily brief._")
        return "\n".join(lines)

    if approved:
        lines.extend(["## Approved Market Deltas & Lab Candidates", ""])
        for idx, d in enumerate(approved, start=1):
            champ = d["assigned_champion"] or "Unassigned"
            lines.append(
                f"{idx}. **[{d['approval_status']} | {d['ecosystem_name']} | {d['impact']}]** "
                f"[{d['title']}]({d['url']})"
            )
            lines.append(f"   - **Champion:** {champ} | **Action:** {d['recommended_action']}")
            if d["reviewer_notes"]:
                lines.append(f"   - **Notes:** {d['reviewer_notes']}")
    return "\n".join(lines)


def _generate_course_draft_file(course_id: str) -> tuple[str, str]:
    state = _build_dashboard_state()
    course = next((c for c in state["trending_courses"] if c["course_id"] == course_id), None)
    if course is None:
        raise ValueError(f"Unknown course_id: {course_id}")

    os.makedirs(DRAFTS_DIR, exist_ok=True)
    draft_path = os.path.join(DRAFTS_DIR, f"{course_id}.md")
    today = datetime.now(IST).strftime("%Y-%m-%d")

    blueprint = course.get("blueprint") or []
    total_topics = course.get("total_topics", len(blueprint))
    total_mins = course.get("total_mins", sum(t.get("mins", 0) for t in blueprint))
    lines = [
        f"# Dynamic {total_topics}-Topic Course Specification — {course['proposed_title']}",
        "",
        f"- **Generated by:** Tayana Academy Digital Twin ({today})",
        f"- **Ecosystem:** {course['ecosystem']}",
        f"- **Total Scope:** {total_topics} topics · {total_mins} min (dynamically sized from competitor gaps, pain points & market evidence)",
        f"- **Market Trend Score:** {course['trend_score']}/100 ({course['signal_count']} industry updates)",
        f"- **Opportunity Score:** {course.get('opportunity_score', 80)}/100 ({course.get('opportunity_quadrant', 'High Growth')} · {course.get('market_maturity', 'Production Ready')})",
        f"- **Commercial Packaging:** {course.get('recommended_format', '')} · {course.get('recommended_price', '')} (Buyer: {course.get('target_buyer', '')})",
        f"- **Assigned First Champion:** {course['assigned_champion']}",
        f"- **Capstone Milestone Status:** {course.get('lesson4_stage', 'Not Started')}",
        f"- **Capstone Lab Hook:** {course.get('topic4_lab_hook', '')}",
        f"- **Target Roles:** {course['target_roles']}",
        "",
        "## Why This Course Is Trending Now",
        course["why_trending"],
        "",
        "## Practitioner Pain Points Addressed",
        *[f"- {p}" for p in (course.get("buyer_pain_points") or [])],
        "",
        f"## {total_topics}-Topic Dynamic Curriculum & Lesson Blueprint",
    ]
    for t in blueprint:
        tag = f" [{t.get('source_tag', 'Core')}]" if t.get("source_tag") else ""
        lines.append(f"### {t.get('num')}: {t.get('title')} ({t.get('mins', 45)} min · {t.get('type', 'Lab')}){tag}")
        for les in t.get("lessons") or []:
            lines.append(f"- {les}")
        lines.append("")
    lines.extend(["", "## Market Evidence & Reference Links"])
    for s in course["supporting_items"]:
        lines.append(f"- **[{s['impact']}]** [{s['title']}]({s['url']}) ({s['published_at']})")
    lines.extend([
        "",
        "## First Champion Execution Checklist (Topic 4 Standard)",
        "- [ ] Validate vendor API / studio workflow in sandbox",
        "- [ ] Record end-to-end walkthrough + architecture diagram",
        "- [ ] Package prompt templates, n8n/Python starter repo, and assessment rubric",
    ])
    content = "\n".join(lines) + "\n"
    with open(draft_path, "w", encoding="utf-8") as f:
        f.write(content)
    return draft_path, content


class RadarDashboardHandler(BaseHTTPRequestHandler):
    def log_message(self, format: str, *args: Any) -> None:
        return

    def _send_json_with_headers(
        self,
        payload: Any,
        status: int = 200,
        extra_headers: Dict[str, str] | None = None,
    ) -> None:
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        body, is_gz = _gzip_if_accepted(
            body,
            "application/json; charset=utf-8",
            self.headers.get("Accept-Encoding", ""),
        )
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Cache-Control", "no-store, no-cache, must-revalidate")
        self.send_header("Vary", "Accept-Encoding")
        if is_gz:
            self.send_header("Content-Encoding", "gzip")
        self.send_header("Content-Length", str(len(body)))
        if extra_headers:
            for k, v in extra_headers.items():
                self.send_header(k, v)
        self.end_headers()
        self.wfile.write(body)
        if getattr(self, "path", "").startswith("/api/") or status >= 400:
            t0 = getattr(self, "_req_start", None)
            dur_ms = round((time.monotonic() - t0) * 1000, 1) if t0 is not None else None
            log_payload = {
                "event": "http_request",
                "method": getattr(self, "command", ""),
                "path": urlparse(getattr(self, "path", "")).path,
                "status": status,
                "duration_ms": dur_ms,
                "ip": self._client_ip(),
            }
            if status >= 500:
                logger.error("%s", json.dumps(log_payload))
            elif status >= 400:
                logger.warning("%s", json.dumps(log_payload))
            else:
                logger.info("%s", json.dumps(log_payload))

    def _send_json(self, payload: Any, status: int = 200) -> None:
        self._send_json_with_headers(payload, status=status)

    def _send_file(self, path: str, content_type: str, download_name: str | None = None) -> None:
        if not os.path.exists(path):
            self._send_json({"error": "File not found"}, status=404)
            return
        with open(path, "rb") as f:
            data = f.read()
        is_gz = False
        if not download_name:
            data, is_gz = _gzip_if_accepted(
                data,
                content_type,
                self.headers.get("Accept-Encoding", ""),
            )
        self.send_response(HTTPStatus.OK)
        self.send_header("Content-Type", content_type)
        if not download_name:
            self.send_header("Cache-Control", "no-store, no-cache, must-revalidate")
            self.send_header("Vary", "Accept-Encoding")
        if is_gz:
            self.send_header("Content-Encoding", "gzip")
        self.send_header("Content-Length", str(len(data)))
        if download_name:
            self.send_header("Content-Disposition", f'attachment; filename="{download_name}"')
        self.end_headers()
        self.wfile.write(data)

    def _read_json_body(self) -> Dict[str, Any]:
        length = int(self.headers.get("Content-Length", "0"))
        raw = self.rfile.read(length) if length > 0 else b"{}"
        return json.loads(raw.decode("utf-8"))

    def _client_ip(self) -> str:
        fwd = self.headers.get("X-Forwarded-For", "").strip()
        if fwd:
            return fwd.split(",", 1)[0].strip()
        return self.client_address[0] if self.client_address else "unknown"

    def _extract_admin_token(self) -> str:
        auth = self.headers.get("Authorization", "").strip()
        if auth.lower().startswith("bearer "):
            return auth[7:].strip()
        hdr = self.headers.get("X-Admin-Token", "").strip()
        if hdr:
            return hdr
        raw_cookie = self.headers.get("Cookie", "")
        if raw_cookie:
            jar = SimpleCookie()
            try:
                jar.load(raw_cookie)
                if ADMIN_COOKIE_NAME in jar:
                    return jar[ADMIN_COOKIE_NAME].value.strip()
            except Exception:
                pass
        return ""

    def _is_authorized(self) -> bool:
        expected = _get_admin_token()
        if not expected:
            return True
        return _token_matches(self._extract_admin_token(), expected)

    def _is_https(self) -> bool:
        return self.headers.get("X-Forwarded-Proto", "").lower() == "https"

    def do_GET(self) -> None:
        self._req_start = time.monotonic()
        parsed = urlparse(self.path)
        if parsed.path == "/health":
            ai_info = get_ai_provider_status()
            self._send_json({
                "status": "ok",
                "service": "tayana-curriculum-radar-twin",
                "supabase_configured": is_supabase_configured(),
                "ai_provider_configured": bool(ai_info.get("enabled")),
                "ai_provider": ai_info.get("provider", "none"),
                "admin_token_auth": bool(_get_admin_token()),
                "features": {
                    "ai_generation": _feature_enabled("FEATURE_AI_GENERATION", True),
                    "manual_scan": _feature_enabled("FEATURE_MANUAL_SCAN", True),
                },
                "uptime_sec": round(time.monotonic() - _START_TIME, 2),
            })
        elif parsed.path == "/api/auth/status":
            expected = _get_admin_token()
            self._send_json({
                "auth_enabled": bool(expected),
                "authenticated": self._is_authorized(),
            })
        elif parsed.path in ("/", "/index.html"):
            self._send_file(os.path.join(STATIC_DIR, "index.html"), "text/html; charset=utf-8")
        elif parsed.path == "/course":
            self._send_file(os.path.join(STATIC_DIR, "course.html"), "text/html; charset=utf-8")
        elif parsed.path == "/intel":
            self._send_file(os.path.join(STATIC_DIR, "intel.html"), "text/html; charset=utf-8")
        elif parsed.path == "/tayana-logo.png":
            self._send_file(os.path.join(STATIC_DIR, "tayana-logo.png"), "image/png")
        elif parsed.path == "/auth.js":
            self._send_file(os.path.join(STATIC_DIR, "auth.js"), "application/javascript; charset=utf-8")
        elif parsed.path == "/converter":
            self.send_response(302)
            self.send_header("Location", "/converter/")
            self.end_headers()
        elif parsed.path.startswith("/converter/"):
            import mimetypes
            rel = parsed.path[len("/converter/"):] or "index.html"
            conv_root = os.path.abspath(os.path.join(STATIC_DIR, "converter"))
            target = os.path.abspath(os.path.join(conv_root, rel))
            if not target.startswith(conv_root) or not os.path.isfile(target):
                target = os.path.join(conv_root, "index.html")
            ctype, _ = mimetypes.guess_type(target)
            if target.endswith((".js", ".mjs")):
                ctype = "application/javascript; charset=utf-8"
            elif target.endswith(".css"):
                ctype = "text/css; charset=utf-8"
            elif target.endswith(".svg"):
                ctype = "image/svg+xml"
            elif target.endswith(".wasm"):
                ctype = "application/wasm"
            self._send_file(target, ctype or "application/octet-stream")
        elif parsed.path == "/api/state":
            self._send_json(_build_dashboard_state())
        elif parsed.path == "/api/course":
            qs = parse_qs(parsed.query)
            cid = (qs.get("id") or [""])[0]
            state = _build_dashboard_state()
            course = next((c for c in state["trending_courses"] if c["course_id"] == cid), None)
            if not course:
                self._send_json({"error": "Course not found"}, status=404)
                return
            draft_path, md = _generate_course_draft_file(cid)
            all_courses = [{"course_id": c["course_id"], "proposed_title": c["proposed_title"]} for c in state["trending_courses"]]
            self._send_json({"course": course, "markdown": md, "draft_path": draft_path, "all_courses": all_courses, "run_date": state.get("run_date")})
        elif parsed.path == "/api/intel":
            qs = parse_qs(parsed.query)
            track = (qs.get("track") or [""])[0].strip()
            state = _build_dashboard_state()
            rows = state.get("competitor_intel", {}).get("rows", [])
            row = next((r for r in rows if r["ecosystem"].lower() == track.lower()), None)
            if not row:
                self._send_json({"error": "Track not found"}, status=404)
                return
            top_deltas = [d for d in state.get("deltas", []) if d["ecosystem_name"].lower() == track.lower()][:8]
            all_tracks = [r["ecosystem"] for r in rows]
            self._send_json({"intel": row, "top_deltas": top_deltas, "all_tracks": all_tracks, "run_date": state.get("run_date")})
        elif parsed.path == "/api/export-approved":
            md = _build_approved_markdown()
            self._send_json({"markdown": md})
        elif parsed.path == "/api/download/xlsx":
            digest = _load_latest_digest()
            raw_path = digest.get("artifacts", {}).get("excel", "")
            fname = os.path.basename(raw_path.replace("\\", "/")) if raw_path else ""
            xlsx_path = os.path.join(OUTPUT_DIR, fname) if fname else ""
            if not (xlsx_path and os.path.exists(xlsx_path)):
                candidates = sorted(
                    f for f in os.listdir(OUTPUT_DIR)
                    if f.startswith("daily_digest_") and f.endswith(".xlsx")
                ) if os.path.isdir(OUTPUT_DIR) else []
                xlsx_path = os.path.join(OUTPUT_DIR, candidates[-1]) if candidates else ""
                fname = os.path.basename(xlsx_path) if xlsx_path else "daily_digest.xlsx"
            self._send_file(
                xlsx_path,
                "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                fname or "daily_digest.xlsx",
            )
        elif parsed.path == "/api/download/md":
            digest = _load_latest_digest()
            raw_path = digest.get("artifacts", {}).get("markdown", "")
            fname = os.path.basename(raw_path.replace("\\", "/")) if raw_path else ""
            md_path = os.path.join(OUTPUT_DIR, fname) if fname else ""
            if not (md_path and os.path.exists(md_path)):
                candidates = sorted(
                    f for f in os.listdir(OUTPUT_DIR)
                    if f.startswith("daily_digest_") and f.endswith(".md")
                ) if os.path.isdir(OUTPUT_DIR) else []
                md_path = os.path.join(OUTPUT_DIR, candidates[-1]) if candidates else ""
                fname = os.path.basename(md_path) if md_path else "daily_digest.md"
            self._send_file(md_path, "text/markdown; charset=utf-8", fname or "daily_digest.md")
        elif parsed.path == "/api/download/factory":
            qs = parse_qs(parsed.query)
            cid = os.path.basename((qs.get("id") or [""])[0].strip())
            mode = (qs.get("mode") or ["both"])[0].strip().lower()
            suffix = "KU_HO_Pack" if mode == "both" else ("HO_Pack" if mode == "ho" else "KU_Pack")
            zip_path = os.path.join(FACTORY_DIR, f"{cid}_{suffix}.zip")
            self._send_file(zip_path, "application/zip", f"{cid}_{suffix}.zip")
        elif parsed.path == "/api/download/factory-file":
            qs = parse_qs(parsed.query)
            cid = os.path.basename((qs.get("id") or [""])[0].strip())
            fname = os.path.basename((qs.get("file") or [""])[0].strip())
            fpath = os.path.join(FACTORY_DIR, cid, "single_topics", fname)
            ctype = "text/markdown; charset=utf-8" if fname.endswith(".md") else "application/zip"
            self._send_file(fpath, ctype, fname)
        elif parsed.path == "/api/factory/job":
            qs = parse_qs(parsed.query)
            job_id = (qs.get("id") or [""])[0].strip()
            with _JOBS_LOCK:
                job = dict(_FACTORY_JOBS.get(job_id) or {})
            if not job:
                self._send_json({"ok": False, "error": "Job not found"}, status=404)
                return
            if job.get("status") in ("queued", "running"):
                job["elapsed_sec"] = round(time.monotonic() - job.get("_t0", time.monotonic()), 1)
            job.pop("_t0", None)
            self._send_json({"ok": True, **job})
        elif parsed.path == "/api/list-factory-docs":
            qs = parse_qs(parsed.query)
            cid = os.path.basename((qs.get("id") or [""])[0].strip())
            docs = list_single_topic_docs(FACTORY_DIR, cid)
            approvals = _load_approvals()
            for d in docs:
                key = f"docreview::{cid}::{d.get('file_name', '')}"
                app = approvals.get(key) or {}
                d["reviewed_status"] = app.get("status", "")
                d["reviewed_at"] = app.get("updated_at", "")
                d["reviewed_notes"] = app.get("notes", "")
            self._send_json({"ok": True, "docs": docs})
        elif parsed.path == "/view-doc" or parsed.path == "/api/download/html":
            qs = parse_qs(parsed.query)
            cid = os.path.basename((qs.get("id") or [""])[0].strip())
            fname = os.path.basename((qs.get("file") or [""])[0].strip())
            try:
                doc_data = read_single_topic_docs(FACTORY_DIR, cid, fname)
                state = _build_dashboard_state()
                course = next((c for c in state["trending_courses"] if c["course_id"] == cid), None)
                approvals = _load_approvals()
                rev = approvals.get(f"docreview::{cid}::{fname}") or {}
                docs_meta = list_single_topic_docs(FACTORY_DIR, cid)
                meta = next((d for d in docs_meta if d.get("file_name") == fname), {})
                sidebar_docs = [
                    {
                        "file_name": d.get("file_name", ""),
                        "mode": d.get("mode", "ku"),
                        "topic_index": int(d.get("topic_index") or 0),
                        "reviewed": (approvals.get(f"docreview::{cid}::{d.get('file_name', '')}") or {}).get("status", "") == "Approved",
                    }
                    for d in sorted(docs_meta, key=lambda x: (int(x.get("topic_index") or 0), x.get("mode", "")))
                ]
                html_out = render_master_course_html(
                    course_id=cid,
                    title=(course["proposed_title"] if course else fname),
                    ecosystem=(course["ecosystem"] if course else ""),
                    mode=doc_data.get("mode", meta.get("mode", "ku")),
                    file_name=fname,
                    files=doc_data.get("files") or {},
                    topic_index=int(meta.get("topic_index") or 0),
                    champion=(course.get("assigned_champion", "") if course else ""),
                    updated_at=meta.get("updated_at", ""),
                    review_status=rev.get("status", ""),
                    review_notes=rev.get("notes", ""),
                    all_docs=sidebar_docs,
                )
                raw = html_out.encode("utf-8")
                is_gz = False
                is_dl = parsed.path == "/api/download/html"
                if not is_dl:
                    raw, is_gz = _gzip_if_accepted(
                        raw,
                        "text/html; charset=utf-8",
                        self.headers.get("Accept-Encoding", ""),
                    )
                self.send_response(HTTPStatus.OK)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                if is_dl:
                    dl_name = os.path.splitext(fname)[0] + ".html"
                    self.send_header("Content-Disposition", f'attachment; filename="{dl_name}"')
                else:
                    self.send_header("Cache-Control", "no-store, no-cache, must-revalidate")
                    self.send_header("Vary", "Accept-Encoding")
                if is_gz:
                    self.send_header("Content-Encoding", "gzip")
                self.send_header("Content-Length", str(len(raw)))
                self.end_headers()
                self.wfile.write(raw)
            except Exception as exc:
                self._send_json({"ok": False, "error": str(exc)}, status=404)
        elif parsed.path == "/api/preview-topic-doc":
            qs = parse_qs(parsed.query)
            cid = os.path.basename((qs.get("id") or [""])[0].strip())
            fname = os.path.basename((qs.get("file") or [""])[0].strip())
            try:
                data = read_single_topic_docs(FACTORY_DIR, cid, fname)
                self._send_json({"ok": True, **data})
            except Exception as exc:
                self._send_json({"error": str(exc)}, status=404)
        else:
            self._send_json({"error": "Not found"}, status=404)

    def do_POST(self) -> None:
        self._req_start = time.monotonic()
        parsed = urlparse(self.path)
        client_ip = self._client_ip()

        # Login / logout endpoints for optional RADAR_ADMIN_TOKEN gate
        if parsed.path == "/api/auth/login":
            ok, retry_after = _RATE_LIMITER.allow(f"auth:{client_ip}", max_requests=10, window_sec=60.0)
            if not ok:
                self._send_json_with_headers(
                    {"ok": False, "error": "Too many login attempts. Please wait and retry."},
                    status=429,
                    extra_headers={"Retry-After": str(retry_after)},
                )
                return
            expected = _get_admin_token()
            if not expected:
                self._send_json({"ok": True, "auth_enabled": False, "authenticated": True})
                return
            body = self._read_json_body()
            candidate = str(body.get("token", "")).strip()
            if not _token_matches(candidate, expected):
                logger.warning("Failed admin login attempt from %s", client_ip)
                self._send_json({"ok": False, "error": "Invalid admin token"}, status=401)
                return
            cookie_flags = "HttpOnly; SameSite=Lax; Path=/; Max-Age=43200"
            if self._is_https():
                cookie_flags += "; Secure"
            self._send_json_with_headers(
                {"ok": True, "auth_enabled": True, "authenticated": True},
                status=200,
                extra_headers={"Set-Cookie": f"{ADMIN_COOKIE_NAME}={candidate}; {cookie_flags}"},
            )
            return

        if parsed.path == "/api/auth/logout":
            cookie_flags = "HttpOnly; SameSite=Lax; Path=/; Max-Age=0"
            if self._is_https():
                cookie_flags += "; Secure"
            self._send_json_with_headers(
                {"ok": True, "authenticated": not bool(_get_admin_token())},
                status=200,
                extra_headers={"Set-Cookie": f"{ADMIN_COOKIE_NAME}=; {cookie_flags}"},
            )
            return

        # Rate limiting (stricter on AI generation & scan triggers)
        expensive = _is_expensive_post(parsed.path)
        limit_key = f"{'exp' if expensive else 'gen'}:{client_ip}"
        limit_max = 10 if expensive else 60
        allowed, retry_after = _RATE_LIMITER.allow(limit_key, max_requests=limit_max, window_sec=60.0)
        if not allowed:
            logger.warning("Rate limit hit (%s) path=%s ip=%s", limit_max, parsed.path, client_ip)
            self._send_json_with_headers(
                {
                    "ok": False,
                    "error": f"Rate limit exceeded ({limit_max}/min). Retry in {retry_after}s.",
                },
                status=429,
                extra_headers={"Retry-After": str(retry_after)},
            )
            return

        # Optional RBAC / Admin Token gate (only active when RADAR_ADMIN_TOKEN env var is set)
        if not self._is_authorized():
            logger.warning("Unauthorized POST blocked path=%s ip=%s", parsed.path, client_ip)
            self._send_json(
                {"ok": False, "error": "Authentication required (set Authorization: Bearer <token> or sign in)."},
                status=401,
            )
            return

        # Feature flag gates (disable expensive operations without redeploying)
        if parsed.path in ("/api/generate-factory-pack", "/api/generate-course-draft"):
            if not _feature_enabled("FEATURE_AI_GENERATION", True):
                self._send_json(
                    {"ok": False, "error": "AI generation is temporarily disabled (FEATURE_AI_GENERATION=false)."},
                    status=503,
                )
                return
        elif parsed.path == "/api/run-radar":
            if not _feature_enabled("FEATURE_MANUAL_SCAN", True):
                self._send_json(
                    {"ok": False, "error": "Manual radar scan is temporarily disabled (FEATURE_MANUAL_SCAN=false)."},
                    status=503,
                )
                return

        if parsed.path == "/api/approve":
            body = self._read_json_body()
            item_ids = body.get("item_ids") or ([body["item_id"]] if body.get("item_id") else [])
            if not item_ids:
                self._send_json({"error": "item_id or item_ids required"}, status=400)
                return
            status = body.get("status", "Approved")
            champion = body.get("champion")
            notes = body.get("notes")
            lesson4_stage = body.get("lesson4_stage")
            now = datetime.now(IST).strftime("%Y-%m-%d %H:%M IST")

            with _STATE_LOCK:
                approvals = _load_approvals()
                for iid in item_ids:
                    entry = approvals.get(iid, {})
                    if status is not None:
                        entry["status"] = status
                    if champion is not None:
                        entry["champion"] = champion
                    if notes is not None:
                        entry["notes"] = notes
                    if lesson4_stage is not None:
                        entry["lesson4_stage"] = lesson4_stage
                    entry["updated_at"] = now
                    approvals[iid] = entry
                _save_approvals(approvals)

            if status is None and lesson4_stage is not None:
                task_label = f"Topic 4 Lifecycle ({lesson4_stage})"
                detail_msg = f"Updated {len(item_ids)} item(s) to lifecycle stage '{lesson4_stage}'" + (f" · Champion: {champion}" if champion else "")
            else:
                task_label = f"Approval Update ({status})"
                detail_msg = f"Updated {len(item_ids)} item(s) to '{status}'" + (f" · Champion: {champion}" if champion else "")
            _record_activity(
                task_name=task_label,
                status="Completed",
                actor=champion or "Reviewer",
                duration_sec=0.05,
                details=detail_msg,
            )
            self._send_json({"ok": True, "updated": len(item_ids), "state": _build_dashboard_state()})

        elif parsed.path == "/api/run-radar":
            body = self._read_json_body()
            ignore_seen = bool(body.get("ignore_seen", False))
            eco = body.get("ecosystem")
            if not _RADAR_LOCK.acquire(blocking=False):
                self._send_json({"ok": False, "error": "Radar scan already in progress"}, status=409)
                return
            t0 = time.monotonic()
            lid = _record_activity(
                task_name="Daily Ecosystem Scan & Lifecycle Audit",
                status="Running",
                actor="Digital Twin Agent",
                details="Polling 10 enterprise ecosystems, indexing baseline, and classifying New / Retire / Replace items...",
            )
            try:
                argv = []
                if ignore_seen:
                    argv.append("--ignore-seen")
                if eco:
                    argv.extend(["--ecosystem", str(eco)])
                run_radar_main(argv)
                elapsed = time.monotonic() - t0
                _record_activity(
                    task_name="Daily Ecosystem Scan & Lifecycle Audit",
                    status="Completed",
                    actor="Digital Twin Agent",
                    duration_sec=elapsed,
                    details="Completed 10-ecosystem scan, trending course synthesis, and New / Retire / Replace classification.",
                    log_id=lid,
                )
            except Exception as exc:
                _record_activity(
                    task_name="Daily Ecosystem Scan & Lifecycle Audit",
                    status="Failed",
                    actor="Digital Twin Agent",
                    duration_sec=time.monotonic() - t0,
                    details=str(exc)[:200],
                    log_id=lid,
                )
                raise
            finally:
                _RADAR_LOCK.release()
            self._send_json({"ok": True, "state": _build_dashboard_state()})
        elif parsed.path == "/api/generate-factory-pack":
            body = self._read_json_body()
            cid = body.get("course_id")
            mode = (body.get("mode") or "both").strip().lower()
            topic_index = body.get("topic_index")
            review_feedback = str(body.get("review_feedback") or "").strip()
            use_ai = bool(body.get("use_ai", False))
            is_async = bool(body.get("async", False))
            if not cid:
                self._send_json({"error": "course_id required"}, status=400)
                return

            state = _build_dashboard_state()
            course = next((c for c in state["trending_courses"] if c["course_id"] == cid), None)
            if course is None:
                self._send_json({"error": f"Unknown course_id: {cid}"}, status=404)
                return

            def _execute_factory_job(progress_cb: Any = None) -> Dict[str, Any]:
                t0 = time.monotonic()
                if topic_index is not None:
                    res = generate_single_topic_pack(
                        course,
                        FACTORY_DIR,
                        int(topic_index),
                        mode=mode,
                        review_feedback=review_feedback,
                    )
                    u = res.get("usage") or {}
                    cost_note = (
                        f" · {u.get('total_tokens', 0)} tok · ${u.get('cost_usd', 0):.4f}"
                        if u.get("total_tokens", 0) > 0 else ""
                    )
                    _record_activity(
                        task_name=f"Single Topic Doc ({mode.upper()} · Topic {topic_index})",
                        status="Completed",
                        actor="Course Architect Factory",
                        duration_sec=time.monotonic() - t0,
                        details=f"{course['proposed_title']} -> {res['file_name']}{cost_note}",
                    )
                    return {
                        "ok": True,
                        "course_id": cid,
                        "mode": mode,
                        "topic_index": int(topic_index),
                        "file_name": res["file_name"],
                        "generated_by": res.get("generated_by", "template"),
                        "usage": u,
                        "download_url": f"/api/download/factory-file?id={cid}&file={res['file_name']}",
                    }

                res = generate_factory_package(
                    course,
                    FACTORY_DIR,
                    mode=mode,
                    use_ai=use_ai,
                    progress_cb=progress_cb,
                )
                cost_note = (
                    f" · AI {res['ai_generated_count']} topics · {res['total_tokens']} tok · ${res['total_cost_usd']:.4f}"
                    if res.get("use_ai") and res.get("total_tokens", 0) > 0 else ""
                )
                _record_activity(
                    task_name=f"Curriculum Factory Pack ({mode.upper()}{' · AI' if use_ai else ''})",
                    status="Completed" if res["ok"] else "Failed",
                    actor="Course Architect Factory",
                    duration_sec=time.monotonic() - t0,
                    details=(
                        f"{course['proposed_title']}: {res['ho_projects']} HO projects + "
                        f"{res['ku_modules']} KU modules{cost_note}"
                    ),
                )
                return {
                    "ok": res["ok"],
                    "mode": res["mode"],
                    "course_id": cid,
                    "use_ai": res.get("use_ai", False),
                    "ai_generated_count": res.get("ai_generated_count", 0),
                    "total_tokens": res.get("total_tokens", 0),
                    "total_cost_usd": res.get("total_cost_usd", 0.0),
                    "ho_projects": res["ho_projects"],
                    "ku_modules": res["ku_modules"],
                    "file_name": res["zip_name"],
                    "download_url": f"/api/download/factory?id={cid}&mode={res['mode']}",
                    "ho_verify": res["ho_verify"],
                    "ku_verify": res["ku_verify"],
                }

            if is_async:
                job_id = uuid.uuid4().hex[:12]
                t_start = time.monotonic()
                with _JOBS_LOCK:
                    if len(_FACTORY_JOBS) >= _MAX_FACTORY_JOBS:
                        oldest = next(iter(_FACTORY_JOBS))
                        _FACTORY_JOBS.pop(oldest, None)
                    _FACTORY_JOBS[job_id] = {
                        "job_id": job_id,
                        "course_id": cid,
                        "mode": mode,
                        "topic_index": int(topic_index) if topic_index is not None else None,
                        "status": "queued",
                        "progress": {"done": 0, "total": 0, "label": "Starting…"},
                        "elapsed_sec": 0.0,
                        "result": None,
                        "error": None,
                        "_t0": t_start,
                    }

                def _progress_cb(done: int, total: int, label: str) -> None:
                    with _JOBS_LOCK:
                        if job_id in _FACTORY_JOBS:
                            _FACTORY_JOBS[job_id]["progress"] = {"done": done, "total": total, "label": label}

                def _worker() -> None:
                    with _JOBS_LOCK:
                        if job_id in _FACTORY_JOBS:
                            _FACTORY_JOBS[job_id]["status"] = "running"
                    try:
                        payload = _execute_factory_job(progress_cb=_progress_cb)
                        with _JOBS_LOCK:
                            if job_id in _FACTORY_JOBS:
                                _FACTORY_JOBS[job_id]["status"] = "done"
                                _FACTORY_JOBS[job_id]["result"] = payload
                                _FACTORY_JOBS[job_id]["elapsed_sec"] = round(time.monotonic() - t_start, 1)
                    except Exception as exc:
                        logger.error("Async factory job %s failed: %s", job_id, exc)
                        with _JOBS_LOCK:
                            if job_id in _FACTORY_JOBS:
                                _FACTORY_JOBS[job_id]["status"] = "error"
                                _FACTORY_JOBS[job_id]["error"] = str(exc)
                                _FACTORY_JOBS[job_id]["elapsed_sec"] = round(time.monotonic() - t_start, 1)

                threading.Thread(target=_worker, daemon=True).start()
                self._send_json({"ok": True, "job_id": job_id, "status": "queued"}, status=202)
                return

            try:
                self._send_json(_execute_factory_job())
            except Exception as exc:
                self._send_json({"error": str(exc)}, status=500)
        elif parsed.path == "/api/save-topic-doc":
            body = self._read_json_body()
            cid = body.get("course_id", "")
            fname = body.get("file_name", "")
            doc_key = body.get("doc_key", "")
            content = body.get("content", "")
            if not (cid and fname and doc_key):
                self._send_json({"error": "course_id, file_name, and doc_key required"}, status=400)
                return
            try:
                res = save_single_topic_doc(FACTORY_DIR, cid, fname, doc_key, content)
                _record_activity(
                    task_name="Course Doc Edited",
                    status="Completed",
                    actor="Reviewer",
                    duration_sec=0.05,
                    details=f"Updated {res['doc_key']} in {res['file_name']}",
                )
                self._send_json(res)
            except Exception as exc:
                self._send_json({"error": str(exc)}, status=500)
        elif parsed.path == "/api/review-topic-doc":
            body = self._read_json_body()
            cid = os.path.basename(str(body.get("course_id", "")).strip())
            fname = os.path.basename(str(body.get("file_name", "")).strip())
            mode = str(body.get("mode", "")).strip().lower()
            topic_index = int(body.get("topic_index") or 0)
            use_ai = bool(body.get("use_ai", False))
            if not (cid and fname):
                self._send_json({"ok": False, "error": "course_id and file_name required"}, status=400)
                return
            try:
                t0 = time.monotonic()
                doc_data = read_single_topic_docs(FACTORY_DIR, cid, fname)
                state = _build_dashboard_state()
                course = next((c for c in state["trending_courses"] if c["course_id"] == cid), None)
                course_title = course["proposed_title"] if course else cid
                review = review_topic_doc(
                    course_id=cid,
                    course_title=course_title,
                    file_name=fname,
                    mode=mode or doc_data.get("mode", "ku"),
                    files=doc_data.get("files") or {},
                    topic_index=topic_index,
                    use_ai=use_ai,
                )
                _record_activity(
                    task_name=f"Course Review Twin ({'AI Deep' if use_ai else 'Rubric'} · {review['mode'].upper()})",
                    status="Completed",
                    actor="Course Review Twin",
                    duration_sec=time.monotonic() - t0,
                    details=f"{fname} -> Score {review['score']}/100 ({review['verdict']})",
                )
                self._send_json(review)
            except Exception as exc:
                logger.error("Course Review Twin failed: %s", exc)
                self._send_json({"ok": False, "error": str(exc)}, status=500)
        elif parsed.path == "/api/generate-course-draft":
            body = self._read_json_body()
            cid = body.get("course_id")
            if not cid:
                self._send_json({"error": "course_id required"}, status=400)
                return
            try:
                t0 = time.monotonic()
                draft_path, content = _generate_course_draft_file(cid)
                with _STATE_LOCK:
                    approvals = _load_approvals()
                    entry = approvals.get(cid, {})
                    if entry.get("status", "Pending") == "Pending":
                        entry["status"] = "Approved"
                    entry["updated_at"] = datetime.now(IST).strftime("%Y-%m-%d %H:%M IST")
                    approvals[cid] = entry
                    _save_approvals(approvals)
                _record_activity(
                    task_name="Generate Course Requirement & Outline",
                    status="Completed",
                    actor="Digital Twin Agent",
                    duration_sec=time.monotonic() - t0,
                    details=f"Generated 4-module outline for {cid} -> {os.path.basename(draft_path)}",
                )
                self._send_json({
                    "ok": True,
                    "draft_path": draft_path,
                    "markdown": content,
                    "state": _build_dashboard_state(),
                })
            except ValueError as exc:
                self._send_json({"ok": False, "error": str(exc)}, status=404)
        elif parsed.path == "/api/schedule":
            body = self._read_json_body()
            task_id = body.get("task_id")
            action = body.get("action")  # toggle | run_now | add
            tasks = _load_scheduled_tasks()
            if action == "add":
                tname = (body.get("task_name") or "").strip()
                cadence = (body.get("cadence") or "Daily at 08:30 IST").strip()
                engine = (body.get("engine") or "Digital Twin Scheduler").strip()
                desc = (body.get("description") or "Custom scheduled monitoring & approval task.").strip()
                if not tname:
                    self._send_json({"ok": False, "error": "task_name required"}, status=400)
                    return
                new_task = {
                    "task_id": f"sched-{uuid.uuid4().hex[:6]}",
                    "task_name": tname,
                    "cadence": cadence,
                    "next_run": _compute_next_ist_run(cadence),
                    "engine": engine,
                    "status": "Scheduled",
                    "description": desc,
                }
                tasks.append(new_task)
                _save_scheduled_tasks(tasks)
                _record_activity(
                    task_name=f"Added Schedule: {tname}",
                    status="Completed",
                    actor="User / Reviewer",
                    duration_sec=0.02,
                    details=f"Cadence: {cadence} ({engine})",
                )
                self._send_json({"ok": True, "state": _build_dashboard_state()})
                return
            target = next((t for t in tasks if t["task_id"] == task_id), None)
            if not target:
                self._send_json({"ok": False, "error": "Unknown task_id"}, status=404)
                return
            if action == "toggle":
                target["status"] = "Paused" if target["status"] == "Scheduled" else "Scheduled"
                _save_scheduled_tasks(tasks)
                _record_activity(
                    task_name=f"Schedule {target['status']}: {target['task_name']}",
                    status="Completed",
                    actor="User / Reviewer",
                    duration_sec=0.02,
                    details=f"Cadence: {target['cadence']}",
                )
            elif action == "run_now":
                if task_id == "sched-daily-scan":
                    if not _RADAR_LOCK.acquire(blocking=False):
                        self._send_json({"ok": False, "error": "Radar scan is already running"}, status=409)
                        return
                    t0 = time.monotonic()
                    try:
                        run_radar_main([])
                        _record_activity(
                            task_name=target["task_name"],
                            status="Completed",
                            actor="Scheduled Trigger (Manual Run)",
                            duration_sec=time.monotonic() - t0,
                            details="Executed full 16-track market scan and refreshed Pending approvals.",
                        )
                    except Exception as exc:
                        _record_activity(
                            task_name=target["task_name"],
                            status="Failed",
                            actor="Scheduled Trigger (Manual Run)",
                            duration_sec=time.monotonic() - t0,
                            details=str(exc)[:200],
                        )
                        self._send_json({"ok": False, "error": str(exc)}, status=500)
                        return
                    finally:
                        _RADAR_LOCK.release()
                elif task_id == "sched-lifecycle-audit":
                    t0 = time.monotonic()
                    try:
                        digest = _load_latest_digest()
                        lm = build_lifecycle_matrix(digest.get("deltas", []), digest.get("run_date"))
                        _record_activity(
                            task_name=target["task_name"],
                            status="Completed",
                            actor="Scheduled Trigger (Manual Run)",
                            duration_sec=time.monotonic() - t0,
                            details=f"Verified lifecycle audit: {lm['new_count']} New, {lm['retire_count']} To Be Retired.",
                        )
                    except Exception as exc:
                        _record_activity(
                            task_name=target["task_name"],
                            status="Failed",
                            actor="Scheduled Trigger (Manual Run)",
                            duration_sec=time.monotonic() - t0,
                            details=str(exc)[:200],
                        )
                        self._send_json({"ok": False, "error": str(exc)}, status=500)
                        return
                elif task_id == "sched-exec-brief":
                    t0 = time.monotonic()
                    try:
                        md = _build_approved_markdown()
                        if not md or not md.strip():
                            raise RuntimeError("Generated executive brief was empty.")
                        os.makedirs(OUTPUT_DIR, exist_ok=True)
                        brief_path = os.path.join(OUTPUT_DIR, "executive_brief_latest.md")
                        with open(brief_path, "w", encoding="utf-8") as f:
                            f.write(md)
                        _record_activity(
                            task_name=target["task_name"],
                            status="Completed",
                            actor="Scheduled Trigger (Manual Run)",
                            duration_sec=time.monotonic() - t0,
                            details=f"Generated executive_brief_latest.md ({len(md)} bytes).",
                        )
                    except Exception as exc:
                        _record_activity(
                            task_name=target["task_name"],
                            status="Failed",
                            actor="Scheduled Trigger (Manual Run)",
                            duration_sec=time.monotonic() - t0,
                            details=str(exc)[:200],
                        )
                        self._send_json({"ok": False, "error": str(exc)}, status=500)
                        return
                elif task_id == "sched-competitor-intel":
                    t0 = time.monotonic()
                    try:
                        digest = _load_latest_digest()
                        ecos = _load_ecosystems()
                        ci = build_competitor_intel(ecos, digest.get("deltas", []))
                        rows = ci.get("rows", [])
                        if not rows:
                            raise RuntimeError("Competitor intel returned zero tracks.")
                        total_comps = sum(len(r.get("competitors", [])) for r in rows)
                        _record_activity(
                            task_name=target["task_name"],
                            status="Completed",
                            actor="Scheduled Trigger (Manual Run)",
                            duration_sec=time.monotonic() - t0,
                            details=f"Verified {len(rows)} tracks and {total_comps} competitor offerings.",
                        )
                    except Exception as exc:
                        _record_activity(
                            task_name=target["task_name"],
                            status="Failed",
                            actor="Scheduled Trigger (Manual Run)",
                            duration_sec=time.monotonic() - t0,
                            details=str(exc)[:200],
                        )
                        self._send_json({"ok": False, "error": str(exc)}, status=500)
                        return
                elif task_id == "sched-supabase-sync":
                    t0 = time.monotonic()
                    if not is_supabase_configured():
                        _record_activity(
                            task_name=target["task_name"],
                            status="Not connected",
                            actor="Scheduled Trigger (Manual Run)",
                            duration_sec=0,
                            details="Set SUPABASE_URL and SUPABASE_SERVICE_ROLE_KEY in .env / Render.",
                        )
                        self._send_json({"ok": False, "error": "Supabase not configured"}, status=501)
                        return
                    try:
                        approvals = _load_approvals()
                        ok = upsert_approvals_db(approvals) if approvals else True
                        if not ok:
                            raise RuntimeError("Supabase approvals upsert returned error.")
                        _record_activity(
                            task_name=target["task_name"],
                            status="Completed",
                            actor="Scheduled Trigger (Manual Run)",
                            duration_sec=time.monotonic() - t0,
                            details=f"Synced {len(approvals)} approval(s) and verified Supabase Postgres connectivity.",
                        )
                    except Exception as exc:
                        _record_activity(
                            task_name=target["task_name"],
                            status="Failed",
                            actor="Scheduled Trigger (Manual Run)",
                            duration_sec=time.monotonic() - t0,
                            details=str(exc)[:200],
                        )
                        self._send_json({"ok": False, "error": str(exc)}, status=500)
                        return
                else:
                    _record_activity(
                        task_name=target["task_name"],
                        status="Not connected",
                        actor="Scheduled Trigger (Manual Run)",
                        duration_sec=0,
                        details="No execution handler configured.",
                    )
                    self._send_json({"ok": False, "error": "Job not connected"}, status=501)
                    return
            self._send_json({"ok": True, "state": _build_dashboard_state()})
        elif parsed.path == "/api/rss-config":
            body = self._read_json_body()
            action = body.get("action")  # save_params | add_source | remove_source
            cfg = load_rss_config(STATE_DIR)
            if action == "save_params":
                params = cfg.get("params", {})
                params["timeout_sec"] = max(3, min(60, int(body.get("timeout_sec", params.get("timeout_sec", 12)))))
                params["max_items_per_feed"] = max(3, min(50, int(body.get("max_items_per_feed", params.get("max_items_per_feed", 15)))))
                params["lookback_days"] = max(1, min(30, int(body.get("lookback_days", params.get("lookback_days", 7)))))
                params["dedup_enabled"] = bool(body.get("dedup_enabled", True))
                cfg["params"] = params
                save_rss_config(STATE_DIR, cfg)
                _record_activity(
                    task_name="Updated RSS Feed Parameters",
                    status="Completed",
                    actor="User / Reviewer",
                    duration_sec=0.02,
                    details=f"Timeout: {params['timeout_sec']}s · Max items: {params['max_items_per_feed']} · Lookback: {params['lookback_days']}d · Dedup: {params['dedup_enabled']}",
                )
            elif action == "add_source":
                eid = (body.get("ecosystem_id") or "").strip()
                name = (body.get("name") or "").strip()
                stype = (body.get("type") or "rss").strip()
                url = (body.get("url") or "").strip()
                if not eid or not name or not url:
                    self._send_json({"ok": False, "error": "ecosystem_id, name, and url are required"}, status=400)
                    return
                custom = cfg.get("custom_sources", [])
                custom.append({"ecosystem_id": eid, "name": name, "type": stype, "url": url})
                cfg["custom_sources"] = custom
                save_rss_config(STATE_DIR, cfg)
                _record_activity(
                    task_name=f"Added Feed: {name}",
                    status="Completed",
                    actor="User / Reviewer",
                    duration_sec=0.02,
                    details=f"{eid} ({stype}): {url}",
                )
            elif action == "remove_source":
                eid = (body.get("ecosystem_id") or "").strip()
                url = (body.get("url") or "").strip()
                cfg["custom_sources"] = [
                    s for s in cfg.get("custom_sources", [])
                    if not (s.get("ecosystem_id") == eid and s.get("url") == url)
                ]
                save_rss_config(STATE_DIR, cfg)
                _record_activity(
                    task_name="Removed Custom RSS Feed",
                    status="Completed",
                    actor="User / Reviewer",
                    duration_sec=0.02,
                    details=f"{eid}: {url}",
                )
            else:
                self._send_json({"ok": False, "error": "Unknown action"}, status=400)
                return
            self._send_json({"ok": True, "state": _build_dashboard_state()})
        else:
            self._send_json({"error": "Not found"}, status=404)


def _should_run_daily_scan(
    digest_date: str,
    ist_date: str,
    ist_hour: int,
    last_run_date: str,
) -> tuple[bool, bool]:
    """Return (should_run, is_catchup). Only triggers at or after 08:00 IST."""
    if last_run_date == ist_date:
        return False, False
    is_stale = bool(digest_date and digest_date < ist_date and ist_hour >= 8)
    if ist_hour == 8:
        return True, False
    if is_stale:
        return True, True
    return False, False


def _scheduler_loop() -> None:
    """Runs daily scan at/after 08:00 IST (never at midnight) and logs any errors."""
    last_run_date = ""
    while True:
        try:
            now_ist = datetime.now(IST)
            ist_hour = now_ist.hour
            ist_date = now_ist.strftime("%Y-%m-%d")
            digest_date = (_load_latest_digest().get("run_date") or "")
            should_run, is_stale = _should_run_daily_scan(digest_date, ist_date, ist_hour, last_run_date)
            if should_run:
                tasks = _load_scheduled_tasks()
                scan_task = next((t for t in tasks if t["task_id"] == "sched-daily-scan"), None)
                if scan_task and scan_task.get("status") == "Scheduled":
                    if _RADAR_LOCK.acquire(blocking=False):
                        t0 = time.monotonic()
                        trigger_note = (
                            f"Auto catch-up scan (missed 08:00 IST window; previous digest {digest_date})"
                            if is_stale
                            else "Scheduled 08:00 IST scan"
                        )
                        lid = _record_activity(
                            task_name="Scheduled Daily 10-Ecosystem Market Scan",
                            status="Running",
                            actor="Automated Scheduler",
                            details=f"Running {trigger_note} across all 16 tracks…",
                        )
                        try:
                            run_radar_main([])
                            _record_activity(
                                task_name="Scheduled Daily 10-Ecosystem Market Scan",
                                status="Completed",
                                actor="Automated Scheduler",
                                duration_sec=time.monotonic() - t0,
                                details=f"Completed {trigger_note} and lifecycle audit.",
                                log_id=lid,
                            )
                            if is_supabase_configured():
                                approvals = _load_approvals()
                                if approvals:
                                    sb_ok = upsert_approvals_db(approvals)
                                    _record_activity(
                                        task_name="Supabase Cloud State Sync",
                                        status="Completed" if sb_ok else "Failed",
                                        actor="Automated Scheduler",
                                        duration_sec=0.1,
                                        details=f"Synced {len(approvals)} approval record(s) to Supabase." if sb_ok else "Supabase sync returned error — see server logs.",
                                    )
                        except Exception as scan_exc:
                            logger.error("Scheduled daily scan failed: %s", scan_exc)
                            _record_activity(
                                task_name="Scheduled Daily 10-Ecosystem Market Scan",
                                status="Failed",
                                actor="Automated Scheduler",
                                duration_sec=time.monotonic() - t0,
                                details=str(scan_exc)[:240],
                                log_id=lid,
                            )
                        finally:
                            _RADAR_LOCK.release()
                    last_run_date = ist_date
        except Exception as exc:
            logger.error("Scheduler loop error: %s", exc)
        time.sleep(60)


def main() -> None:
    default_port = int(os.environ.get("PORT", "8765"))
    default_host = "0.0.0.0" if os.environ.get("PORT") else "127.0.0.1"
    parser = argparse.ArgumentParser(description="Start Market & Ecosystem Radar Control Dashboard")
    parser.add_argument("--host", default=default_host)
    parser.add_argument("--port", type=int, default=default_port)
    args = parser.parse_args()

    logging.basicConfig(
        level=os.environ.get("LOG_LEVEL", "INFO").upper(),
        format="%(asctime)s %(levelname)s %(name)s — %(message)s",
    )
    sb_ok = is_supabase_configured()
    auth_on = bool(_get_admin_token())
    logger.info(
        "Startup config: supabase_configured=%s, admin_token_auth=%s",
        sb_ok,
        auth_on,
    )

    threading.Thread(target=_scheduler_loop, daemon=True).start()
    server = ThreadingHTTPServer((args.host, args.port), RadarDashboardHandler)
    print(f"Tayana Academy Radar Dashboard running at http://{args.host}:{args.port}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
