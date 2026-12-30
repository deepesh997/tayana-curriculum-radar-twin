"""Renders generated KU/HO Markdown docs through Tayana Academy's Master HTML Template."""

from __future__ import annotations

import html
import json
import os
from typing import Any, Dict
from urllib.parse import quote

PKG_DIR = os.path.dirname(os.path.abspath(__file__))
TEMPLATE_PATH = os.path.join(PKG_DIR, "templates", "master_course_doc.html")


def _safe_json_for_script(obj: Dict[str, Any]) -> str:
    """Escape closing script tags so arbitrary Markdown can sit safely inside <script type='application/json'>."""
    raw = json.dumps(obj, ensure_ascii=False)
    return raw.replace("</", "<\\/").replace("<!--", "<\\!--")


def render_master_course_html(
    course_id: str,
    title: str,
    ecosystem: str,
    mode: str,
    file_name: str,
    files: Dict[str, str],
    topic_index: int = 0,
    champion: str = "",
    updated_at: str = "",
    review_status: str = "",
    review_notes: str = "",
    all_docs: list[Dict[str, Any]] | None = None,
) -> str:
    """Return a self-contained branded HTML page built from the single Master HTML Template."""
    with open(TEMPLATE_PATH, "r", encoding="utf-8") as f:
        tpl = f.read()

    payload = {
        "course_id": course_id,
        "title": title,
        "ecosystem": ecosystem,
        "mode": (mode or "ku").lower(),
        "file_name": file_name,
        "topic_index": int(topic_index or 0),
        "champion": champion,
        "updated_at": updated_at,
        "review_status": review_status,
        "review_notes": review_notes,
        "files": files or {},
        "all_docs": all_docs or [],
    }

    dl_url = f"/api/download/html?id={quote(course_id)}&file={quote(file_name)}"
    return (
        tpl.replace("{{TITLE}}", html.escape(title or file_name))
        .replace("{{FILE_NAME}}", html.escape(file_name))
        .replace("{{DOWNLOAD_HTML_URL}}", dl_url)
        .replace("{{PAYLOAD_JSON}}", _safe_json_for_script(payload))
    )
