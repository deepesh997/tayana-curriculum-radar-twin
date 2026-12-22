"""Classifies fetched market items against existing curriculum trackers and scores curriculum impact."""

from __future__ import annotations

import hashlib
import re
from dataclasses import dataclass, field
from typing import Any, Dict, List

from .fetcher import RawItem
from .tracker_loader import CurriculumItem, _tokenize

AGENTIC_SIGNALS = {
    "agent", "agents", "agentic", "autonomous", "copilot", "joule", "agentforce",
    "now assist", "illuminate", "mcp", "model context protocol", "fastmcp", "llm",
    "generative ai", "genai", "ai", "rag", "workflow", "orchestration", "automation",
    "studio", "sdk", "api", "odata", "rest", "webhook", "connector", "plugin",
}

UPDATE_CHANGE_SIGNALS = {
    "release", "released", "update", "updated", "new version", "deprecated",
    "deprecation", "breaking", "ga", "general availability", "preview", "v2", "2026", "2027",
    "migration", "upgrade", "redesign", "ui", "api", "cli",
}

CASE_SIGNALS = {
    "case study", "customer", "industry", "use case", "implementation", "blueprint",
    "reference architecture", "sample", "template", "playbook", "success story",
    "finance", "supply chain", "procurement", "hr", "hcm", "manufacturing", "retail",
    "service", "sales", "invoice", "order", "ticket",
}


@dataclass
class DeltaItem:
    item_id: str
    ecosystem_id: str
    ecosystem_name: str
    category: str  # NEW_AGENTIC_FEATURE | OUTDATED_LESSON_ALERT | NEW_CLIENT_CASE
    impact: str    # High | Medium | Low
    impact_score: int
    title: str
    url: str
    source_name: str
    published_at: str
    summary: str
    matched_lessons: List[str] = field(default_factory=list)
    recommended_action: str = ""


def _lesson_belongs_to_ecosystem(eco_name: str, source_file: str, course: str = "") -> bool:
    """Prevent vendor-specific baseline trackers (e.g. SAP Joule) from matching other ecosystems."""
    eco_l = (eco_name or "").strip().lower()
    src_l = f"{source_file or ''} {course or ''}".lower()

    if any(tok in src_l for tok in ("sap_", "sap ", "joule", "discovery center", "s/4hana", "btp")):
        return eco_l == "sap"
    if "n8n" in src_l:
        return eco_l in {"low-code", "low_code"}
    if any(tok in src_l for tok in ("dynamics", "d365", "power automate", "copilot studio")):
        return eco_l in {"microsoft dynamics", "microsoft_dynamics"}
    if "servicenow" in src_l:
        return eco_l == "servicenow"
    if any(tok in src_l for tok in ("salesforce", "agentforce")):
        return eco_l == "salesforce"
    if "oracle" in src_l:
        return eco_l == "oracle"
    if "workday" in src_l:
        return eco_l == "workday"
    if "netsuite" in src_l:
        return eco_l == "netsuite"
    if "acumatica" in src_l:
        return eco_l == "acumatica"
    if "syspro" in src_l:
        return eco_l == "syspro"
    if "sage" in src_l:
        return eco_l == "sage"
    return True


def _count_hits(text_lower: str, phrases: set[str]) -> int:
    return sum(1 for p in phrases if p in text_lower)


def analyze_items(
    raw_items: List[RawItem],
    ecosystems: List[Dict[str, Any]],
    curriculum: List[CurriculumItem],
) -> List[DeltaItem]:
    """Filter, classify, and rank raw items into actionable curriculum deltas."""
    eco_map = {e["id"]: e for e in ecosystems}
    deltas: List[DeltaItem] = []

    for item in raw_items:
        eco_cfg = eco_map.get(item.ecosystem_id, {})
        eco_kw = set(k.lower() for k in eco_cfg.get("keywords", []))
        eco_priority = eco_cfg.get("priority", "medium")

        combined = f"{item.title} {item.summary}"
        combined_lower = combined.lower()
        tokens = _tokenize(combined)

        agentic_hits = _count_hits(combined_lower, AGENTIC_SIGNALS)
        eco_hits = _count_hits(combined_lower, eco_kw)
        update_hits = _count_hits(combined_lower, UPDATE_CHANGE_SIGNALS)
        case_hits = _count_hits(combined_lower, CASE_SIGNALS)

        # Skip pure non-AI/non-technical PR noise
        if agentic_hits == 0 and item.source_type != "github":
            continue

        # Match against existing curriculum lessons from the SAME ecosystem only
        lesson_matches: list[tuple[int, str]] = []
        for curr in curriculum:
            if not _lesson_belongs_to_ecosystem(item.ecosystem_name, curr.source_file, curr.course):
                continue
            overlap = tokens & curr.keywords
            # Require meaningful overlap (>= 3 shared non-stopword tokens)
            if len(overlap) >= 3:
                label = f"{curr.source_file}: {curr.lesson or curr.topic}"
                lesson_matches.append((len(overlap), label))

        lesson_matches.sort(key=lambda x: x[0], reverse=True)
        top_lessons = [lbl for _, lbl in lesson_matches[:3]]
        max_overlap = lesson_matches[0][0] if lesson_matches else 0

        # Classify into the 3 Daily Delta Digest buckets
        if top_lessons and (update_hits >= 1 or max_overlap >= 4):
            category = "OUTDATED_LESSON_ALERT"
            action = f"Review & update matched lesson(s): {top_lessons[0]}"
        elif case_hits >= 2 or (case_hits >= 1 and item.source_type == "github"):
            category = "NEW_CLIENT_CASE"
            action = f"Convert into hands-on lab/case study for {item.ecosystem_name} First Champion"
        else:
            category = "NEW_AGENTIC_FEATURE"
            action = f"Add to {item.ecosystem_name} curriculum backlog & draft Lesson Requirement Doc"

        # Compute Curriculum Impact Score
        score = agentic_hits * 12 + eco_hits * 8 + update_hits * 6 + case_hits * 6
        if item.source_type == "github":
            score += 10
        if eco_priority == "high":
            score += 15
        if top_lessons:
            score += 12

        if score >= 55:
            impact = "High"
        elif score >= 32:
            impact = "Medium"
        else:
            impact = "Low"

        deltas.append(
            DeltaItem(
                item_id=item.item_id,
                ecosystem_id=item.ecosystem_id,
                ecosystem_name=item.ecosystem_name,
                category=category,
                impact=impact,
                impact_score=score,
                title=item.title,
                url=item.url,
                source_name=item.source_name,
                published_at=item.published_at,
                summary=item.summary,
                matched_lessons=top_lessons,
                recommended_action=action,
            )
        )

    deltas.sort(key=lambda d: (d.impact_score, d.published_at), reverse=True)
    return deltas


THEME_RULES = [
    ("MCP & Agentic Tool Integration", {"mcp", "fastmcp", "tool", "odata", "rest", "api", "connector"}),
    ("Autonomous ERP & Workflow Agents", {"autonomous", "erp", "finance", "supply chain", "procurement", "order", "invoice"}),
    ("Low-Code to Pro-Code Agent Migration", {"copilot studio", "n8n", "power automate", "flow", "langgraph", "pro-code", "low-code"}),
    ("Voice, Video & Multimodal Service Agents", {"voice", "video", "retell", "contact center", "conversation", "support"}),
    ("Agent Governance, Security & Observability", {"governance", "security", "auth", "permission", "eval", "telemetry", "audit", "debug"}),
]


def synthesize_trending_courses(deltas: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Cluster market deltas into actionable Trending New Course proposals."""
    by_eco: Dict[str, List[Dict[str, Any]]] = {}
    for d in deltas:
        by_eco.setdefault(d["ecosystem_name"], []).append(d)

    courses: List[Dict[str, Any]] = []
    for eco_name, items in by_eco.items():
        if not items:
            continue

        # Score themes for this ecosystem
        theme_hits: Dict[str, List[Dict[str, Any]]] = {}
        for item in items:
            txt = f"{item.get('title', '')} {item.get('summary', '')}".lower()
            matched_theme = None
            for theme_name, kw_set in THEME_RULES:
                if any(k in txt for k in kw_set):
                    matched_theme = theme_name
                    break
            if not matched_theme:
                matched_theme = "Enterprise Agentic AI Masterclass"
            theme_hits.setdefault(matched_theme, []).append(item)

        # Pick top 1-2 trending themes per ecosystem
        ranked_themes = sorted(
            theme_hits.items(),
            key=lambda kv: (len(kv[1]), sum(x.get("impact_score", 0) for x in kv[1])),
            reverse=True,
        )

        for theme_name, supporting in ranked_themes[:2]:
            avg_score = round(sum(x.get("impact_score", 0) for x in supporting) / max(len(supporting), 1))
            trend_score = min(99, avg_score + len(supporting) * 4)
            is_low_code = "low-code" in theme_name.lower() or "copilot" in theme_name.lower() or "n8n" in " ".join(
                x.get("title", "").lower() for x in supporting
            )
            suggested_champ = "Deepesh (Low-Code Champion)" if is_low_code else "Durgesh (Pro-Code Champion)"
            slug = hashlib.sha256(f"{eco_name}:{theme_name}".encode("utf-8")).hexdigest()[:8]
            course_id = f"course-{eco_name.lower().replace(' ', '-')}-{slug}"

            top_titles = [s["title"] for s in supporting[:3]]
            courses.append({
                "course_id": course_id,
                "ecosystem": eco_name,
                "proposed_title": f"{eco_name}: {theme_name}",
                "trend_score": trend_score,
                "signal_count": len(supporting),
                "suggested_champion": suggested_champ,
                "target_roles": "Functional Consultants, Solution Architects, Agentic AI Engineers",
                "why_trending": f"{len(supporting)} fresh market signals detected in {eco_name}, led by: {top_titles[0]}",
                "supporting_items": [
                    {"title": s["title"], "url": s["url"], "impact": s["impact"], "published_at": s["published_at"]}
                    for s in supporting[:4]
                ],
                "modules_outline": [
                    f"Module 1: {eco_name} Agentic Architecture & Market Shift",
                    f"Module 2: {theme_name} — Core Patterns & Connectors",
                    f"Module 3: Hands-On Lab (Based on {supporting[0]['source_name']})",
                    "Module 4: Production Governance, Evaluation & First Champion Capstone",
                ],
            })

    courses.sort(key=lambda c: (c["trend_score"], c["signal_count"]), reverse=True)
    return courses


RETIRE_SIGNALS = {
    "deprecated", "deprecation", "retire", "retired", "legacy", "outdated",
    "sunset", "end of life", "eol", "replace", "replaces", "replaced", "migration",
    "migrate", "upgrade", "v1", "old", "less code", "low-code", "chatbot",
}


def build_lifecycle_matrix(deltas: List[Dict[str, Any]], run_date: str | None = None) -> Dict[str, Any]:
    """Classify daily items into What is New, What is to be Retired, and What is the Replacement."""
    new_items: List[Dict[str, Any]] = []
    retire_replace_pairs: List[Dict[str, Any]] = []

    for d in deltas:
        txt = f"{d.get('title', '')} {d.get('summary', '')}".lower()
        is_retire_or_replace = (
            d.get("category") == "OUTDATED_LESSON_ALERT"
            or any(sig in txt for sig in RETIRE_SIGNALS)
        )

        if is_retire_or_replace:
            eco_name = d.get("ecosystem_name", "")
            matched = [
                lbl for lbl in (d.get("matched_lessons") or [])
                if _lesson_belongs_to_ecosystem(eco_name, lbl)
            ]
            to_retire = matched[0] if matched else f"Legacy {eco_name} workflow / static pattern"
            replacement = d.get("title", "")
            reason = (
                "Existing curriculum lesson overlapped by new vendor capability or deprecation signal."
                if matched
                else "Market signal indicates migration from legacy approach to modern agentic architecture."
            )
            retire_replace_pairs.append({
                "item_id": d["item_id"],
                "ecosystem": d["ecosystem_name"],
                "date": d.get("published_at") or run_date or "",
                "to_retire": to_retire,
                "replacement": replacement,
                "replacement_url": d.get("url", ""),
                "impact": d.get("impact", "Medium"),
                "reason": reason,
                "approval_status": d.get("approval_status", "Pending"),
                "assigned_champion": d.get("assigned_champion", ""),
            })
        else:
            new_items.append({
                "item_id": d["item_id"],
                "ecosystem": d["ecosystem_name"],
                "date": d.get("published_at") or run_date or "",
                "title": d.get("title", ""),
                "url": d.get("url", ""),
                "impact": d.get("impact", "Medium"),
                "category": d.get("category", "NEW_AGENTIC_FEATURE"),
                "recommended_action": d.get("recommended_action", ""),
                "approval_status": d.get("approval_status", "Pending"),
            })

    return {
        "run_date": run_date,
        "new_count": len(new_items),
        "retire_count": len(retire_replace_pairs),
        "replacement_count": len(retire_replace_pairs),
        "new_items": new_items[:40],
        "retire_replace_pairs": retire_replace_pairs[:40],
    }
