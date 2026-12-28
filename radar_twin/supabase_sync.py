"""Generates idempotent SQL upserts (and optional REST sync) for Supabase Digital Twin tables."""

from __future__ import annotations

import json
import logging
import os
from typing import Any, Dict, List

import requests
import yaml

from .analyzer import synthesize_trending_courses
from .fetcher import _load_dotenv_if_needed
from .tracker_loader import load_curriculum_baseline

logger = logging.getLogger("radar_twin.supabase")
_MISSING_CONFIG_WARNED = False


def _sb_config() -> tuple[str, str]:
    global _MISSING_CONFIG_WARNED
    _load_dotenv_if_needed()
    url = os.environ.get("SUPABASE_URL", "").strip().rstrip("/")
    key = os.environ.get("SUPABASE_SERVICE_ROLE_KEY", "").strip()
    if not (url and key) and not _MISSING_CONFIG_WARNED:
        _MISSING_CONFIG_WARNED = True
        missing = [
            name
            for name, val in (
                ("SUPABASE_URL", url),
                ("SUPABASE_SERVICE_ROLE_KEY", key),
            )
            if not val
        ]
        logger.warning(
            "Supabase persistence disabled — missing env var(s): %s. "
            "Generated docs, edits, usage logs, and approvals will only be saved on local disk.",
            ", ".join(missing),
        )
    return url, key


def _log_sb_failure(op: str, resp: requests.Response) -> None:
    snippet = (resp.text or "").strip().replace("\n", " ")[:300]
    logger.error("Supabase %s failed: HTTP %s — %s", op, resp.status_code, snippet)


def is_supabase_configured() -> bool:
    url, key = _sb_config()
    return bool(url and key)


def _sb_headers(prefer: str = "return=representation") -> Dict[str, str]:
    _, key = _sb_config()
    return {
        "apikey": key,
        "Authorization": f"Bearer {key}",
        "Content-Type": "application/json",
        "Prefer": prefer,
    }


def upsert_generated_docs(
    course_id: str,
    topic_index: int,
    mode: str,
    file_name: str,
    docs: Dict[str, str],
    generated_by: str = "template",
) -> bool:
    """Persist all Markdown docs for a generated KU/HO topic into public.radar_generated_docs."""
    url, key = _sb_config()
    if not (url and key and docs):
        return False
    rows = [
        {
            "course_id": course_id,
            "topic_index": int(topic_index),
            "mode": mode.lower(),
            "file_name": file_name,
            "doc_key": doc_key,
            "content": content,
            "generated_by": generated_by,
        }
        for doc_key, content in docs.items()
    ]
    try:
        resp = requests.post(
            f"{url}/rest/v1/radar_generated_docs?on_conflict=course_id,file_name,doc_key",
            headers=_sb_headers("resolution=merge-duplicates,return=minimal"),
            json=rows,
            timeout=15,
        )
        if not resp.ok:
            _log_sb_failure("upsert_generated_docs", resp)
        return resp.ok
    except Exception as exc:
        logger.error("Supabase upsert_generated_docs exception: %s", exc)
        return False


def list_generated_docs_db(course_id: str) -> List[Dict[str, Any]]:
    url, key = _sb_config()
    if not (url and key):
        return []
    try:
        resp = requests.get(
            f"{url}/rest/v1/radar_generated_docs",
            headers=_sb_headers(),
            params={
                "select": "file_name,mode,topic_index,generated_by,updated_at,content",
                "course_id": f"eq.{course_id}",
                "order": "updated_at.desc",
            },
            timeout=10,
        )
        if not resp.ok:
            _log_sb_failure("list_generated_docs_db", resp)
            return []
        seen: Dict[str, Dict[str, Any]] = {}
        for r in resp.json():
            fn = r.get("file_name", "")
            if not fn:
                continue
            cur = seen.get(fn)
            sz = len((r.get("content") or "").encode("utf-8"))
            if cur is None:
                seen[fn] = {
                    "file_name": fn,
                    "mode": r.get("mode", "ku"),
                    "topic_index": int(r.get("topic_index", 0)),
                    "size_bytes": sz,
                    "updated_at": str(r.get("updated_at", ""))[:16].replace("T", " ") + " UTC",
                    "download_url": f"/api/download/factory-file?id={course_id}&file={fn}",
                    "stored_in": "supabase",
                }
            else:
                cur["size_bytes"] += sz
        return list(seen.values())
    except Exception:
        return []


def read_generated_docs_db(course_id: str, file_name: str) -> Dict[str, str]:
    url, key = _sb_config()
    if not (url and key):
        return {}
    try:
        resp = requests.get(
            f"{url}/rest/v1/radar_generated_docs",
            headers=_sb_headers(),
            params={
                "select": "doc_key,content",
                "course_id": f"eq.{course_id}",
                "file_name": f"eq.{file_name}",
                "order": "doc_key.asc",
            },
            timeout=10,
        )
        if not resp.ok:
            _log_sb_failure("read_generated_docs_db", resp)
            return {}
        return {r["doc_key"]: r["content"] for r in resp.json() if r.get("doc_key")}
    except Exception:
        return {}


def save_generated_doc_db(course_id: str, file_name: str, doc_key: str, content: str) -> bool:
    url, key = _sb_config()
    if not (url and key):
        return False
    try:
        resp = requests.patch(
            f"{url}/rest/v1/radar_generated_docs",
            headers=_sb_headers("return=minimal"),
            params={
                "course_id": f"eq.{course_id}",
                "file_name": f"eq.{file_name}",
                "doc_key": f"eq.{doc_key}",
            },
            json={"content": content},
            timeout=10,
        )
        if not resp.ok:
            _log_sb_failure("save_generated_doc_db", resp)
        return resp.ok
    except Exception as exc:
        logger.error("Supabase save_generated_doc_db exception: %s", exc)
        return False


def insert_ai_usage_db(entry: Dict[str, Any]) -> bool:
    url, key = _sb_config()
    if not (url and key):
        return False
    try:
        resp = requests.post(
            f"{url}/rest/v1/radar_ai_usage_log",
            headers=_sb_headers("return=minimal"),
            json={
                "timestamp_ist": entry.get("timestamp", ""),
                "course_id": entry.get("course_id", ""),
                "course_title": entry.get("course_title", ""),
                "topic_index": int(entry.get("topic_index", 0)),
                "mode": entry.get("mode", "KU"),
                "file_name": entry.get("file_name", ""),
                "provider": entry.get("provider", ""),
                "model": entry.get("model", ""),
                "input_tokens": int(entry.get("input_tokens", 0)),
                "output_tokens": int(entry.get("output_tokens", 0)),
                "total_tokens": int(entry.get("total_tokens", 0)),
                "cost_usd": float(entry.get("cost_usd", 0.0)),
            },
            timeout=10,
        )
        if not resp.ok:
            _log_sb_failure("insert_ai_usage_db", resp)
        return resp.ok
    except Exception as exc:
        logger.error("Supabase insert_ai_usage_db exception: %s", exc)
        return False


def list_ai_usage_db(limit: int = 200) -> List[Dict[str, Any]]:
    url, key = _sb_config()
    if not (url and key):
        return []
    try:
        resp = requests.get(
            f"{url}/rest/v1/radar_ai_usage_log",
            headers=_sb_headers(),
            params={
                "select": "timestamp_ist,course_id,course_title,topic_index,mode,file_name,provider,model,input_tokens,output_tokens,total_tokens,cost_usd",
                "order": "created_at.desc",
                "limit": str(limit),
            },
            timeout=10,
        )
        if not resp.ok:
            _log_sb_failure("list_ai_usage_db", resp)
            return []
        return [
            {
                "timestamp": r.get("timestamp_ist", ""),
                "course_id": r.get("course_id", ""),
                "course_title": r.get("course_title", ""),
                "topic_index": int(r.get("topic_index", 0)),
                "mode": r.get("mode", "KU"),
                "file_name": r.get("file_name", ""),
                "provider": r.get("provider", ""),
                "model": r.get("model", ""),
                "input_tokens": int(r.get("input_tokens", 0)),
                "output_tokens": int(r.get("output_tokens", 0)),
                "total_tokens": int(r.get("total_tokens", 0)),
                "cost_usd": float(r.get("cost_usd", 0.0)),
            }
            for r in resp.json()
        ]
    except Exception:
        return []


def upsert_approvals_db(approvals: Dict[str, Dict[str, Any]]) -> bool:
    url, key = _sb_config()
    if not (url and key and approvals):
        return False
    rows = [
        {
            "item_id": iid,
            "status": str(entry.get("status", "Pending")),
            "champion": str(entry.get("champion", "")),
            "notes": str(entry.get("notes", "")),
            "lesson4_stage": str(entry.get("lesson4_stage", "Not Started")),
            "updated_at_ist": str(entry.get("updated_at", "")),
        }
        for iid, entry in approvals.items()
    ]
    try:
        resp = requests.post(
            f"{url}/rest/v1/radar_approvals?on_conflict=item_id",
            headers=_sb_headers("resolution=merge-duplicates,return=minimal"),
            json=rows,
            timeout=12,
        )
        if not resp.ok:
            _log_sb_failure("upsert_approvals_db", resp)
        return resp.ok
    except Exception as exc:
        logger.error("Supabase upsert_approvals_db exception: %s", exc)
        return False


def load_approvals_db() -> Dict[str, Dict[str, Any]]:
    url, key = _sb_config()
    if not (url and key):
        return {}
    try:
        resp = requests.get(
            f"{url}/rest/v1/radar_approvals",
            headers=_sb_headers(),
            params={"select": "item_id,status,champion,notes,lesson4_stage,updated_at_ist"},
            timeout=10,
        )
        if not resp.ok:
            _log_sb_failure("load_approvals_db", resp)
            return {}
        return {
            r["item_id"]: {
                "status": r.get("status", "Pending"),
                "champion": r.get("champion", ""),
                "notes": r.get("notes", ""),
                "lesson4_stage": r.get("lesson4_stage", "Not Started"),
                "updated_at": r.get("updated_at_ist", ""),
            }
            for r in resp.json()
            if r.get("item_id")
        }
    except Exception:
        return {}


def _sql_str(val: Any) -> str:
    s = "" if val is None else str(val)
    return "'" + s.replace("'", "''") + "'"


def _sql_json(val: Any) -> str:
    return _sql_str(json.dumps(val, ensure_ascii=False)) + "::jsonb"


def build_seed_sql(workspace_dir: str) -> str:
    pkg_dir = os.path.join(workspace_dir, "radar_twin")
    with open(os.path.join(pkg_dir, "ecosystems.yaml"), "r", encoding="utf-8") as f:
        ecosystems = yaml.safe_load(f).get("ecosystems", [])

    with open(os.path.join(pkg_dir, "output", "daily_digest_latest.json"), "r", encoding="utf-8") as f:
        digest = json.load(f)

    approvals_path = os.path.join(pkg_dir, "state", "approvals.json")
    approvals: Dict[str, Dict[str, Any]] = {}
    if os.path.exists(approvals_path):
        with open(approvals_path, "r", encoding="utf-8") as f:
            approvals = json.load(f)

    deltas = digest.get("deltas", [])
    courses = synthesize_trending_courses(deltas)
    curriculum = load_curriculum_baseline(workspace_dir)

    stmts: List[str] = []

    for e in ecosystems:
        stmts.append(
            "INSERT INTO public.radar_ecosystems (id, name, priority, roadmap_stage, default_champion, platforms) VALUES ("
            f"{_sql_str(e['id'])}, {_sql_str(e['name'])}, {_sql_str(e.get('priority', 'medium'))}, "
            f"{_sql_str(e.get('roadmap_stage', '2027 Expansion'))}, {_sql_str(e.get('default_champion', 'First Champion'))}, "
            f"{_sql_json(e.get('platforms', []))}) "
            "ON CONFLICT (id) DO UPDATE SET name=EXCLUDED.name, priority=EXCLUDED.priority, "
            "roadmap_stage=EXCLUDED.roadmap_stage, default_champion=EXCLUDED.default_champion, platforms=EXCLUDED.platforms, updated_at=now();"
        )

    for d in deltas:
        app = approvals.get(d["item_id"], {})
        stmts.append(
            "INSERT INTO public.radar_deltas (item_id, ecosystem_id, ecosystem_name, category, impact, impact_score, title, url, source_name, published_at, summary, matched_lessons, recommended_action, approval_status, assigned_champion, reviewer_notes) VALUES ("
            f"{_sql_str(d['item_id'])}, {_sql_str(d['ecosystem_id'])}, {_sql_str(d['ecosystem_name'])}, "
            f"{_sql_str(d['category'])}, {_sql_str(d['impact'])}, {int(d.get('impact_score', 0))}, "
            f"{_sql_str(d['title'])}, {_sql_str(d.get('url', ''))}, {_sql_str(d.get('source_name', ''))}, "
            f"{_sql_str(d.get('published_at', ''))}, {_sql_str(d.get('summary', ''))}, "
            f"{_sql_json(d.get('matched_lessons', []))}, {_sql_str(d.get('recommended_action', ''))}, "
            f"{_sql_str(app.get('status', 'Pending'))}, {_sql_str(app.get('champion', ''))}, {_sql_str(app.get('notes', ''))}) "
            "ON CONFLICT (item_id) DO UPDATE SET impact_score=EXCLUDED.impact_score, matched_lessons=EXCLUDED.matched_lessons, updated_at=now();"
        )

    for c in courses:
        app = approvals.get(c["course_id"], {})
        stmts.append(
            "INSERT INTO public.radar_trending_courses (course_id, ecosystem, proposed_title, trend_score, signal_count, target_roles, why_trending, modules_outline, supporting_items, approval_status, assigned_champion, reviewer_notes) VALUES ("
            f"{_sql_str(c['course_id'])}, {_sql_str(c['ecosystem'])}, {_sql_str(c['proposed_title'])}, "
            f"{int(c.get('trend_score', 0))}, {int(c.get('signal_count', 0))}, {_sql_str(c.get('target_roles', ''))}, "
            f"{_sql_str(c.get('why_trending', ''))}, {_sql_json(c.get('modules_outline', []))}, "
            f"{_sql_json(c.get('supporting_items', []))}, {_sql_str(app.get('status', 'Pending'))}, "
            f"{_sql_str(app.get('champion', c['suggested_champion']))}, {_sql_str(app.get('notes', ''))}) "
            "ON CONFLICT (course_id) DO UPDATE SET trend_score=EXCLUDED.trend_score, signal_count=EXCLUDED.signal_count, updated_at=now();"
        )

    stmts.append("TRUNCATE TABLE public.radar_curriculum_baseline RESTART IDENTITY;")
    for item in curriculum:
        stmts.append(
            "INSERT INTO public.radar_curriculum_baseline (source_file, course, topic, lesson) VALUES ("
            f"{_sql_str(item.source_file)}, {_sql_str(item.course)}, {_sql_str(item.topic)}, {_sql_str(item.lesson)});"
        )

    return "\n".join(stmts)


if __name__ == "__main__":
    ws = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    sql = build_seed_sql(ws)
    out = os.path.join(ws, "scratch", "seed_supabase.sql")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(sql)
    print(f"Wrote {len(sql)} bytes to {out}")
