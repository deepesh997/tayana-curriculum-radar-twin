"""Generates Daily Delta Digest outputs in Markdown, Excel (.xlsx), and n8n-ready JSON."""

from __future__ import annotations

import json
import os
from collections import Counter
from dataclasses import asdict
from datetime import datetime, timezone
from typing import Dict, List

import openpyxl
from openpyxl.styles import Alignment, Font, PatternFill

from .analyzer import DeltaItem
from .fetcher import SourceStatus

CATEGORY_LABELS = {
    "NEW_AGENTIC_FEATURE": "New Agentic Features / Use Cases",
    "OUTDATED_LESSON_ALERT": "Outdated Lesson Alerts (Existing Courses)",
    "NEW_CLIENT_CASE": "New Client / Industry Cases (Lab Candidates)",
}


def write_reports(
    output_dir: str,
    deltas: List[DeltaItem],
    statuses: List[SourceStatus],
    baseline_count: int,
    run_date: str | None = None,
) -> Dict[str, str]:
    """Write .md, .xlsx, and _latest.json reports and return their file paths."""
    os.makedirs(output_dir, exist_ok=True)
    date_str = run_date or datetime.now(timezone.utc).strftime("%Y-%m-%d")

    md_path = os.path.join(output_dir, f"daily_digest_{date_str}.md")
    xlsx_path = os.path.join(output_dir, f"daily_digest_{date_str}.xlsx")
    json_path = os.path.join(output_dir, "daily_digest_latest.json")

    _write_markdown(md_path, deltas, statuses, baseline_count, date_str)
    _write_excel(xlsx_path, deltas, statuses, baseline_count, date_str)
    _write_json(json_path, deltas, statuses, baseline_count, date_str, md_path, xlsx_path)

    return {"markdown": md_path, "excel": xlsx_path, "json": json_path}


def _write_markdown(
    path: str,
    deltas: List[DeltaItem],
    statuses: List[SourceStatus],
    baseline_count: int,
    date_str: str,
) -> None:
    cat_counts = Counter(d.category for d in deltas)
    eco_counts = Counter(d.ecosystem_name for d in deltas)
    ok_sources = sum(1 for s in statuses if s.ok)

    lines: List[str] = [
        f"# Tayana Academy — Market & Ecosystem Radar Daily Digest ({date_str})",
        "",
        f"- **Curriculum Baseline Indexed:** {baseline_count} lessons/agents",
        f"- **Sources Polled:** {ok_sources}/{len(statuses)} succeeded",
        f"- **New Actionable Deltas Flagged:** {len(deltas)}",
        f"  - New Agentic Features: **{cat_counts.get('NEW_AGENTIC_FEATURE', 0)}**",
        f"  - Outdated Lesson Alerts: **{cat_counts.get('OUTDATED_LESSON_ALERT', 0)}**",
        f"  - New Client / Industry Cases: **{cat_counts.get('NEW_CLIENT_CASE', 0)}**",
        "",
        "## Coverage by Ecosystem",
        "",
        "| Ecosystem | Flagged Deltas |",
        "|---|---:|",
    ]
    for eco, cnt in sorted(eco_counts.items(), key=lambda x: (-x[1], x[0])):
        lines.append(f"| {eco} | {cnt} |")
    if not eco_counts:
        lines.append("| (None in this run) | 0 |")

    for cat_key, cat_title in CATEGORY_LABELS.items():
        cat_items = [d for d in deltas if d.category == cat_key]
        lines.extend(["", f"## {cat_title} ({len(cat_items)})", ""])
        if not cat_items:
            lines.append("_No new items in this category for this run._")
            continue
        for idx, d in enumerate(cat_items[:20], start=1):
            lines.append(
                f"{idx}. **[{d.impact} | {d.ecosystem_name}]** [{d.title}]({d.url}) "
                f"— _{d.source_name}_ ({d.published_at})"
            )
            if d.matched_lessons:
                lines.append(f"   - **Matched Existing Course:** `{d.matched_lessons[0]}`")
            lines.append(f"   - **Recommended Action:** {d.recommended_action}")
            if d.summary:
                lines.append(f"   - **Summary:** {d.summary[:220]}...")

    failed = [s for s in statuses if not s.ok]
    if failed:
        lines.extend(["", "## Source Health Warnings", ""])
        for s in failed:
            lines.append(f"- **{s.ecosystem_name} — {s.source_name}** (`{s.url}`): {s.error}")

    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")


def _write_excel(
    path: str,
    deltas: List[DeltaItem],
    statuses: List[SourceStatus],
    baseline_count: int,
    date_str: str,
) -> None:
    wb = openpyxl.Workbook()
    header_fill = PatternFill("solid", fgColor="1F4E78")
    header_font = Font(color="FFFFFF", bold=True)

    # Sheet 1: Daily Delta Digest
    ws = wb.active
    ws.title = "Daily_Delta_Digest"
    headers = [
        "Date", "Ecosystem", "Category", "Impact", "Score", "Title",
        "Source", "Published", "Matched Existing Lesson", "Recommended Action", "URL",
    ]
    ws.append(headers)
    for cell in ws[1]:
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal="center", vertical="center")

    for d in deltas:
        ws.append([
            date_str,
            d.ecosystem_name,
            CATEGORY_LABELS.get(d.category, d.category),
            d.impact,
            d.impact_score,
            d.title,
            d.source_name,
            d.published_at,
            "; ".join(d.matched_lessons),
            d.recommended_action,
            d.url,
        ])

    for col in ws.columns:
        max_len = max((len(str(c.value or "")) for c in col), default=12)
        ws.column_dimensions[col[0].column_letter].width = min(max(max_len + 2, 12), 48)

    # Sheet 2: Summary
    ws_sum = wb.create_sheet("Summary")
    ws_sum.append(["Metric", "Value"])
    for cell in ws_sum[1]:
        cell.fill = header_fill
        cell.font = header_font
    cat_counts = Counter(d.category for d in deltas)
    ws_sum.append(["Run Date (UTC)", date_str])
    ws_sum.append(["Baseline Curriculum Items", baseline_count])
    ws_sum.append(["Sources Polled", len(statuses)])
    ws_sum.append(["Sources Succeeded", sum(1 for s in statuses if s.ok)])
    ws_sum.append(["Total Flagged Deltas", len(deltas)])
    ws_sum.append(["New Agentic Features", cat_counts.get("NEW_AGENTIC_FEATURE", 0)])
    ws_sum.append(["Outdated Lesson Alerts", cat_counts.get("OUTDATED_LESSON_ALERT", 0)])
    ws_sum.append(["New Client / Industry Cases", cat_counts.get("NEW_CLIENT_CASE", 0)])
    ws_sum.column_dimensions["A"].width = 30
    ws_sum.column_dimensions["B"].width = 24

    # Sheet 3: Source Health
    ws_src = wb.create_sheet("Source_Health")
    ws_src.append(["Ecosystem", "Source", "Type", "Status", "Items Fetched", "URL", "Error"])
    for cell in ws_src[1]:
        cell.fill = header_fill
        cell.font = header_font
    for s in statuses:
        ws_src.append([
            s.ecosystem_name,
            s.source_name,
            s.source_type,
            "OK" if s.ok else "ERROR",
            s.items_fetched,
            s.url,
            s.error,
        ])
    for col in ws_src.columns:
        max_len = max((len(str(c.value or "")) for c in col), default=12)
        ws_src.column_dimensions[col[0].column_letter].width = min(max(max_len + 2, 12), 50)

    wb.save(path)


def _write_json(
    path: str,
    deltas: List[DeltaItem],
    statuses: List[SourceStatus],
    baseline_count: int,
    date_str: str,
    md_path: str,
    xlsx_path: str,
) -> None:
    merged_by_id: Dict[str, Dict] = {}
    if os.path.exists(path):
        try:
            with open(path, "r", encoding="utf-8") as f:
                existing = json.load(f)
            for item in existing.get("deltas", []):
                if item.get("item_id"):
                    merged_by_id[item["item_id"]] = item
        except Exception:
            pass

    for d in deltas:
        merged_by_id[d.item_id] = asdict(d)

    all_deltas = sorted(
        merged_by_id.values(),
        key=lambda x: (x.get("impact_score", 0), x.get("published_at", "")),
        reverse=True,
    )
    cat_counts = Counter(d.get("category") for d in all_deltas)
    payload = {
        "run_date": date_str,
        "baseline_curriculum_items": baseline_count,
        "sources_total": len(statuses),
        "sources_ok": sum(1 for s in statuses if s.ok),
        "summary": {
            "total_deltas": len(all_deltas),
            "new_agentic_features": cat_counts.get("NEW_AGENTIC_FEATURE", 0),
            "outdated_lesson_alerts": cat_counts.get("OUTDATED_LESSON_ALERT", 0),
            "new_client_cases": cat_counts.get("NEW_CLIENT_CASE", 0),
        },
        "artifacts": {
            "markdown": md_path,
            "excel": xlsx_path,
        },
        "deltas": all_deltas,
        "source_health": [asdict(s) for s in statuses],
    }
    with open(path, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2, ensure_ascii=False)
