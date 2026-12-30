"""Course Review Twin — evaluates generated Lesson/Topic KU & HO docs against Tayana Academy standards."""

from __future__ import annotations

import re
from datetime import datetime, timedelta, timezone
from typing import Any, Dict, List

from .course_factory import _call_llm, _extract_json_object, _record_ai_usage

IST = timezone(timedelta(hours=5, minutes=30))

HO_REQUIRED_FILES = [
    "concept_guide.md",
    "requirement_document.md",
    "implementation_plan.md",
    "test_plan.md",
]

SECRET_PATTERNS = [
    (re.compile(r"sk-[A-Za-z0-9_\-]{20,}"), "OpenAI-style API key"),
    (re.compile(r"github_pat_[A-Za-z0-9_]{20,}"), "GitHub PAT token"),
    (re.compile(r"ghp_[A-Za-z0-9]{20,}"), "GitHub classic token"),
    (re.compile(r"sb_secret_[A-Za-z0-9_\-]{12,}"), "Supabase secret key"),
    (re.compile(r"AIza[0-9A-Za-z_\-]{25,}"), "Google/Gemini API key"),
]

PLACEHOLDER_PATTERNS = re.compile(
    r"\b(TODO|TBD|FIXME|lorem ipsum|placeholder text|\[insert [^\]]+\])\b",
    re.IGNORECASE,
)

MERMAID_BLOCK_RE = re.compile(r"```mermaid\s*([\s\S]*?)```", re.IGNORECASE)


def _check(
    check_id: str,
    title: str,
    status: str,
    points: int,
    max_points: int,
    detail: str,
    fix: str = "",
) -> Dict[str, Any]:
    return {
        "id": check_id,
        "title": title,
        "status": status,  # pass | warn | fail
        "points": points,
        "max_points": max_points,
        "detail": detail,
        "fix": fix,
    }


def _count_words(text: str) -> int:
    return len(re.findall(r"\S+", text or ""))


def _check_mermaid_syntax(all_text: str) -> tuple[str, str, str]:
    blocks = MERMAID_BLOCK_RE.findall(all_text)
    if not blocks:
        return "warn", "No Mermaid diagram found in doc(s).", "Add at least one `flowchart LR` architecture diagram."
    bad_issues: List[str] = []
    for idx, blk in enumerate(blocks, 1):
        if '""' in blk:
            bad_issues.append(f"Block #{idx} contains double-double quotes (`\"\"`) inside label")
        if '\\"' in blk:
            bad_issues.append(f"Block #{idx} contains escaped quotes (`\\\"`) inside label")
    if bad_issues:
        return "fail", "; ".join(bad_issues), "Remove escaped `\\\"` or `\"\"` quotes inside Mermaid node labels."
    return "pass", f"{len(blocks)} Mermaid diagram(s) passed syntax quote checks.", ""


def _check_secrets(all_text: str) -> tuple[str, str, str]:
    found = [label for pat, label in SECRET_PATTERNS if pat.search(all_text)]
    if found:
        return "fail", f"Potential secret(s) detected: {', '.join(found)}.", "Replace hardcoded credentials with `.env` placeholders immediately."
    return "pass", "No hardcoded API keys or tokens detected.", ""


def _check_placeholders(all_text: str) -> tuple[str, str, str]:
    hits = sorted({m.group(0) for m in PLACEHOLDER_PATTERNS.finditer(all_text)})
    if hits:
        sample = ", ".join(hits[:5])
        return "warn", f"Found unfinished placeholder(s): {sample}.", "Replace TODO/TBD placeholders with concrete steps or prompts."
    return "pass", "No TODO/TBD/lorem ipsum placeholders found.", ""


def _check_stale_director(all_text: str) -> tuple[str, str, str]:
    if re.search(r"lead\s+course\s+director", all_text, re.IGNORECASE):
        return "warn", "Contains deprecated `Lead Course Director` line.", "Remove the `Lead Course Director` header line or regenerate the doc."
    return "pass", "No deprecated `Lead Course Director` line present.", ""


def review_topic_doc(
    course_id: str,
    course_title: str,
    file_name: str,
    mode: str,
    files: Dict[str, str],
    topic_index: int = 0,
    use_ai: bool = False,
) -> Dict[str, Any]:
    """Run deterministic rubric checks (and optional Azure/LLM deep review) on a KU or HO topic pack."""
    mode_norm = (mode or "ku").lower().strip()
    if mode_norm not in ("ku", "ho"):
        mode_norm = "ho" if len(files) >= 3 else "ku"

    all_text = "\n\n".join(files.values())
    total_words = _count_words(all_text)
    code_blocks = len(re.findall(r"```", all_text)) // 2
    urls = re.findall(r"https?://[^\s\)\]>\"']+", all_text)

    checks: List[Dict[str, Any]] = []

    if mode_norm == "ho":
        present = [f for f in HO_REQUIRED_FILES if f in files and (files[f] or "").strip()]
        missing = [f for f in HO_REQUIRED_FILES if f not in present]
        if not missing:
            checks.append(_check("ho_files", "4-Doc HO Structure", "pass", 20, 20, "All 4 required HO files are present and non-empty."))
        else:
            pts = round(20 * len(present) / len(HO_REQUIRED_FILES))
            checks.append(_check("ho_files", "4-Doc HO Structure", "fail", pts, 20, f"Missing: {', '.join(missing)}", "Regenerate the HO pack so all 4 project docs exist."))

        impl = files.get("implementation_plan.md", "")
        has_steps = bool(re.search(r"step\s*0|prereq", impl, re.I)) and bool(re.search(r"phase\s*1", impl, re.I))
        checks.append(_check(
            "ho_steps", "Chronological Implementation Plan",
            "pass" if has_steps else "warn",
            15 if has_steps else 7, 15,
            "Includes Step 0 prerequisites and phased execution." if has_steps else "Missing clear Step 0 / Phase 1–4 progression.",
            "" if has_steps else "Organize `implementation_plan.md` into Step 0 → Phase 1 → Phase 2 → Phase 3 → Phase 4.",
        ))

        test_md = files.get("test_plan.md", "")
        has_qa = bool(re.search(r"qa\s*test|test\s*id|test\s*matrix", test_md, re.I))
        has_rubric = bool(re.search(r"marking\s*criteria|100\s*marks|passing", test_md, re.I))
        if has_qa and has_rubric:
            checks.append(_check("ho_qa", "QA Test Matrix & Rubric", "pass", 15, 15, "Test matrix and marking criteria are both included."))
        elif has_qa or has_rubric:
            checks.append(_check("ho_qa", "QA Test Matrix & Rubric", "warn", 8, 15, "Only partial QA/rubric content found.", "Ensure `test_plan.md` includes both a QA Test Matrix and 100-mark Marking Criteria."))
        else:
            checks.append(_check("ho_qa", "QA Test Matrix & Rubric", "fail", 0, 15, "Missing QA Test Matrix and Marking Criteria.", "Add structured QA tests, troubleshooting fixes, and rubric to `test_plan.md`."))

        req_md = files.get("requirement_document.md", "")
        has_overview = bool(re.search(r"project\s*overview", req_md, re.I))
        has_problem = bool(re.search(r"problem\s*statement", req_md, re.I))
        if has_overview and has_problem:
            checks.append(_check("ho_req_intro", "Project Overview & Problem Statement", "pass", 10, 10, "Both Project Overview and Problem Statement are documented in `requirement_document.md`."))
        elif has_overview or has_problem:
            missing_part = "Problem Statement" if has_overview else "Project Overview"
            checks.append(_check("ho_req_intro", "Project Overview & Problem Statement", "warn", 5, 10, f"Missing `{missing_part}` in `requirement_document.md`.", f"Add a concise `{missing_part}` section before Project Scope."))
        else:
            checks.append(_check("ho_req_intro", "Project Overview & Problem Statement", "warn", 0, 10, "Missing both `Project Overview` and `Problem Statement` in `requirement_document.md`.", "Add `## 1. Project Overview` and `## 2. Problem Statement` before Project Scope."))

        has_sec = bool(re.search(r"security|privacy|error[\s\-]*handling|api\s*key", req_md, re.I))
        checks.append(_check(
            "ho_security", "Security & Error-Handling Gates",
            "pass" if has_sec else "warn",
            10 if has_sec else 4, 10,
            "Security / error-handling gates documented." if has_sec else "Missing explicit security/error-handling section.",
            "" if has_sec else "Add API-key safety, input validation, and error-handling gates to `requirement_document.md`.",
        ))

        depth_ok = total_words >= 800
        depth_warn = total_words >= 400
        checks.append(_check(
            "depth", "Content Depth (Words & Prompts)",
            "pass" if depth_ok else ("warn" if depth_warn else "fail"),
            10 if depth_ok else (6 if depth_warn else 2), 10,
            f"{total_words:,} words, {code_blocks} code/prompt block(s).",
            "" if depth_ok else "Expand hands-on prompts, expected outputs, and troubleshooting details (target ≥ 800 words).",
        ))
    else:
        has_concepts = bool(re.search(r"core\s*concept|mental\s*model|architecture|overview", all_text, re.I))
        checks.append(_check(
            "ku_concepts", "Core Concepts & Mental Models",
            "pass" if has_concepts else "fail",
            20 if has_concepts else 5, 20,
            "Core concepts / overview section present." if has_concepts else "Missing clear Core Concepts section.",
            "" if has_concepts else "Add a `Core Concepts & Mental Models` section with comparison tables.",
        ))

        has_lab = bool(re.search(r"walkthrough|guided\s*lab|hands[\s\-]*on|step\s*1|prompt", all_text, re.I))
        checks.append(_check(
            "ku_lab", "Guided Lab Walkthrough & Prompts",
            "pass" if has_lab else "warn",
            15 if has_lab else 7, 15,
            f"Lab/prompt guidance present ({code_blocks} code/prompt block(s))." if has_lab else "Limited step-by-step lab walkthrough detected.",
            "" if has_lab else "Add copy-pasteable prompts and expected output checks.",
        ))

        has_quiz = bool(re.search(r"self[\s\-]*check|quiz|assessment|knowledge\s*check", all_text, re.I))
        checks.append(_check(
            "ku_quiz", "Self-Check Quiz & Answer Key",
            "pass" if has_quiz else "warn",
            15 if has_quiz else 5, 15,
            "Self-check quiz included." if has_quiz else "No self-check quiz found.",
            "" if has_quiz else "Add 3–5 quick verification questions with an answer key at the end.",
        ))

        checks.append(_check(
            "ku_sources", "Official Reference URLs",
            "pass" if len(urls) >= 2 else ("warn" if len(urls) == 1 else "fail"),
            10 if len(urls) >= 2 else (5 if len(urls) == 1 else 0), 10,
            f"{len(urls)} reference URL(s) cited.",
            "" if len(urls) >= 2 else "Cite at least 2 official documentation, lab, or repository URLs.",
        ))

        depth_ok = total_words >= 700
        depth_warn = total_words >= 350
        checks.append(_check(
            "depth", "Content Depth (Words & Structure)",
            "pass" if depth_ok else ("warn" if depth_warn else "fail"),
            10 if depth_ok else (6 if depth_warn else 2), 10,
            f"{total_words:,} words, {code_blocks} code/prompt block(s).",
            "" if depth_ok else "Expand explanations, real-world examples, and edge cases (target ≥ 700 words).",
        ))

    # Shared quality & safety gates (30 points total)
    ms, md, mf = _check_mermaid_syntax(all_text)
    checks.append(_check("mermaid", "Mermaid Diagram Syntax", ms, 10 if ms == "pass" else (6 if ms == "warn" else 0), 10, md, mf))

    ss, sd, sf = _check_secrets(all_text)
    checks.append(_check("secrets", "Secret / API Key Safety", ss, 10 if ss == "pass" else 0, 10, sd, sf))

    ps, pd, pf = _check_placeholders(all_text)
    checks.append(_check("placeholders", "No Unfinished Placeholders", ps, 5 if ps == "pass" else 2, 5, pd, pf))

    ds, dd, df = _check_stale_director(all_text)
    checks.append(_check("director", "Deprecated Header Check", ds, 5 if ds == "pass" else 2, 5, dd, df))

    score = sum(c["points"] for c in checks)
    max_score = sum(c["max_points"] for c in checks) or 100
    pct = round(100 * score / max_score)

    has_secret_fail = any(c["id"] == "secrets" and c["status"] == "fail" for c in checks)
    if has_secret_fail or pct < 60:
        verdict = "Reject"
    elif pct < 80:
        verdict = "Needs Revision"
    else:
        verdict = "Ready for Champion"

    fixes = [f"[{c['title']}] {c['fix']}" for c in checks if c["fix"]]

    ai_review: Dict[str, Any] | None = None
    ai_usage: Dict[str, Any] = {}
    if use_ai:
        excerpt = all_text[:18000]
        sys_prompt = (
            "You are the Tayana Academy Course Review Twin — a strict senior curriculum reviewer. "
            "Review the provided course document for technical accuracy, outdated API/feature references, "
            "clarity for First Champions, completeness of hands-on steps, and hallucination risks. "
            "Respond ONLY with valid JSON containing keys: "
            '{"summary": string, "ai_score": number (0-100), "strengths": [string], '
            '"issues": [string], "recommended_fixes": [string]}.'
        )
        usr_prompt = (
            f"Course: {course_title}\nMode: {mode_norm.upper()}\nTopic Index: {topic_index or 'N/A'}\n"
            f"File: {file_name}\n\nDocument Content:\n{excerpt}"
        )
        raw_out, gen_by, usage = _call_llm(sys_prompt, usr_prompt, timeout=90)
        ai_usage = usage or {}
        if raw_out:
            parsed = _extract_json_object(raw_out)
            if parsed and isinstance(parsed, dict):
                ai_review = {
                    "generated_by": gen_by,
                    "summary": str(parsed.get("summary", "")),
                    "ai_score": parsed.get("ai_score"),
                    "strengths": parsed.get("strengths") if isinstance(parsed.get("strengths"), list) else [],
                    "issues": parsed.get("issues") if isinstance(parsed.get("issues"), list) else [],
                    "recommended_fixes": parsed.get("recommended_fixes") if isinstance(parsed.get("recommended_fixes"), list) else [],
                }
            else:
                ai_review = {
                    "generated_by": gen_by,
                    "summary": raw_out[:1200],
                    "ai_score": None,
                    "strengths": [],
                    "issues": [],
                    "recommended_fixes": [],
                }
            if ai_usage.get("total_tokens", 0) > 0:
                _record_ai_usage({
                    "timestamp": datetime.now(IST).strftime("%Y-%m-%d %H:%M IST"),
                    "course_id": course_id,
                    "course_title": course_title,
                    "topic_index": int(topic_index or 0),
                    "mode": f"REVIEW-{mode_norm.upper()}",
                    "file_name": file_name,
                    "provider": ai_usage.get("provider", ""),
                    "model": ai_usage.get("model", ""),
                    "input_tokens": int(ai_usage.get("input_tokens", 0)),
                    "output_tokens": int(ai_usage.get("output_tokens", 0)),
                    "total_tokens": int(ai_usage.get("total_tokens", 0)),
                    "cost_usd": float(ai_usage.get("cost_usd", 0.0)),
                })
        else:
            ai_review = {
                "generated_by": gen_by,
                "summary": "AI deep review unavailable (no AI provider key configured or request failed).",
                "ai_score": None,
                "strengths": [],
                "issues": [],
                "recommended_fixes": [],
            }

    return {
        "ok": True,
        "course_id": course_id,
        "file_name": file_name,
        "mode": mode_norm,
        "topic_index": int(topic_index or 0),
        "reviewed_at": datetime.now(IST).strftime("%Y-%m-%d %H:%M IST"),
        "score": pct,
        "verdict": verdict,
        "word_count": total_words,
        "code_blocks": code_blocks,
        "url_count": len(urls),
        "checks": checks,
        "recommended_fixes": fixes,
        "ai_review": ai_review,
        "ai_usage": ai_usage,
    }
