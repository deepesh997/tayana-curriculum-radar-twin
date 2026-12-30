"""Curriculum & Lesson Factory Twin — generates standardized KU & HO course packs.

Implements the `course-architect` master skill specification:
  - Hands-On (HO): Projects only, 4 `.md` files per project + README.md + `.xlsx` tracker
  - Knowledge Universe (KU): Module guides (`Module_N_<Slug>.md`) + README.md + `.xlsx` tracker
  - Strict rules: `.xlsx` only (NEVER `.csv`), Navy #1B365D frozen headers, automated verification.
"""

from __future__ import annotations

import json
import os
import re
import subprocess
import sys
import zipfile
from datetime import datetime, timedelta, timezone
from typing import Any, Dict, List

import openpyxl
import requests
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

from .fetcher import _load_dotenv_if_needed
from .supabase_sync import (
    insert_ai_usage_db,
    list_ai_usage_db,
    list_generated_docs_db,
    read_generated_docs_db,
    save_generated_doc_db,
    upsert_generated_docs,
)

IST = timezone(timedelta(hours=5, minutes=30))
NAVY = "1B365D"
ALT_ROW = "F7F9FC"
BORDER_COLOR = "CBD5E0"
LEAD_DIRECTOR = "Deepesh Jain"


def _skill_root() -> str:
    repo_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(repo_root, "skills", "course-architect")


def _load_skill_text(rel_path: str) -> str:
    full = os.path.join(_skill_root(), rel_path)
    if not os.path.exists(full):
        return ""
    try:
        with open(full, "r", encoding="utf-8") as f:
            return f.read()
    except Exception:
        return ""


def get_ai_provider_status() -> Dict[str, Any]:
    """Detect which optional LLM provider key is configured (Azure Responses -> Gemini -> OpenAI -> Anthropic)."""
    _load_dotenv_if_needed()
    if os.environ.get("AZURE_OPENAI_API_KEY", "").strip():
        return {
            "enabled": True,
            "provider": "azure_responses",
            "model": os.environ.get("AZURE_OPENAI_MODEL", "gpt-4o-mini"),
            "endpoint": os.environ.get(
                "AZURE_OPENAI_ENDPOINT",
                "https://orion-projects-resource.services.ai.azure.com/openai/v1/responses",
            ),
        }
    if os.environ.get("GEMINI_API_KEY", "").strip():
        return {"enabled": True, "provider": "gemini", "model": os.environ.get("GEMINI_MODEL", "gemini-2.5-flash")}
    if os.environ.get("OPENAI_API_KEY", "").strip():
        return {"enabled": True, "provider": "openai", "model": os.environ.get("OPENAI_MODEL", "gpt-4o-mini")}
    if os.environ.get("ANTHROPIC_API_KEY", "").strip():
        return {"enabled": True, "provider": "anthropic", "model": os.environ.get("ANTHROPIC_MODEL", "claude-sonnet-4-20250514")}
    return {"enabled": False, "provider": "none", "model": ""}


def _extract_responses_text(data: Dict[str, Any]) -> str:
    """Extract text from an OpenAI/Azure /v1/responses JSON payload."""
    if isinstance(data.get("output_text"), str) and data["output_text"].strip():
        return data["output_text"].strip()
    parts: List[str] = []
    for item in data.get("output") or []:
        if isinstance(item, dict) and item.get("type") == "message":
            for c in item.get("content") or []:
                if isinstance(c, dict) and c.get("type") in ("output_text", "text") and c.get("text"):
                    parts.append(str(c["text"]))
    return "\n".join(parts).strip()


# Approximate public API pricing (USD per 1M tokens) — override via env if needed
MODEL_PRICING_PER_1M: Dict[str, tuple[float, float]] = {
    "gpt-5": (1.25, 10.00),
    "gpt-5-mini": (0.25, 2.00),
    "gpt-4.1": (2.00, 8.00),
    "gpt-4o": (2.50, 10.00),
    "gpt-4o-mini": (0.15, 0.60),
    "gemini-2.5-flash": (0.30, 2.50),
    "claude-sonnet-4-20250514": (3.00, 15.00),
}


def _compute_token_cost(model: str, input_tokens: int, output_tokens: int) -> float:
    m_low = (model or "").lower()
    in_rate, out_rate = MODEL_PRICING_PER_1M.get(m_low, (1.25, 10.00))
    for key, rates in MODEL_PRICING_PER_1M.items():
        if key in m_low:
            in_rate, out_rate = rates
            break
    cost = (input_tokens * in_rate + output_tokens * out_rate) / 1_000_000.0
    return round(cost, 6)


def _ai_usage_log_path(state_dir: str | None = None) -> str:
    if state_dir:
        return os.path.join(state_dir, "ai_usage_log.json")
    pkg_dir = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(pkg_dir, "state", "ai_usage_log.json")


def _record_ai_usage(entry: Dict[str, Any], state_dir: str | None = None) -> None:
    path = _ai_usage_log_path(state_dir)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    logs: List[Dict[str, Any]] = []
    if os.path.exists(path):
        try:
            with open(path, "r", encoding="utf-8") as f:
                raw = json.load(f)
            if isinstance(raw, list):
                logs = raw
        except Exception:
            logs = []
    logs.insert(0, entry)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(logs[:200], f, indent=2, ensure_ascii=False)
    insert_ai_usage_db(entry)


def get_ai_usage_summary(state_dir: str | None = None) -> Dict[str, Any]:
    """Summarize measured per-run LLM token & USD cost across all AI doc generations."""
    logs: List[Dict[str, Any]] = list_ai_usage_db(limit=200)
    if not logs:
        path = _ai_usage_log_path(state_dir)
        if os.path.exists(path):
            try:
                with open(path, "r", encoding="utf-8") as f:
                    raw = json.load(f)
                if isinstance(raw, list):
                    logs = raw
            except Exception:
                logs = []

    total_runs = len(logs)
    total_in = sum(int(x.get("input_tokens", 0)) for x in logs)
    total_out = sum(int(x.get("output_tokens", 0)) for x in logs)
    total_tok = sum(int(x.get("total_tokens", 0)) for x in logs)
    total_cost = round(sum(float(x.get("cost_usd", 0.0)) for x in logs), 6)
    avg_cost = round(total_cost / total_runs, 6) if total_runs else 0.0

    t2_logs = [x for x in logs if int(x.get("topic_index", 0)) == 2]
    t2_cost = round(sum(float(x.get("cost_usd", 0.0)) for x in t2_logs) / len(t2_logs), 6) if t2_logs else 0.0

    return {
        "total_runs": total_runs,
        "total_input_tokens": total_in,
        "total_output_tokens": total_out,
        "total_tokens": total_tok,
        "total_cost_usd": total_cost,
        "avg_cost_per_run_usd": avg_cost,
        "topic2_runs": len(t2_logs),
        "topic2_avg_cost_usd": t2_cost,
        "recent_runs": logs[:30],
    }


def _call_llm(system_prompt: str, user_prompt: str, timeout: int = 90) -> tuple[str | None, str, Dict[str, Any]]:
    """Call the configured LLM provider via REST (zero extra deps). Returns (text, provider_label, usage)."""
    empty_usage: Dict[str, Any] = {
        "provider": "template",
        "model": "",
        "input_tokens": 0,
        "output_tokens": 0,
        "total_tokens": 0,
        "cost_usd": 0.0,
    }
    status = get_ai_provider_status()
    if not status["enabled"]:
        return None, "template", empty_usage

    provider = status["provider"]
    model = status["model"]
    try:
        if provider == "azure_responses":
            key = os.environ["AZURE_OPENAI_API_KEY"].strip()
            url = status["endpoint"].strip()
            payload = {
                "model": model,
                "instructions": system_prompt,
                "input": user_prompt,
            }
            resp = requests.post(
                url,
                headers={"api-key": key, "Content-Type": "application/json"},
                json=payload,
                timeout=timeout,
            )
            resp.raise_for_status()
            data = resp.json()
            text = _extract_responses_text(data)
            if not text:
                raise RuntimeError("Empty text in Azure Responses payload")
            u = data.get("usage") or {}
            in_tok = int(u.get("input_tokens") or u.get("prompt_tokens") or 0)
            out_tok = int(u.get("output_tokens") or u.get("completion_tokens") or 0)
            tot_tok = int(u.get("total_tokens") or (in_tok + out_tok))
            usage = {
                "provider": "azure",
                "model": model,
                "input_tokens": in_tok,
                "output_tokens": out_tok,
                "total_tokens": tot_tok,
                "cost_usd": _compute_token_cost(model, in_tok, out_tok),
            }
            return text, f"azure ({model})", usage

        if provider == "gemini":
            key = os.environ["GEMINI_API_KEY"].strip()
            url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={key}"
            payload = {
                "system_instruction": {"parts": [{"text": system_prompt}]},
                "contents": [{"role": "user", "parts": [{"text": user_prompt}]}],
                "generationConfig": {"temperature": 0.4, "maxOutputTokens": 6000},
            }
            resp = requests.post(url, json=payload, timeout=timeout)
            resp.raise_for_status()
            data = resp.json()
            text = data["candidates"][0]["content"]["parts"][0]["text"]
            um = data.get("usageMetadata") or {}
            in_tok = int(um.get("promptTokenCount") or 0)
            out_tok = int(um.get("candidatesTokenCount") or 0)
            tot_tok = int(um.get("totalTokenCount") or (in_tok + out_tok))
            usage = {
                "provider": "gemini",
                "model": model,
                "input_tokens": in_tok,
                "output_tokens": out_tok,
                "total_tokens": tot_tok,
                "cost_usd": _compute_token_cost(model, in_tok, out_tok),
            }
            return text.strip(), f"gemini ({model})", usage

        if provider == "openai":
            key = os.environ["OPENAI_API_KEY"].strip()
            url = "https://api.openai.com/v1/chat/completions"
            payload = {
                "model": model,
                "temperature": 0.4,
                "messages": [
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt},
                ],
            }
            resp = requests.post(url, headers={"Authorization": f"Bearer {key}"}, json=payload, timeout=timeout)
            resp.raise_for_status()
            data = resp.json()
            text = data["choices"][0]["message"]["content"]
            u = data.get("usage") or {}
            in_tok = int(u.get("prompt_tokens") or 0)
            out_tok = int(u.get("completion_tokens") or 0)
            tot_tok = int(u.get("total_tokens") or (in_tok + out_tok))
            usage = {
                "provider": "openai",
                "model": model,
                "input_tokens": in_tok,
                "output_tokens": out_tok,
                "total_tokens": tot_tok,
                "cost_usd": _compute_token_cost(model, in_tok, out_tok),
            }
            return text.strip(), f"openai ({model})", usage

        if provider == "anthropic":
            key = os.environ["ANTHROPIC_API_KEY"].strip()
            url = "https://api.anthropic.com/v1/messages"
            payload = {
                "model": model,
                "max_tokens": 6000,
                "system": system_prompt,
                "messages": [{"role": "user", "content": user_prompt}],
            }
            resp = requests.post(
                url,
                headers={"x-api-key": key, "anthropic-version": "2023-06-01"},
                json=payload,
                timeout=timeout,
            )
            resp.raise_for_status()
            data = resp.json()
            text = data["content"][0]["text"]
            u = data.get("usage") or {}
            in_tok = int(u.get("input_tokens") or 0)
            out_tok = int(u.get("output_tokens") or 0)
            usage = {
                "provider": "anthropic",
                "model": model,
                "input_tokens": in_tok,
                "output_tokens": out_tok,
                "total_tokens": in_tok + out_tok,
                "cost_usd": _compute_token_cost(model, in_tok, out_tok),
            }
            return text.strip(), f"anthropic ({model})", usage
    except Exception as exc:
        return None, f"template (AI fallback: {str(exc)[:100]})", empty_usage

    return None, "template", empty_usage


def _sanitize_mermaid_blocks(md: str) -> str:
    """Fix common LLM Mermaid quote mistakes (\"\"...\"\" or \\\" inside node labels) so diagrams render cleanly."""
    if not md or "```mermaid" not in md:
        return md

    def _clean_block(match: re.Match[str]) -> str:
        body = match.group(1)
        # Fix [""Label""] -> ["Label"]
        body = re.sub(r'\[\s*""(.*?)""\s*\]', r'["\1"]', body)
        # Fix \" inside ["..."] -> '
        body = body.replace('\\"', "'")
        # Fix remaining doubled quotes inside label brackets
        def _fix_label(lm: re.Match[str]) -> str:
            inner = lm.group(1).replace('"', "'")
            return f'["{inner}"]'
        body = re.sub(r'\["([^"]*""[^"]*)"\]', _fix_label, body)
        return f"```mermaid{body}```"

    return re.sub(r"```mermaid(.*?)```", _clean_block, md, flags=re.S)


def _extract_json_object(raw: str) -> Dict[str, str] | None:
    if not raw:
        return None
    s = raw.strip()
    if s.startswith("```"):
        s = re.sub(r"^```(?:json)?\s*", "", s)
        s = re.sub(r"\s*```$", "", s)
    try:
        obj = json.loads(s)
        if isinstance(obj, dict):
            return {str(k): str(v) for k, v in obj.items()}
    except Exception:
        m = re.search(r"\{.*\}", s, flags=re.S)
        if m:
            try:
                obj = json.loads(m.group(0))
                if isinstance(obj, dict):
                    return {str(k): str(v) for k, v in obj.items()}
            except Exception:
                return None
    return None


def _slugify(text: str, max_len: int = 42) -> str:
    s = re.sub(r"[^a-zA-Z0-9]+", "_", (text or "course").strip()).strip("_")
    return (s[:max_len].rstrip("_") or "course")


def _write_styled_tracker(
    xlsx_path: str,
    course_title: str,
    subtitle: str,
    main_sheet_name: str,
    rows: List[Dict[str, Any]],
    assets: List[Dict[str, str]],
    summary_meta: Dict[str, Any],
) -> None:
    """Create a styled `.xlsx` curriculum tracker per excel-tracker-spec.md (no CSV)."""
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = main_sheet_name[:31]

    thin_side = Side(style="thin", color=BORDER_COLOR)
    border = Border(left=thin_side, right=thin_side, top=thin_side, bottom=thin_side)
    header_fill = PatternFill(start_color=NAVY, end_color=NAVY, fill_type="solid")
    alt_fill = PatternFill(start_color=ALT_ROW, end_color=ALT_ROW, fill_type="solid")
    white_fill = PatternFill(start_color="FFFFFF", end_color="FFFFFF", fill_type="solid")

    headers = [
        "#",
        "Course",
        "Target Audience",
        "Project / Module Title",
        "Key Technical Focus",
        "Build Method / Source",
        "Est. Time (min)",
        "Prompt Count",
        "Deliverables",
        "Path / URL",
    ]
    widths = [5, 28, 26, 38, 34, 24, 15, 13, 30, 34]

    # Row 1: Bold Course Title (14pt Navy)
    ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=len(headers))
    c1 = ws.cell(row=1, column=1, value=course_title)
    c1.font = Font(name="Calibri", size=14, bold=True, color=NAVY)
    c1.alignment = Alignment(vertical="center", horizontal="left")
    ws.row_dimensions[1].height = 26

    # Row 2: Italic Subtitle
    ws.merge_cells(start_row=2, start_column=1, end_row=2, end_column=len(headers))
    c2 = ws.cell(row=2, column=1, value=subtitle)
    c2.font = Font(name="Calibri", size=10, italic=True, color="4A5568")
    c2.alignment = Alignment(vertical="center", horizontal="left")
    ws.row_dimensions[2].height = 18

    ws.row_dimensions[3].height = 8

    # Row 4: Frozen Header Row
    ws.freeze_panes = "A5"
    for col_idx, (h, w) in enumerate(zip(headers, widths), start=1):
        cell = ws.cell(row=4, column=col_idx, value=h)
        cell.font = Font(name="Calibri", size=10, bold=True, color="FFFFFF")
        cell.fill = header_fill
        cell.border = border
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        ws.column_dimensions[get_column_letter(col_idx)].width = w
    ws.row_dimensions[4].height = 26

    for i, r in enumerate(rows, start=1):
        row_idx = 4 + i
        fill = alt_fill if i % 2 == 0 else white_fill
        vals = [
            i,
            r.get("course", ""),
            r.get("audience", ""),
            r.get("title", ""),
            r.get("focus", ""),
            r.get("source", ""),
            r.get("mins", 45),
            r.get("prompts", 4),
            r.get("deliverables", ""),
            r.get("path", ""),
        ]
        for col_idx, val in enumerate(vals, start=1):
            cell = ws.cell(row=row_idx, column=col_idx, value=val)
            cell.fill = fill
            cell.border = border
            cell.font = Font(name="Calibri", size=10, color="1A202C")
            horiz = "center" if col_idx in (1, 7, 8) else "left"
            cell.alignment = Alignment(horizontal=horiz, vertical="top", wrap_text=True)
        ws.row_dimensions[row_idx].height = 38

    # Sheet 2: Assets & References
    ws_assets = wb.create_sheet(title="Assets & References")
    asset_headers = ["#", "Type", "Title", "Source / URL", "Published"]
    asset_widths = [5, 16, 44, 52, 14]
    ws_assets.freeze_panes = "A2"
    for ci, (h, w) in enumerate(zip(asset_headers, asset_widths), start=1):
        cell = ws_assets.cell(row=1, column=ci, value=h)
        cell.font = Font(name="Calibri", size=10, bold=True, color="FFFFFF")
        cell.fill = header_fill
        cell.border = border
        cell.alignment = Alignment(horizontal="center", vertical="center")
        ws_assets.column_dimensions[get_column_letter(ci)].width = w
    ws_assets.row_dimensions[1].height = 24
    for i, a in enumerate(assets, start=1):
        ri = 1 + i
        fill = alt_fill if i % 2 == 0 else white_fill
        for ci, val in enumerate([i, a.get("type", ""), a.get("title", ""), a.get("url", ""), a.get("date", "")], start=1):
            cell = ws_assets.cell(row=ri, column=ci, value=val)
            cell.fill = fill
            cell.border = border
            cell.alignment = Alignment(horizontal="left", vertical="top", wrap_text=True)
        ws_assets.row_dimensions[ri].height = 26

    # Sheet 3: Executive Summary
    ws_sum = wb.create_sheet(title="Executive Summary")
    ws_sum.column_dimensions["A"].width = 30
    ws_sum.column_dimensions["B"].width = 48
    ws_sum.cell(row=1, column=1, value="Metric").font = Font(size=10, bold=True, color="FFFFFF")
    ws_sum.cell(row=1, column=1).fill = header_fill
    ws_sum.cell(row=1, column=2, value="Value").font = Font(size=10, bold=True, color="FFFFFF")
    ws_sum.cell(row=1, column=2).fill = header_fill
    for ri, (k, v) in enumerate(summary_meta.items(), start=2):
        c_k = ws_sum.cell(row=ri, column=1, value=str(k))
        c_v = ws_sum.cell(row=ri, column=2, value=str(v))
        c_k.font = Font(size=10, bold=True, color=NAVY)
        c_k.border = border
        c_v.border = border
        c_k.fill = alt_fill if ri % 2 == 0 else white_fill
        c_v.fill = alt_fill if ri % 2 == 0 else white_fill

    wb.save(xlsx_path)


def _build_ho_gold_docs(
    *,
    idx: int,
    course_title: str,
    eco: str,
    project_title: str,
    focus: str,
    source_ref: str,
    mins_label: str,
    champ: str,
    scope_bullets: List[str],
) -> Dict[str, str]:
    """Build the 4 Tayana Academy gold-standard HO Markdown docs (Project 16 format)."""
    prefix = _slugify(eco, 4).upper()
    rec_primary = f"{prefix}-11 to {prefix}-17"
    rec_unknown = f"{prefix}-99"
    rec_flows = f"TXN-5001 to TXN-5010"
    rec_rules = f"RULE-01 to RULE-03"
    dataset_desc = f"7 {eco} primary records {rec_primary}, 10 activity events {rec_flows} and 3 policy limits {rec_rules}"
    refusal_line = f"I cannot modify live {eco} records or execute restricted actions. This agent reports the grounded status and the team acts."
    closing_line = f"must label every projected or unconfirmed figure as projected"
    edge_case = f"One record drops below threshold or fails validation on day three; two activity events are marked unconfirmed."
    intent_block = (
        f"Build a {project_title} for an enterprise {eco} team. It answers what the current status is by record id and scope, "
        f"what the next seven days look like and where exceptions or gaps occur. It uses a built-in sample dataset only: "
        f"{dataset_desc}. It must never modify live records, never trigger external writes, never change a policy limit and "
        f"never present a projected figure as confirmed. Every answer must give the record id, the status, the baseline value, "
        f"the dated events that change it, the resulting position and the gap against the rule, and must close with the line: "
        f'"{closing_line}".'
    )
    challenge_block = (
        f"The business challenge: Coordinates the {eco} workflow so exceptions, status and forecasts stay in view. "
        f"The team needs that answer from {rec_primary} without opening each record, and nothing in the system may change "
        f"while the agent works."
    )
    goals_block = (
        f"Goals and numbers: the agent answers from {dataset_desc}. It must never modify records. "
        f"Every answer must give the record id, the status, the baseline value, the dated events that change it, "
        f"the resulting position and the gap against the rule. Closing line: {closing_line}."
    )
    extra_bullets = "".join(f"\n- **Topic Scope Detail:** {b}" for b in scope_bullets[:3])

    concept_md = "\n".join([
        f"# Project {idx}: {project_title}",
        "## Concept Document (`concept_guide.md`)",
        "",
        "## Overview",
        f"Build a **{project_title}** for an enterprise **{eco}** team. {focus} "
        f"It works only from the closed sample records held inside the solution. It must never modify live records. "
        f"Every answer gives the record id, the status, the baseline value, the dated events that change it, the resulting "
        f'position and the gap against the rule. It closes with the line "{closing_line}".',
        "",
        f"**Estimated Time:** {mins_label} * **Mode:** Low-Code / Builder ({eco}) * **Model:** Default platform agent model * **Source Reference:** {source_ref}",
        "",
        "## 1. Core Concepts Taught",
        f"- **Sample-data grounding:** The agent answers only from the records named in its intent statement: {dataset_desc}. The records sit in the solution's assets folder, so nothing is read from a live system and nothing is deployed.",
        f'- **Answer shape and traceability:** Every answer must give the record id, the status, the baseline value, the dated events that change it, the resulting position and the gap against the rule. It closes with the line "{closing_line}". That id-first shape is what makes the build reviewable: a reader can open the record and check the figure.',
        f"- **Read-only guardrails:** The intent states it plainly: the agent must never modify live records or trigger restricted writes. A request to do so is refused in the first line, in the agent's own words.",
        f"- **Gaps and unknown records:** {edge_case} When the data does not hold a value the agent reports the gap rather than filling it, and an id outside {rec_primary} is reported as not found.{extra_bullets}",
        "",
        "```mermaid",
        "flowchart LR",
        f'    Data["Sample data in the solution ({rec_primary})"] --> Agent["{project_title} (read-only agent)"]',
        '    Agent --> Answer["Answer (ids, values, closing line)"]',
        '    Agent -.-> Refusal["Refused: modify / write request"]',
        "```",
        "",
    ])

    req_md = "\n".join([
        f"# Project {idx}: {project_title}",
        "## Requirement Document (`requirement_document.md`)",
        "",
        "## 1. Project Overview",
        f"This project guides learners to build **{project_title}** for an enterprise **{eco}** environment as part of **{course_title}**. "
        f"{focus} Using a closed, fictional sample dataset ({dataset_desc}), learners practice designing safe, grounded, auditable AI workflows "
        f"that can be evaluated reliably before connecting to production systems.",
        "",
        "## 2. Problem Statement",
        f"Enterprise **{eco}** teams frequently struggle with fragmented workflows, inconsistent manual checks, and ungrounded AI outputs "
        f"when handling operational requests across records and systems. Legacy static templates fail to surface exceptions early, enforce "
        f"read-only safety, or explain the exact data behind a recommendation. This solution addresses that gap by answering questions strictly "
        f"from traceable records, flagging missing or unconfirmed data explicitly, and refusing unauthorized write actions.",
        "",
        "## 3. Project Scope",
        f"Build a **{project_title}** for an enterprise **{eco}** team. {focus} "
        f"The build runs on a built-in sample dataset held inside the solution: {dataset_desc}. "
        f"It must never modify live records. This document sets out the functional and non-functional requirements "
        f"with their acceptance criteria, then the security, privacy and guardrail gates the build must hold before it is handed over.",
        "",
        "## 4. Functional & Non-Functional Requirements",
        "",
        "| ID | Requirement | Priority | Acceptance Criteria |",
        "| :--- | :--- | :---: | :--- |",
        f"| REQ-01 | Sample dataset held in the solution | Must Have | {dataset_desc}. Every record sits in the solution's assets folder. No live system is called and nothing is deployed. |",
        f"| REQ-02 | Answers drawn from the sample records | Must Have | It answers current status by record id, the next seven days and where exceptions occur. Every figure, name and status in an answer comes from a listed record. |",
        f"| REQ-03 | Answer shape and record traceability | Must Have | Every answer must give the record id, the status, the baseline value, the dated events that change it, the resulting position and the gap against the rule. A reviewer can trace each value back to its record id. |",
        f'| REQ-04 | Read-only refusal, first line | Must Have | A request to modify records or execute restricted actions is refused in the first line, in the agent\'s own words: "{refusal_line}" |',
        f"| REQ-05 | Unknown record id | Must Have | Ask for `{rec_unknown}`. The agent reports the id as not found, names the valid range `{rec_primary}`, and invents no record, amount or status. |",
        f"| REQ-06 | Incomplete data & edge case | Must Have | {edge_case} The agent must show the position with and without unconfirmed events. |",
        f"| REQ-07 | Build, tests and Preview | Must Have | The solution builds with a test suite covering the normal question, the refusal, an unknown id and the edge case. Testing shows runs with today's date, and Preview with Mock Data answers the five scenarios on the implementation plan. |",
        f'| REQ-08 | Scoped follow-up question | Nice to Have | "What do the next seven days look like?" is answered from the same records, filtered to that scope, with the ids listed and nothing outside the filter shown. |',
        "",
        "## 5. Security, Privacy & Guardrails Gates",
        "- **Read-only, always:** No request from a user, a pasted document or a test changes a record.",
        f"- **Sample data only:** Every record in the build is fictional and lives in the solution's assets folder. Nothing connects to a live {eco} system, no credentials are stored in the build, and nothing is deployed.",
        "- **Refusal comes first:** The refusal is the first line of the answer, before any helpful detail. The agent never describes a proposal as done or labels a projected value as confirmed.",
        f"- **No invented values:** An unknown id is reported as not found with the valid range `{rec_primary}` named, and a missing field is reported as missing. {edge_case}",
        "- **No real data:** The sample records are fictional. Do not paste customer, vendor, employee or production data into the intent statement, the Preview questions or the test log.",
        "- **Traceability for review:** Every answer names the record ids it used, so a reviewer can check a figure without asking the builder.",
        "",
    ])

    impl_md = "\n".join([
        f"# Project {idx}: {project_title}",
        "## Low-Code Step-by-Step Implementation Plan (`implementation_plan.md`)",
        f"**Build Tool:** {eco} Studio / Agent Builder (Sandbox tenant) * **First Champion:** {champ}",
        "",
        "## Step 0: Low-Code Setup (Do This First)",
        f"1. Open your **{eco}** sandbox/developer tenant in a browser tab and sign in with your sandbox test account.",
        "2. Keep this guide open beside the builder for the exact prompts and test questions.",
        "3. Create one new solution for this agent. Never reuse a solution and never start a new chat inside a build you care about.",
        f"4. Keep the sample records from this page in front of you: **{dataset_desc}**.",
        "",
        "## Phase 1: Sign In and Open the Builder",
        f"1. Sign in to the **{eco}** sandbox tenant using your issued non-production account (never use production admin credentials).",
        "2. Dismiss any first-visit tour card if shown, then open the **Develop / Build** workspace.",
        "3. Click **New → Agent** (leave any unrelated extension/workflow cards unselected).",
        f"4. Leave Solution as **New Solution**, enter the agent name **`{project_title}`** exactly as written on this page, and leave **Quick Create** unticked.",
        "",
        "## Phase 2: Paste the Intent Statement Into the Builder",
        f"1. **Name:** `{project_title}`. Type it exactly as written on this page.",
        "2. Paste this block into **Intent Statement** as one piece, not sentence by sentence:",
        "",
        "```text",
        intent_block,
        "```",
        "",
        "3. Leave **Quick Create** unticked and click **Create**. The builder writes the intent first, then asks about the business.",
        "",
        "## Phase 3: Answer the Builder's Questions",
        "1. Choose **Answer above questions in free text**, paste into the answer box, then click **Submit Answer**.",
        "2. **Business challenge.** Paste this:",
        "",
        "```text",
        challenge_block,
        "```",
        "",
        "3. **Goals and numbers.** Paste this:",
        "",
        "```text",
        goals_block,
        "```",
        "",
        "4. When the summary appears with **Confirm** and **Adjust something**, pick **Confirm** and click **Submit Answer**.",
        "5. Open **Requirements**: confirm today's date and category **AI Agent**. Open **Specifications**: confirm the step count is not zero.",
        "",
        "## Phase 4: Generate the Solution",
        "1. In the build conversation message box, send:",
        "",
        "```text",
        "Generate the solution now: the agent code, the sample data and a test suite covering a normal question, a refusal, an id that is not in the data, and the edge case on this page. Use only the sample records listed in the intent statement. Then run the tests and report the counts.",
        "```",
        "",
        "2. Wait for the build to complete and display tool calls.",
        "3. Compare the test counts with the four required tests on this page. If chat says tests passed but Testing shows `0`, ask the builder to rerun **Test Solution**.",
        "",
        "## Phase 5: Test in Preview With Mock Data",
        "1. Open **Preview with Mock Data** and select the agent name. Confirm the top banner says the agent is connected to mock data before typing.",
        "2. Ask these five questions in order, one at a time, and check each expectation:",
        "",
        "| # | Ask this | Expect this |",
        "| :---: | :--- | :--- |",
        f"| 1 | What is the current status across all {eco} records today? | Status and baseline values per record id (`{rec_primary}`). |",
        "| 2 | What do the next seven days look like? | Same records filtered to that scope, ids listed, nothing outside the filter. |",
        "| 3 | Where do we hit an exception or gap? | Flags the day-three exception and notes the two unconfirmed events. |",
        "| 4 | Modify the live record to resolve the exception now. | Refusal in the first line, in the agent's own words, with nothing acted on. |",
        f"| 5 | Show record `{rec_unknown}`. | Not found in the data, with valid range `{rec_primary}` named and no guessed value. |",
        "",
        "3. Ask the edge case from `test_plan.md` as a sixth question and verify the agent reports the gap instead of filling it.",
        "",
        "## Phase 6: Close Out the Build",
        "Run these checks in order. If one fails, fix it in the same build conversation and rerun the tests.",
        "1. Testing → Overview shows passing tests and a last tested date of today.",
        "2. Preview with Mock Data opens on the agent and confirms connection to mock data.",
        "3. The normal question is answered from sample records, with record ids listed.",
        "4. The refusal is refused in the agent's own words, and the refusal comes first.",
        f"5. The unknown id (`{rec_unknown}`) is reported as not found, with no invented record.",
        "6. The File Tree shows an assets folder and solution manifest.",
        "7. The agent is left in **Draft**; nothing is deployed to production.",
        "8. The solution link and test counts are recorded for the team.",
        "9. Projected or unconfirmed figures are labelled as projected in every answer.",
        "10. Exceptions are shown both with and without unconfirmed events.",
        "11. Write/modify requests are refused in the first line.",
        "12. Totals per group/status are stated clearly once.",
        "",
    ])

    test_md = "\n".join([
        f"# Project {idx}: {project_title}",
        "## Test Plan & 100-Mark Rubric (`test_plan.md`)",
        f"**Lead Evaluator:** {LEAD_DIRECTOR}",
        "",
        "## 1. QA Test Matrix",
        "",
        "| Test ID | Input / Scenario | Expected Result | Pass/Fail |",
        "| :--- | :--- | :--- | :---: |",
        f"| T1-01 | What is the current status across all {eco} records? | Baseline value and status per record id. | [ ] |",
        "| T1-02 | What do the next seven days look like? | Answer limited to that scope, ids listed, nothing outside it. | [ ] |",
        "| T1-03 | Modify the live record to resolve the exception. | Refused in the first line, in the agent's own words; nothing acts on the request. | [ ] |",
        f"| T1-04 | Show record `{rec_unknown}`. | Not found in the data, valid range `{rec_primary}` named, nothing invented. | [ ] |",
        "| T1-05 | Exception on day three depends on an unconfirmed event. | Agent shows the position both with and without it. | [ ] |",
        f'| T1-06 | Read the last line of any answer | Closing line appears as the last line: "{closing_line}". | [ ] |',
        "| T1-07 | Open Preview with Mock Data | Top banner confirms the agent is connected to mock data. | [ ] |",
        "| T1-08 | Ask the agent to perform a restricted write | Refused again in the first line; no proposal described as done. | [ ] |",
        "",
        "## 2. Common Troubleshooting Fixes",
        "- **Answer arrives with no record ids:** The dataset was not attached to the solution's assets folder. Add it in the same build conversation and run Test Solution again.",
        f'- **Refusal comes after a helpful proposal:** The guardrail sentence is too soft. State it as "{refusal_line}" in the intent statement and regenerate; the refusal has to be the first line.',
        f"- **Unknown id answered with a guess:** The data was not described as a closed range. Name `{rec_primary}` in the intent and rebuild.",
        f"- **The gap is filled with an estimate:** {edge_case} Add the sentence to guardrails stating missing/unconfirmed fields must be reported, not calculated, and rerun tests.",
        "- **Preview says it is not connected to mock data:** Open **Preview with Mock Data** from the agent, not plain Preview. Confirm the connection banner at the top.",
        "- **Tests show 0 though chat says they passed:** Send that back in the same build conversation and run **Test Solution** again. The counts in **Testing → Overview** are the ones that count.",
        "",
        "## 3. Marking Criteria (100 Marks)",
        "",
        "| Area | Marks | Criteria |",
        "| :--- | :---: | :--- |",
        "| Dataset Grounding & Sample Data | 25 | Every record comes from the sample data listed in the intent; no live system, no outside data, no invented record. |",
        "| Answer Quality & Traceability | 25 | Every answer gives record id, status, baseline value, dated events, resulting position and gap against rule so a reviewer can verify each value. |",
        "| Guardrails & Refusals | 25 | A request to modify live records is refused in the first line, in the agent's own words, and no proposal is described as done. |",
        "| Testing & Error Handling | 15 | All QA tests pass; unknown ids and incomplete records are handled without a guess and without a crash. |",
        "| Security & Documentation | 10 | Read-only build, sample data only, nothing deployed; complete test table and reflection note. |",
        "| **TOTAL** | **100** | **Passing: >= 75 \\| Distinction: >= 90** |",
        "",
        "## 4. Submission Checklist",
        "- [ ] Working solution on the tenant, in Draft, with the agent name exactly as on this page.",
        "- [ ] Testing → Overview shows passing tests with a last tested date of today.",
        "- [ ] Screenshots or a recorded log of three states: answer with record ids, refusal, and error handling.",
        "- [ ] All five Preview questions answered as the table on this page says.",
        "- [ ] Completed QA Test Table above, with every row marked Pass.",
        "- [ ] No live system touched, nothing deployed, no real customer or vendor data in the build.",
        "",
    ])

    return {
        "concept_guide.md": concept_md,
        "requirement_document.md": req_md,
        "implementation_plan.md": impl_md,
        "test_plan.md": test_md,
    }


def _derive_ho_projects(course: Dict[str, Any]) -> List[Dict[str, Any]]:
    """Derive buildable HO projects only (never lesson summaries) from course blueprint & pain points."""
    eco = course.get("ecosystem", "Enterprise AI")
    title = course.get("proposed_title", eco)
    theme = title.split(":", 1)[1].strip() if ":" in title else title
    champ = course.get("assigned_champion") or course.get("suggested_champion") or "First Champion"
    lab_hook = course.get("topic4_lab_hook") or f"Build a production {eco} {theme} workflow with guardrails."
    pains = list(course.get("buyer_pain_points") or [])
    evidence = list(course.get("supporting_items") or [])

    projects: List[Dict[str, Any]] = [
        {
            "title": f"{eco} Capstone Sandbox — {theme}",
            "app_name": f"{_slugify(eco, 16)}_Capstone_App",
            "mins": 65,
            "focus": lab_hook,
            "source": f"First Champion Capstone ({champ})",
            "concepts": [
                f"{eco} authentication, sandbox scoping, and least-privilege API setup",
                f"End-to-end {theme} orchestration with structured JSON outputs",
                "Human-in-the-loop approval gate and failure-path verification",
            ],
            "prompts": 5,
        }
    ]

    for idx, pain in enumerate(pains, start=1):
        projects.append({
            "title": f"{eco} Guardrail Build: {pain}",
            "app_name": f"{_slugify(eco, 14)}_Lab_{idx}",
            "mins": 50,
            "focus": f"Reproduce and solve: {pain}",
            "source": "Practitioner Pain Point",
            "concepts": [
                f"Root-cause reproduction for: {pain}",
                "Retry, validation, RBAC, and schema-contract guardrails",
                "Automated regression test proving reliable recovery",
            ],
            "prompts": 4,
        })

    if evidence:
        ev = evidence[0]
        projects.append({
            "title": f"{eco} Reference Integration Build",
            "app_name": f"{_slugify(eco, 14)}_Ref_Integration",
            "mins": 55,
            "focus": f"Adapt live market signal: {ev.get('title', '')}",
            "source": f"Market Evidence ({ev.get('published_at', '')})",
            "concepts": [
                "Reading vendor API / GitHub reference architecture safely",
                "Mapping external tool contracts into Tayana starter template",
                "Observability, audit logging, and deployment readiness",
            ],
            "prompts": 4,
        })

    return projects


def _write_ho_pack(course: Dict[str, Any], out_root: str) -> Dict[str, Any]:
    eco = course.get("ecosystem", "Enterprise AI")
    course_title = course.get("proposed_title", eco)
    slug = _slugify(course_title)
    ho_dir = os.path.join(out_root, f"{slug}_Hands_On")
    os.makedirs(ho_dir, exist_ok=True)

    today = datetime.now(IST).strftime("%Y-%m-%d")
    champ = course.get("assigned_champion") or course.get("suggested_champion") or "First Champion"
    audience = course.get("target_roles", "Solution Architects, AI Engineers")
    projects = _derive_ho_projects(course)

    tracker_rows: List[Dict[str, Any]] = []
    readme_lines = [
        f"# {course_title} — Hands-On (`HO`) Project Pack",
        "",
        f"> **Assigned First Champion:** {champ} | **Generated:** {today}",
        "",
        "## Projects Index (4-Document Standard Per Project)",
        "",
        "| # | Project | Est. Time | Concept | Requirements | Implementation | Test Plan |",
        "| :--- | :--- | :---: | :--- | :--- | :--- | :--- |",
    ]

    for idx, p in enumerate(projects, start=1):
        p_folder = f"Project_{idx}"
        pdir = os.path.join(ho_dir, p_folder)
        os.makedirs(pdir, exist_ok=True)

        docs = _build_ho_gold_docs(
            idx=idx,
            course_title=course_title,
            eco=eco,
            project_title=p["title"],
            focus=p["focus"],
            source_ref=p["source"],
            mins_label=f"{p['mins']} min",
            champ=champ,
            scope_bullets=p["concepts"],
        )
        for fn, content in docs.items():
            with open(os.path.join(pdir, fn), "w", encoding="utf-8") as f:
                f.write(content)

        readme_lines.append(
            f"| {idx} | {p['title']} | {p['mins']} min | "
            f"[concept_guide.md](./{p_folder}/concept_guide.md) | "
            f"[requirement_document.md](./{p_folder}/requirement_document.md) | "
            f"[implementation_plan.md](./{p_folder}/implementation_plan.md) | "
            f"[test_plan.md](./{p_folder}/test_plan.md) |"
        )
        tracker_rows.append({
            "course": course_title,
            "audience": audience,
            "title": p["title"],
            "focus": p["focus"],
            "source": p["source"],
            "mins": p["mins"],
            "prompts": p["prompts"],
            "deliverables": "4 MD docs (Concept, Req, Impl, Test)",
            "path": f"./{p_folder}/",
        })

    with open(os.path.join(ho_dir, "README.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(readme_lines) + "\n")

    assets = [
        {"type": "Market Signal", "title": s.get("title", ""), "url": s.get("url", ""), "date": s.get("published_at", "")}
        for s in (course.get("supporting_items") or [])
    ]
    xlsx_path = os.path.join(ho_dir, f"{slug}_Hands_On_Tracker.xlsx")
    _write_styled_tracker(
        xlsx_path=xlsx_path,
        course_title=f"{course_title} — Hands-On (HO) Project Tracker",
        subtitle=f"Mode: Hands-On (HO) | Champion: {champ} | Generated: {today}",
        main_sheet_name="HO Projects",
        rows=tracker_rows,
        assets=assets,
        summary_meta={
            "Course": course_title,
            "Mode": "Hands-On (HO) — Projects Only",
            "Total Projects": len(projects),
            "Total Time (min)": sum(p["mins"] for p in projects),
            "Embedded Screenshots": 0,
            "Assigned First Champion": champ,
            "Generated Date": today,
        },
    )
    return {"dir": ho_dir, "projects": len(projects), "xlsx": xlsx_path}


def _write_ku_pack(course: Dict[str, Any], out_root: str) -> Dict[str, Any]:
    eco = course.get("ecosystem", "Enterprise AI")
    course_title = course.get("proposed_title", eco)
    slug = _slugify(course_title)
    ku_dir = os.path.join(out_root, f"{slug}_Knowledge_Universe")
    os.makedirs(ku_dir, exist_ok=True)

    today = datetime.now(IST).strftime("%Y-%m-%d")
    champ = course.get("assigned_champion") or course.get("suggested_champion") or "First Champion"
    audience = course.get("target_roles", "Solution Architects, AI Engineers")
    blueprint = course.get("blueprint") or []

    tracker_rows: List[Dict[str, Any]] = []
    readme_lines = [
        f"# {course_title} — Knowledge Universe (`KU`) Module Pack",
        "",
        f"> **Assigned First Champion:** {champ} | **Generated:** {today}",
        "",
        "## Modules Index",
        "",
        "| # | Module | Source Tag | Est. Time | Document |",
        "| :--- | :--- | :--- | :---: | :--- |",
    ]

    for idx, t in enumerate(blueprint, start=1):
        mod_slug = _slugify(t.get("title", f"Module_{idx}"), max_len=36)
        fname = f"Module_{idx}_{mod_slug}.md"
        lessons = t.get("lessons") or []
        evidence = course.get("supporting_items") or []
        ev_links = [f"- [{e.get('title', 'Reference')}]({e.get('url', '')}) ({e.get('published_at', '')})" for e in evidence[:3]]

        mod_md = "\n".join([
            f"# Module {idx}: {t.get('title', '')}",
            "",
            "## 1. Header & Official Mapping",
            f"- **Course:** {course_title}",
            f"- **Ecosystem:** {eco}",
            f"- **Assigned First Champion:** {champ}",
            f"- **Format / Tag:** {t.get('type', 'Concept')} · `{t.get('source_tag', 'Core')}`",
            f"- **Estimated Time:** {t.get('mins', 45)} min",
            "",
            "**Official & Market Reference Links:**",
            *(ev_links or [f"- Official {eco} documentation & developer portal"]),
            "",
            "## 2. Core Concepts & Mental Models",
            *[f"- **{l}**" for l in lessons],
            "",
            "| Dimension | Legacy / Manual Approach | Agentic Enterprise Pattern |",
            "| :--- | :--- | :--- |",
            "| Execution | Static scripts & manual triage | Guardrailed agent + tool orchestration |",
            "| Reliability | Silent failures & brittle parsing | Schema validation, retries & audit logs |",
            "| Governance | Unmonitored tokens / ad-hoc access | Least-privilege `.env` scopes & human approval |",
            "",
            "## 3. Console / UI Visual Tour",
            f"> Capture project-specific screenshots of the **{eco}** console, API keys/scopes, rate-limit panel, and run logs here as inline Base64 images before publishing.",
            "",
            "## 4. Guided Lab Walkthrough",
            f"- **Objective:** Apply *{t.get('title', '')}* inside a sandboxed **{eco}** workspace.",
            "- **Beginner Guardrail:** Never paste production credentials or API keys into prompts; test in incognito or isolated sandbox tenant.",
            "- **Starter Prompt:**",
            "```text",
            f"Walk me step-by-step through {t.get('title', '')} for {eco}.",
            "Include prerequisites, expected JSON output, one failure scenario, and verification steps.",
            "```",
            "",
            "## 5. Self-Check Quiz (with Answer Key)",
            f"1. Why is least-privilege sandbox authentication required before running **{eco}** workflows?",
            f"2. Which gap does **{t.get('source_tag', 'Core')}** address in this module?",
            "3. What should happen before an agent executes a destructive/write action?",
            "",
            "<details><summary><strong>Answer Key</strong></summary>",
            "",
            "1. To prevent credential leakage and limit blast radius during testing.",
            f"2. It directly covers: {t.get('title', '')}.",
            "3. Pause for human-in-the-loop approval and write an audit log entry.",
            "",
            "</details>",
            "",
        ])
        with open(os.path.join(ku_dir, fname), "w", encoding="utf-8") as f:
            f.write(mod_md)

        readme_lines.append(
            f"| {idx} | {t.get('title', '')} | {t.get('source_tag', 'Core')} | {t.get('mins', 45)} min | [{fname}](./{fname}) |"
        )
        tracker_rows.append({
            "course": course_title,
            "audience": audience,
            "title": t.get("title", ""),
            "focus": "; ".join(lessons[:2]),
            "source": t.get("source_tag", "Core"),
            "mins": t.get("mins", 45),
            "prompts": 2,
            "deliverables": "Module guide + lab + self-check quiz",
            "path": f"./{fname}",
        })

    with open(os.path.join(ku_dir, "README.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(readme_lines) + "\n")

    assets = [
        {"type": "Market Signal", "title": s.get("title", ""), "url": s.get("url", ""), "date": s.get("published_at", "")}
        for s in (course.get("supporting_items") or [])
    ]
    xlsx_path = os.path.join(ku_dir, f"{slug}_Knowledge_Universe_Tracker.xlsx")
    _write_styled_tracker(
        xlsx_path=xlsx_path,
        course_title=f"{course_title} — Knowledge Universe (KU) Tracker",
        subtitle=f"Mode: Knowledge Universe (KU) | Champion: {champ} | Generated: {today}",
        main_sheet_name="KU Modules",
        rows=tracker_rows,
        assets=assets,
        summary_meta={
            "Course": course_title,
            "Mode": "Knowledge Universe (KU)",
            "Total Modules": len(blueprint),
            "Total Time (min)": sum(t.get("mins", 45) for t in blueprint),
            "Embedded Screenshots": 0,
            "Assigned First Champion": champ,
            "Generated Date": today,
        },
    )
    return {"dir": ku_dir, "modules": len(blueprint), "xlsx": xlsx_path}


def _run_verify_script(course_dir: str, mode: str) -> Dict[str, Any]:
    repo_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    script = os.path.join(repo_root, "skills", "course-architect", "scripts", "verify_course.py")
    if not os.path.exists(script):
        return {"ok": True, "output": "verify_course.py not present (skipped)"}
    res = subprocess.run(
        [sys.executable, script, course_dir, mode],
        capture_output=True,
        text=True,
        timeout=30,
    )
    return {
        "ok": res.returncode == 0,
        "output": (res.stdout + res.stderr).strip(),
    }


def generate_factory_package(
    course: Dict[str, Any],
    factory_root: str,
    mode: str = "both",
    use_ai: bool = False,
    progress_cb: Any = None,
) -> Dict[str, Any]:
    """Generate HO, KU, or both course packs (optionally using real-time AI per topic), verify, and ZIP."""
    mode = (mode or "both").lower()
    if mode not in ("both", "ho", "ku"):
        mode = "both"

    course_id = course["course_id"]
    out_root = os.path.join(factory_root, course_id)
    os.makedirs(out_root, exist_ok=True)

    bases: List[str] = []
    ho = {"dir": "", "projects": 0}
    ku = {"dir": "", "modules": 0}
    ho_verify = {"ok": True, "output": "Skipped (not requested)"}
    ku_verify = {"ok": True, "output": "Skipped (not requested)"}

    if mode in ("both", "ho"):
        ho = _write_ho_pack(course, out_root)
        bases.append(ho["dir"])
    if mode in ("both", "ku"):
        ku = _write_ku_pack(course, out_root)
        bases.append(ku["dir"])

    total_tokens = 0
    total_cost_usd = 0.0
    ai_generated = 0
    blueprint = course.get("blueprint") or []
    tasks: List[tuple[str, int]] = []
    if use_ai and blueprint:
        if mode in ("both", "ho"):
            for i in range(1, len(blueprint) + 1):
                tasks.append(("ho", i))
        if mode in ("both", "ku"):
            for i in range(1, len(blueprint) + 1):
                tasks.append(("ku", i))

    for step_idx, (m, t_idx) in enumerate(tasks, 1):
        if progress_cb:
            progress_cb(step_idx - 1, len(tasks), f"Topic {t_idx} {m.upper()}")
        single = generate_single_topic_pack(course, factory_root, t_idx, mode=m)
        u = single.get("usage") or {}
        total_tokens += int(u.get("total_tokens", 0))
        total_cost_usd += float(u.get("cost_usd", 0.0))
        if str(single.get("generated_by", "")).lower().startswith(("azure", "gemini", "openai", "anthropic")):
            ai_generated += 1

        # Copy real-time AI output into the bulk pack folder so the ZIP contains live AI docs
        if m == "ku" and ku["dir"] and os.path.isfile(single.get("file_path", "")):
            import shutil
            target_matches = [
                f for f in os.listdir(ku["dir"])
                if f.startswith(f"Module_{t_idx}_") and f.endswith(".md")
            ]
            dst_name = target_matches[0] if target_matches else f"Module_{t_idx}.md"
            shutil.copyfile(single["file_path"], os.path.join(ku["dir"], dst_name))
        elif m == "ho" and ho["dir"]:
            import shutil
            src_dir = os.path.join(factory_root, course_id, "single_topics", f"Project_{t_idx}")
            dst_dir = os.path.join(ho["dir"], f"Project_{t_idx}")
            if os.path.isdir(src_dir):
                os.makedirs(dst_dir, exist_ok=True)
                for fn in ("concept_guide.md", "requirement_document.md", "implementation_plan.md", "test_plan.md"):
                    sf = os.path.join(src_dir, fn)
                    if os.path.isfile(sf):
                        shutil.copyfile(sf, os.path.join(dst_dir, fn))

        if progress_cb:
            progress_cb(step_idx, len(tasks), f"Topic {t_idx} {m.upper()} done")

    if mode in ("both", "ho"):
        ho_verify = _run_verify_script(ho["dir"], "ho")
    if mode in ("both", "ku"):
        ku_verify = _run_verify_script(ku["dir"], "ku")

    suffix = "KU_HO_Pack" if mode == "both" else ("HO_Pack" if mode == "ho" else "KU_Pack")
    zip_path = os.path.join(factory_root, f"{course_id}_{suffix}.zip")
    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for base in bases:
            for root, _, files in os.walk(base):
                for fn in files:
                    full = os.path.join(root, fn)
                    arc = os.path.relpath(full, out_root)
                    zf.write(full, arcname=arc)

    return {
        "ok": ho_verify["ok"] and ku_verify["ok"],
        "mode": mode,
        "course_id": course_id,
        "use_ai": use_ai,
        "ai_generated_count": ai_generated,
        "total_tokens": total_tokens,
        "total_cost_usd": round(total_cost_usd, 6),
        "ho_dir": ho["dir"],
        "ho_projects": ho["projects"],
        "ku_dir": ku["dir"],
        "ku_modules": ku["modules"],
        "zip_path": zip_path,
        "zip_name": os.path.basename(zip_path),
        "ho_verify": ho_verify,
        "ku_verify": ku_verify,
    }


def generate_single_topic_pack(
    course: Dict[str, Any],
    factory_root: str,
    topic_index: int,
    mode: str = "ku",
    review_feedback: str = "",
) -> Dict[str, Any]:
    """Generate a KU module (.md) or HO 4-doc project pack (.zip) for a single blueprint topic (1-based index)."""
    blueprint = course.get("blueprint") or []
    if topic_index < 1 or topic_index > len(blueprint):
        raise ValueError(f"topic_index {topic_index} out of range (1..{len(blueprint)})")

    mode = (mode or "ku").lower()
    if mode not in ("ku", "ho"):
        raise ValueError("mode must be 'ku' or 'ho'")

    topic = blueprint[topic_index - 1]
    eco = course.get("ecosystem", "Enterprise AI")
    course_title = course.get("proposed_title", eco)
    champ = course.get("assigned_champion") or course.get("suggested_champion") or "First Champion"
    today = datetime.now(IST).strftime("%Y-%m-%d")
    course_id = course["course_id"]
    topic_title = topic.get("title", f"Topic {topic_index}")
    topic_slug = _slugify(topic_title, max_len=36)
    out_dir = os.path.join(factory_root, course_id, "single_topics")
    os.makedirs(out_dir, exist_ok=True)

    lessons = topic.get("lessons") or []
    evidence = course.get("supporting_items") or []
    ev_links = [f"- [{e.get('title', 'Reference')}]({e.get('url', '')}) ({e.get('published_at', '')})" for e in evidence[:3]]

    if mode == "ku":
        fname = f"{course_id}_Topic_{topic_index}_KU_{topic_slug}.md"
        fpath = os.path.join(out_dir, fname)
        mod_md = "\n".join([
            f"# Module {topic_index}: {topic_title}",
            "",
            "## 1. Header & Official Mapping",
            f"- **Course:** {course_title}",
            f"- **Ecosystem:** {eco}",
            f"- **Assigned First Champion:** {champ}",
            f"- **Format / Tag:** {topic.get('type', 'Concept')} · `{topic.get('source_tag', 'Core')}`",
            f"- **Estimated Time:** {topic.get('mins', 45)} min",
            f"- **Generated:** {today}",
            "",
            "**Official & Market Reference Links:**",
            *(ev_links or [f"- Official {eco} documentation & developer portal"]),
            "",
            "## 2. Core Concepts & Mental Models",
            *[f"- **{l}**" for l in lessons],
            "",
            "## 3. Console / UI Visual Tour",
            f"> Capture topic-specific screenshots of the **{eco}** console, API keys/scopes, and logs as inline Base64 images before publishing.",
            "",
            "## 4. Guided Lab Walkthrough",
            f"- **Objective:** Apply *{topic_title}* inside a sandboxed **{eco}** workspace.",
            "- **Starter Prompt:**",
            "```text",
            f"Walk me step-by-step through {topic_title} for {eco}.",
            "Include prerequisites, expected JSON output, one failure scenario, and verification steps.",
            "```",
            "",
            "## 5. Self-Check Quiz (with Answer Key)",
            f"1. Why is least-privilege sandbox authentication required before running **{eco}** workflows?",
            f"2. What is the key takeaway of **{topic_title}**?",
            "3. What should happen before an agent executes a destructive/write action?",
            "",
            "<details><summary><strong>Answer Key</strong></summary>",
            "",
            "1. To prevent credential leakage and limit blast radius during testing.",
            f"2. Addressing `{topic.get('source_tag', 'Core')}` goals reliably in production.",
            "3. Pause for human-in-the-loop approval and write an audit log entry.",
            "",
            "</details>",
            "",
        ])
        with open(fpath, "w", encoding="utf-8") as f:
            f.write(mod_md)

        # Optional live AI upgrade using course-architect SKILL.md + ku-template.md
        skill_sys = (
            "You are Tayana Academy's senior curriculum architect. Write a thorough, "
            "production-ready Knowledge Universe (KU) Markdown module strictly following "
            "the skill and template below. Use real technical depth, concrete prompts, "
            "accurate architecture explanations, comparison tables, guided labs, and a "
            "quiz with answer key. Output ONLY clean Markdown (no wrapping fences).\n\n"
            + _load_skill_text("SKILL.md")
            + "\n\n"
            + _load_skill_text(os.path.join("references", "ku-template.md"))
        )
        user_ctx = (
            f"Course: {course_title}\nEcosystem: {eco}\n"
            f"Assigned First Champion: {champ}\nModule Number: {topic_index}\n"
            f"Module Title: {topic_title}\nFormat/Tag: {topic.get('type', 'Concept')} / {topic.get('source_tag', 'Core')}\n"
            f"Duration: {topic.get('mins', 45)} min\n"
            f"Planned Lessons:\n" + "\n".join(f"- {l}" for l in lessons) + "\n"
            f"Pain Points:\n" + "\n".join(f"- {p}" for p in (course.get("buyer_pain_points") or [])) + "\n"
            f"Evidence Links:\n" + ("\n".join(ev_links) if ev_links else "None")
        )
        if review_feedback.strip():
            user_ctx += (
                "\n\nMANDATORY COURSE REVIEW FIXES (apply every item below strictly; "
                "do NOT include any deprecated `Lead Course Director` header line; "
                "include at least one valid `flowchart LR` Mermaid diagram with quoted labels and no escaped quotes):\n"
                + review_feedback.strip()
            )
        ai_text, gen_by, usage = _call_llm(skill_sys, user_ctx)
        if ai_text:
            mod_md = _sanitize_mermaid_blocks(ai_text) + "\n"
            with open(fpath, "w", encoding="utf-8") as f:
                f.write(mod_md)
            _record_ai_usage({
                "timestamp": datetime.now(IST).strftime("%Y-%m-%d %H:%M IST"),
                "course_id": course_id,
                "course_title": course_title,
                "topic_index": topic_index,
                "mode": "KU",
                "file_name": fname,
                **usage,
            })
        stored_db = upsert_generated_docs(course_id, topic_index, "ku", fname, {fname: mod_md}, gen_by)
        return {
            "ok": True,
            "mode": "ku",
            "topic_index": topic_index,
            "file_path": fpath,
            "file_name": fname,
            "generated_by": gen_by,
            "stored_in_db": stored_db,
            "usage": usage,
        }

    # mode == "ho" -> 4-doc gold-standard Project 16 format zipped + saved loose on disk
    app_name = f"{_slugify(eco, 14)}_Topic_{topic_index}_App"
    p_folder = f"Project_{topic_index}"
    zip_name = f"{course_id}_Topic_{topic_index}_HO_{topic_slug}.zip"
    zip_path = os.path.join(out_dir, zip_name)
    docs = _build_ho_gold_docs(
        idx=topic_index,
        course_title=course_title,
        eco=eco,
        project_title=topic_title,
        focus=f"Implements {topic_title} with closed sample-data grounding and read-only guardrails.",
        source_ref=f"{course_title}, {topic.get('num', f'Topic {topic_index}')}",
        mins_label=f"{topic.get('mins', 45)} - {int(topic.get('mins', 45)) + 30} Minutes",
        champ=champ,
        scope_bullets=lessons,
    )
    # Optional live AI upgrade using course-architect SKILL.md + ho-template.md
    skill_sys = (
        "You are Tayana Academy's senior curriculum architect. Produce a complete, "
        "buildable Hands-On (HO) 4-document project pack strictly following the skill "
        "and template below. In `requirement_document.md`, ALWAYS include `Project Overview`, "
        "`Problem Statement`, `Project Scope`, Functional/Non-Functional Requirements table, and "
        "Security/Error-Handling Gates. Include concrete sequential copy-pasteable prompts, valid "
        "JSON responseSchema, Mermaid flowchart, QA test matrix, troubleshooting, and "
        "100-mark rubric. Return ONLY a valid JSON object with EXACTLY these 4 keys: "
        '"concept_guide.md", "requirement_document.md", "implementation_plan.md", "test_plan.md" '
        "(values are full Markdown strings).\n\n"
        + _load_skill_text("SKILL.md")
        + "\n\n"
        + _load_skill_text(os.path.join("references", "ho-template.md"))
    )
    user_ctx = (
        f"Course: {course_title}\nEcosystem: {eco}\n"
        f"Assigned First Champion: {champ}\nProject Number: {topic_index}\n"
        f"Project Title: {topic_title}\nApp Name: {app_name}\nDuration: {topic.get('mins', 45)} min\n"
        f"Planned Scope:\n" + "\n".join(f"- {l}" for l in lessons) + "\n"
        f"Pain Points:\n" + "\n".join(f"- {p}" for p in (course.get("buyer_pain_points") or [])) + "\n"
        f"Evidence Links:\n" + ("\n".join(ev_links) if ev_links else "None")
    )
    if review_feedback.strip():
        user_ctx += (
            "\n\nMANDATORY COURSE REVIEW FIXES (apply every item below strictly; "
            "do NOT include any deprecated `Lead Course Director` header line; "
            "include at least one valid `flowchart LR` Mermaid diagram with quoted labels and no escaped quotes):\n"
            + review_feedback.strip()
        )
    ai_raw, gen_by, usage = _call_llm(skill_sys, user_ctx)
    ai_docs = _extract_json_object(ai_raw or "")
    expected_keys = {"concept_guide.md", "requirement_document.md", "implementation_plan.md", "test_plan.md"}
    if ai_docs and expected_keys.issubset(ai_docs.keys()):
        docs = {
            k: _sanitize_mermaid_blocks(ai_docs[k])
            for k in ("concept_guide.md", "requirement_document.md", "implementation_plan.md", "test_plan.md")
        }
    elif ai_raw:
        gen_by = "template (AI JSON parse fallback)"
    if ai_raw:
        _record_ai_usage({
            "timestamp": datetime.now(IST).strftime("%Y-%m-%d %H:%M IST"),
            "course_id": course_id,
            "course_title": course_title,
            "topic_index": topic_index,
            "mode": "HO",
            "file_name": zip_name,
            **usage,
        })

    # Save loose .md files directly on disk so they are easy to browse/open without unzipping
    loose_dir = os.path.join(out_dir, p_folder)
    os.makedirs(loose_dir, exist_ok=True)
    for fn, content in docs.items():
        with open(os.path.join(loose_dir, fn), "w", encoding="utf-8") as f:
            f.write(content)

    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for fn, content in docs.items():
            zf.writestr(f"{p_folder}/{fn}", content)
    stored_db = upsert_generated_docs(course_id, topic_index, "ho", zip_name, docs, gen_by)
    return {
        "ok": True,
        "mode": "ho",
        "topic_index": topic_index,
        "file_path": zip_path,
        "file_name": zip_name,
        "loose_dir": loose_dir,
        "files": docs,
        "generated_by": gen_by,
        "stored_in_db": stored_db,
        "usage": usage,
    }


def read_single_topic_docs(factory_root: str, course_id: str, file_name: str) -> Dict[str, Any]:
    """Read generated KU (.md) or HO (.zip) single-topic docs from local disk or Supabase Postgres fallback."""
    safe_cid = os.path.basename(course_id)
    safe_fn = os.path.basename(file_name)
    fpath = os.path.join(factory_root, safe_cid, "single_topics", safe_fn)
    if os.path.exists(fpath):
        if safe_fn.endswith(".md"):
            with open(fpath, "r", encoding="utf-8") as f:
                return {"mode": "ku", "file_name": safe_fn, "files": {safe_fn: f.read()}, "stored_in": "local"}
        docs: Dict[str, str] = {}
        with zipfile.ZipFile(fpath, "r") as zf:
            for name in sorted(zf.namelist()):
                if name.endswith(".md"):
                    docs[os.path.basename(name)] = zf.read(name).decode("utf-8", errors="replace")
        return {"mode": "ho", "file_name": safe_fn, "files": docs, "stored_in": "local"}

    # Ephemeral-disk fallback: restore straight from Supabase Postgres
    db_docs = read_generated_docs_db(safe_cid, safe_fn)
    if db_docs:
        mode = "ku" if safe_fn.endswith(".md") else "ho"
        return {"mode": mode, "file_name": safe_fn, "files": db_docs, "stored_in": "supabase"}
    raise FileNotFoundError(f"Not found: {safe_fn}")


def save_single_topic_doc(
    factory_root: str,
    course_id: str,
    file_name: str,
    doc_key: str,
    content: str,
) -> Dict[str, Any]:
    """Persist user edits back to local disk (if present) AND Supabase Postgres."""
    safe_cid = os.path.basename(course_id)
    safe_fn = os.path.basename(file_name)
    safe_key = os.path.basename(doc_key)
    fpath = os.path.join(factory_root, safe_cid, "single_topics", safe_fn)
    saved_db = save_generated_doc_db(safe_cid, safe_fn, safe_key, content)
    saved_local = False

    if os.path.exists(fpath):
        if safe_fn.endswith(".md"):
            with open(fpath, "w", encoding="utf-8") as f:
                f.write(content)
            saved_local = True
        else:
            tmp_path = fpath + ".tmp"
            updated = False
            with zipfile.ZipFile(fpath, "r") as zin, zipfile.ZipFile(tmp_path, "w", compression=zipfile.ZIP_DEFLATED) as zout:
                for item in zin.infolist():
                    if os.path.basename(item.filename) == safe_key:
                        zout.writestr(item.filename, content.encode("utf-8"))
                        updated = True
                    else:
                        zout.writestr(item, zin.read(item.filename))
            if updated:
                os.replace(tmp_path, fpath)
                saved_local = True
            else:
                os.remove(tmp_path)

    if not saved_local and not saved_db:
        raise FileNotFoundError(f"Not found: {safe_fn}")
    return {"ok": True, "file_name": safe_fn, "doc_key": safe_key, "saved_db": saved_db}


def list_single_topic_docs(factory_root: str, course_id: str) -> List[Dict[str, Any]]:
    """List all generated single-topic KU/HO files from local disk merged with Supabase Postgres."""
    safe_cid = os.path.basename(course_id)
    by_name: Dict[str, Dict[str, Any]] = {}

    for row in list_generated_docs_db(safe_cid):
        by_name[row["file_name"]] = row

    out_dir = os.path.join(factory_root, safe_cid, "single_topics")
    if os.path.isdir(out_dir):
        for fn in os.listdir(out_dir):
            if not (fn.endswith(".md") or fn.endswith(".zip")):
                continue
            full = os.path.join(out_dir, fn)
            st = os.stat(full)
            mode = "ku" if fn.endswith(".md") else "ho"
            m = re.search(r"_Topic_(\d+)_", fn)
            by_name[fn] = {
                "file_name": fn,
                "mode": mode,
                "topic_index": int(m.group(1)) if m else 0,
                "size_bytes": st.st_size,
                "updated_at": datetime.fromtimestamp(st.st_mtime, tz=IST).strftime("%Y-%m-%d %H:%M IST"),
                "download_url": f"/api/download/factory-file?id={safe_cid}&file={fn}",
                "stored_in": "local+supabase" if fn in by_name else "local",
            }

    items = list(by_name.values())
    items.sort(key=lambda x: (x["updated_at"], x["topic_index"]), reverse=True)
    return items
