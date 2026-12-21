"""Loads existing course trackers and agent catalogs to build the curriculum baseline."""

from __future__ import annotations

import glob
import json
import os
import re
from dataclasses import dataclass, field
from typing import List

import openpyxl

STOPWORDS = {
    "the", "and", "for", "with", "from", "into", "that", "this", "via", "using",
    "lesson", "topic", "module", "course", "guide", "hands", "lab", "enterprise",
    "agentic", "agent", "agents", "ai", "studio", "work", "masterclass", "overview",
}


@dataclass
class CurriculumItem:
    source_file: str
    course: str
    topic: str
    lesson: str
    description: str
    keywords: set[str] = field(default_factory=set)


def _tokenize(text: str) -> set[str]:
    tokens = set(re.findall(r"[a-z0-9][a-z0-9\.\-/]{2,}", (text or "").lower()))
    return {t for t in tokens if t not in STOPWORDS}


def load_curriculum_baseline(workspace_dir: str) -> List[CurriculumItem]:
    """Scan data/baselines/ (and workspace root fallback) for .xlsx course trackers and catalogs."""
    items: List[CurriculumItem] = []

    search_dirs = [os.path.join(workspace_dir, "data", "baselines"), workspace_dir]
    seen_basenames: set[str] = set()

    tracker_globs: list[str] = []
    for d in search_dirs:
        if os.path.isdir(d):
            tracker_globs.append(os.path.join(d, "*Course_Tracker*.xlsx"))
            tracker_globs.append(os.path.join(d, "*Master_Outline*.xlsx"))

    for pattern in tracker_globs:
        for path in sorted(glob.glob(pattern)):
            bname = os.path.basename(path)
            if bname in seen_basenames or bname.startswith("~$"):
                continue
            seen_basenames.add(bname)
            try:
                wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
                ws = wb[wb.sheetnames[0]]
                header_idx = None
                headers: list[str] = []
                for idx, row in enumerate(ws.iter_rows(max_row=10, values_only=True), start=1):
                    vals = [str(v).strip() if v is not None else "" for v in row]
                    if "Course" in vals and ("Lesson" in vals or "Topic" in vals):
                        header_idx = idx
                        headers = vals
                        break
                if header_idx is None:
                    continue

                col_map = {h: i for i, h in enumerate(headers) if h}
                for row in ws.iter_rows(min_row=header_idx + 1, values_only=True):
                    if not row:
                        continue
                    course = str(row[col_map["Course"]] or "").strip() if "Course" in col_map else ""
                    topic = str(row[col_map["Topic"]] or "").strip() if "Topic" in col_map else ""
                    lesson = str(row[col_map["Lesson"]] or "").strip() if "Lesson" in col_map else ""
                    desc = str(row[col_map["Description"]] or "").strip() if "Description" in col_map else ""
                    if not (lesson or topic):
                        continue
                    kw = _tokenize(f"{course} {topic} {lesson} {desc}")
                    items.append(
                        CurriculumItem(
                            source_file=os.path.basename(path),
                            course=course,
                            topic=topic,
                            lesson=lesson,
                            description=desc,
                            keywords=kw,
                        )
                    )
            except Exception:
                continue

    # Also load SAP Discovery Center AI Agents catalog if present
    dc_files: list[str] = []
    for d in search_dirs:
        if os.path.isdir(d):
            dc_files.extend(sorted(glob.glob(os.path.join(d, "*Discovery_Center_AI_Agents*.xlsx"))))
    for path in dc_files:
        bname = os.path.basename(path)
        if bname in seen_basenames or bname.startswith("~$"):
            continue
        seen_basenames.add(bname)
        try:
            wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
            for sheet in wb.sheetnames:
                if sheet.lower() == "summary":
                    continue
                ws = wb[sheet]
                for row in ws.iter_rows(min_row=5, values_only=True):
                    if not row or not row[0]:
                        continue
                    name = str(row[0]).strip()
                    desc = " ".join(str(c).strip() for c in row[1:4] if c)
                    if not name or name.lower() in {"agent", "name", "domain"}:
                        continue
                    items.append(
                        CurriculumItem(
                            source_file=os.path.basename(path),
                            course=f"SAP Discovery Center ({sheet})",
                            topic=sheet,
                            lesson=name,
                            description=desc[:300],
                            keywords=_tokenize(f"{sheet} {name} {desc}"),
                        )
                    )
        except Exception:
            continue

    # Load parsed_30_workflows.json (n8n 30-workflow curriculum)
    wf_json = os.path.join(workspace_dir, "parsed_30_workflows.json")
    if os.path.exists(wf_json):
        try:
            with open(wf_json, "r", encoding="utf-8") as f:
                workflows = json.load(f)
            if isinstance(workflows, list):
                for wf in workflows:
                    title = str(wf.get("title") or "").strip()
                    cat = str(wf.get("use_category") or "n8n Automation").strip()
                    desc = str(wf.get("what_it_does") or "").strip()
                    systems = " ".join(wf.get("systems_needed") or [])
                    if title:
                        items.append(
                            CurriculumItem(
                                source_file="parsed_30_workflows.json",
                                course="n8n Enterprise Workflow Automation",
                                topic=cat,
                                lesson=title,
                                description=desc[:300],
                                keywords=_tokenize(f"{title} {cat} {desc} {systems}"),
                            )
                        )
        except Exception:
            pass

    # Load generated_docs/*.md requirement docs
    gen_dir = os.path.join(workspace_dir, "generated_docs")
    if os.path.isdir(gen_dir):
        for md_path in sorted(glob.glob(os.path.join(gen_dir, "*.md"))):
            fname = os.path.basename(md_path)
            try:
                with open(md_path, "r", encoding="utf-8") as f:
                    head = f.read(600)
                items.append(
                    CurriculumItem(
                        source_file=f"generated_docs/{fname}",
                        course="Content Requirements Library",
                        topic="Requirement Doc",
                        lesson=os.path.splitext(fname)[0].replace("_", " "),
                        description=head[:250],
                        keywords=_tokenize(f"{fname} {head}"),
                    )
                )
            except Exception:
                continue

    return items
