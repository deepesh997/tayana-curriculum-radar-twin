"""Generates idempotent SQL upserts (and optional REST sync) for Supabase Digital Twin tables."""

from __future__ import annotations

import json
import os
from typing import Any, Dict, List

import yaml

from .analyzer import synthesize_trending_courses
from .tracker_loader import load_curriculum_baseline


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
