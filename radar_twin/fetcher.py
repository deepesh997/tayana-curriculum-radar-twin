"""Fetches RSS/Atom feeds and GitHub repositories across all configured ecosystems."""

from __future__ import annotations

import hashlib
import json
import os
import re
import time
import xml.etree.ElementTree as ET
from dataclasses import asdict, dataclass
from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime
from typing import Any, Dict, List, Optional

import requests
from bs4 import BeautifulSoup

IST = timezone(timedelta(hours=5, minutes=30))

USER_AGENT = "TayanaAcademy-MarketRadarTwin/1.0 (+https://tayana.academy)"


def _load_dotenv_if_needed() -> None:
    """Load key=value pairs from repo-root .env into os.environ without overriding existing vars."""
    repo_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    env_path = os.path.join(repo_root, ".env")
    if not os.path.exists(env_path):
        return
    try:
        with open(env_path, "r", encoding="utf-8") as f:
            for line in f:
                s = line.strip()
                if not s or s.startswith("#") or "=" not in s:
                    continue
                key, val = s.split("=", 1)
                key = key.strip()
                val = val.strip().strip('"').strip("'")
                if key and key not in os.environ:
                    os.environ[key] = val
    except Exception:
        pass


@dataclass
class RawItem:
    item_id: str
    ecosystem_id: str
    ecosystem_name: str
    source_name: str
    source_type: str
    title: str
    url: str
    summary: str
    published_at: str


@dataclass
class SourceStatus:
    ecosystem_id: str
    ecosystem_name: str
    source_name: str
    source_type: str
    url: str
    ok: bool
    items_fetched: int
    error: str = ""
    last_success_at: str = ""
    cached: bool = False


def _make_id(url: str, title: str) -> str:
    key = (url or title).strip().lower()
    return hashlib.sha256(key.encode("utf-8")).hexdigest()[:16]


def _clean_html(raw: str) -> str:
    if not raw:
        return ""
    soup = BeautifulSoup(raw, "html.parser")
    text = re.sub(r"\s+", " ", soup.get_text(" ", strip=True))
    return text[:600]


def _parse_date(date_str: str) -> str:
    if not date_str:
        return datetime.now(timezone.utc).strftime("%Y-%m-%d")
    date_str = date_str.strip()
    try:
        dt = parsedate_to_datetime(date_str)
        return dt.astimezone(timezone.utc).strftime("%Y-%m-%d")
    except Exception:
        pass
    m = re.match(r"(\d{4}-\d{2}-\d{2})", date_str)
    if m:
        return m.group(1)
    return datetime.now(timezone.utc).strftime("%Y-%m-%d")


def _parse_rss_or_atom(
    xml_text: str,
    eco_id: str,
    eco_name: str,
    src_name: str,
    max_items: int = 15,
) -> List[RawItem]:
    items: List[RawItem] = []
    try:
        root = ET.fromstring(xml_text)
    except ET.ParseError:
        soup = BeautifulSoup(xml_text, "html.parser")
        for entry in soup.find_all(["item", "entry"])[:max_items]:
            title = entry.find("title").get_text(strip=True) if entry.find("title") else ""
            link_tag = entry.find("link")
            url = ""
            if link_tag:
                url = link_tag.get("href") or link_tag.get_text(strip=True)
            desc_tag = entry.find(["description", "summary", "content"])
            summary = _clean_html(desc_tag.get_text() if desc_tag else "")
            pub_tag = entry.find(["pubdate", "published", "updated"])
            pub = _parse_date(pub_tag.get_text() if pub_tag else "")
            if title:
                items.append(
                    RawItem(
                        item_id=_make_id(url, title),
                        ecosystem_id=eco_id,
                        ecosystem_name=eco_name,
                        source_name=src_name,
                        source_type="rss",
                        title=title,
                        url=url,
                        summary=summary,
                        published_at=pub,
                    )
                )
        return items

    # Standard RSS <channel><item>
    channel_items = root.findall(".//item")
    if channel_items:
        for el in channel_items[:max_items]:
            title = (el.findtext("title") or "").strip()
            url = (el.findtext("link") or "").strip()
            summary = _clean_html(el.findtext("description") or el.findtext("{http://purl.org/rss/1.0/modules/content/}encoded") or "")
            pub = _parse_date(el.findtext("pubDate") or el.findtext("{http://purl.org/dc/elements/1.1/}date") or "")
            if title:
                items.append(
                    RawItem(
                        item_id=_make_id(url, title),
                        ecosystem_id=eco_id,
                        ecosystem_name=eco_name,
                        source_name=src_name,
                        source_type="rss",
                        title=title,
                        url=url,
                        summary=summary,
                        published_at=pub,
                    )
                )
        return items

    # Atom <entry>
    ns = {"atom": "http://www.w3.org/2005/Atom"}
    entries = root.findall(".//atom:entry", ns) or root.findall(".//entry")
    for el in entries[:max_items]:
        title = (el.findtext("atom:title", default="", namespaces=ns) or el.findtext("title") or "").strip()
        link_el = el.find("atom:link", ns) or el.find("link")
        url = link_el.attrib.get("href", "") if link_el is not None else ""
        summary_raw = (
            el.findtext("atom:summary", default="", namespaces=ns)
            or el.findtext("atom:content", default="", namespaces=ns)
            or el.findtext("summary")
            or el.findtext("content")
            or ""
        )
        pub_raw = (
            el.findtext("atom:updated", default="", namespaces=ns)
            or el.findtext("atom:published", default="", namespaces=ns)
            or el.findtext("updated")
            or ""
        )
        if title:
            items.append(
                RawItem(
                    item_id=_make_id(url, title),
                    ecosystem_id=eco_id,
                    ecosystem_name=eco_name,
                    source_name=src_name,
                    source_type="rss",
                    title=title,
                    url=url,
                    summary=_clean_html(summary_raw),
                    published_at=_parse_date(pub_raw),
                )
            )
    return items


def _fetch_github_search(
    url: str,
    eco_id: str,
    eco_name: str,
    src_name: str,
    timeout: int = 12,
    max_items: int = 10,
) -> List[RawItem]:
    headers = {
        "User-Agent": USER_AGENT,
        "Accept": "application/vnd.github+json",
    }
    _load_dotenv_if_needed()
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    resp = requests.get(url, headers=headers, timeout=timeout)
    if resp.status_code in (403, 429):
        remaining = resp.headers.get("X-RateLimit-Remaining")
        if remaining == "0" or "rate limit" in resp.text.lower():
            hint = "Set GITHUB_TOKEN in .env to raise GitHub Search API limit (10 req/min unauthenticated)."
            raise RuntimeError(f"{resp.status_code} GitHub rate limit exceeded. {hint}")
    resp.raise_for_status()
    data = resp.json()
    items: List[RawItem] = []
    for repo in data.get("items", [])[:max_items]:
        full_name = repo.get("full_name", "")
        html_url = repo.get("html_url", "")
        desc = repo.get("description") or "No description provided."
        stars = repo.get("stargazers_count", 0)
        pushed = _parse_date(repo.get("pushed_at") or repo.get("updated_at") or "")
        items.append(
            RawItem(
                item_id=_make_id(html_url, full_name),
                ecosystem_id=eco_id,
                ecosystem_name=eco_name,
                source_name=src_name,
                source_type="github",
                title=f"[GitHub] {full_name} ({stars}★)",
                url=html_url,
                summary=desc[:500],
                published_at=pushed,
            )
        )
    return items


def default_rss_config() -> Dict[str, Any]:
    return {
        "params": {
            "timeout_sec": 12,
            "max_items_per_feed": 15,
            "lookback_days": 7,
            "dedup_enabled": True,
        },
        "custom_sources": [],
    }


def load_rss_config(state_dir: str) -> Dict[str, Any]:
    path = os.path.join(state_dir, "rss_config.json")
    cfg = default_rss_config()
    if os.path.exists(path):
        try:
            with open(path, "r", encoding="utf-8") as f:
                raw = json.load(f)
            if isinstance(raw, dict):
                cfg["params"].update(raw.get("params") or {})
                if isinstance(raw.get("custom_sources"), list):
                    cfg["custom_sources"] = raw["custom_sources"]
        except Exception:
            pass
    return cfg


def save_rss_config(state_dir: str, cfg: Dict[str, Any]) -> None:
    os.makedirs(state_dir, exist_ok=True)
    path = os.path.join(state_dir, "rss_config.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(cfg, f, indent=2, ensure_ascii=False)


def merge_custom_sources(ecosystems: List[Dict[str, Any]], cfg: Dict[str, Any]) -> List[Dict[str, Any]]:
    custom = cfg.get("custom_sources") or []
    if not custom:
        return ecosystems
    by_id = {e["id"]: {**e, "sources": list(e.get("sources", []))} for e in ecosystems}
    for src in custom:
        eid = src.get("ecosystem_id")
        if eid in by_id and src.get("url"):
            by_id[eid]["sources"].append({
                "name": src.get("name") or "Custom RSS Feed",
                "type": src.get("type") or "rss",
                "url": src["url"],
                "custom": True,
            })
    return [by_id[e["id"]] for e in ecosystems]


def _rss_cache_path() -> str:
    pkg_dir = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(pkg_dir, "state", "rss_cache.json")


def _load_rss_cache() -> Dict[str, Any]:
    path = _rss_cache_path()
    if not os.path.exists(path):
        return {}
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
        return data if isinstance(data, dict) else {}
    except Exception:
        return {}


def _save_rss_cache(cache: Dict[str, Any]) -> None:
    path = _rss_cache_path()
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            json.dump(cache, f, indent=2, ensure_ascii=False)
    except Exception:
        pass


def _get_rss_with_retry(url: str, timeout: int, last_gnews_ts: float) -> tuple[requests.Response, float]:
    """Fetch RSS/Atom with request throttling and exponential backoff (2s -> 4s -> 8s) on 429/503."""
    is_gnews = "news.google.com" in url
    min_gap = 2.0 if is_gnews else 0.0
    if is_gnews:
        elapsed = time.monotonic() - last_gnews_ts
        if last_gnews_ts and elapsed < min_gap:
            time.sleep(min_gap - elapsed)
        last_gnews_ts = time.monotonic()

    last_resp: Optional[requests.Response] = None
    for attempt in range(4):
        resp = requests.get(url, headers={"User-Agent": USER_AGENT}, timeout=timeout)
        last_resp = resp
        if resp.status_code not in (429, 503):
            resp.raise_for_status()
            return resp, last_gnews_ts
        if attempt == 3:
            break
        retry_after = resp.headers.get("Retry-After")
        backoff = 2.0 * (2 ** attempt)  # 2s, 4s, 8s
        try:
            wait_s = min(float(retry_after), 10.0) if retry_after else backoff
        except ValueError:
            wait_s = backoff
        time.sleep(wait_s)
        if is_gnews:
            last_gnews_ts = time.monotonic()

    assert last_resp is not None
    last_resp.raise_for_status()
    return last_resp, last_gnews_ts


def fetch_ecosystem_sources(
    ecosystems: List[Dict[str, Any]],
    timeout: int = 12,
    max_items: int = 15,
    lookback_days: int = 7,
) -> tuple[List[RawItem], List[SourceStatus]]:
    """Fetch all configured sources across ecosystems with fault isolation, backoff, and last-good cache."""
    all_items: List[RawItem] = []
    statuses: List[SourceStatus] = []
    _load_dotenv_if_needed()
    cache = _load_rss_cache()
    cache_dirty = False
    last_gnews_ts = 0.0
    last_github_ts = 0.0
    github_rate_limited = False
    now_ist = datetime.now(IST).strftime("%Y-%m-%d %H:%M IST")

    for eco in ecosystems:
        eco_id = eco["id"]
        eco_name = eco["name"]
        for src in eco.get("sources", []):
            src_name = src["name"]
            src_type = src["type"]
            url = src["url"]
            if lookback_days != 7 and "when:7d" in url:
                url = url.replace("when:7d", f"when:{lookback_days}d")
            try:
                if src_type == "github_search":
                    if github_rate_limited:
                        raise RuntimeError(
                            "Skipped: GitHub Search API rate limit already exhausted. "
                            "Set GITHUB_TOKEN in .env to raise the 10 req/min limit."
                        )
                    min_gap = 0.2 if os.environ.get("GITHUB_TOKEN") else 0.5
                    elapsed = time.monotonic() - last_github_ts
                    if last_github_ts and elapsed < min_gap:
                        time.sleep(min_gap - elapsed)
                    last_github_ts = time.monotonic()
                    fetched = _fetch_github_search(url, eco_id, eco_name, src_name, timeout=timeout, max_items=max_items)
                else:
                    resp, last_gnews_ts = _get_rss_with_retry(url, timeout=timeout, last_gnews_ts=last_gnews_ts)
                    fetched = _parse_rss_or_atom(resp.text, eco_id, eco_name, src_name, max_items=max_items)
                all_items.extend(fetched)
                cache[url] = {
                    "last_success_at": now_ist,
                    "items": [asdict(it) for it in fetched],
                }
                cache_dirty = True
                statuses.append(
                    SourceStatus(
                        ecosystem_id=eco_id,
                        ecosystem_name=eco_name,
                        source_name=src_name,
                        source_type=src_type,
                        url=url,
                        ok=True,
                        items_fetched=len(fetched),
                        last_success_at=now_ist,
                        cached=False,
                    )
                )
            except Exception as exc:
                msg = str(exc)[:180]
                if src_type == "github_search" and "rate limit" in msg.lower():
                    github_rate_limited = True
                cached_entry = cache.get(url)
                if cached_entry and cached_entry.get("items"):
                    restored = [RawItem(**it) for it in cached_entry["items"] if isinstance(it, dict)]
                    all_items.extend(restored)
                    statuses.append(
                        SourceStatus(
                            ecosystem_id=eco_id,
                            ecosystem_name=eco_name,
                            source_name=src_name,
                            source_type=src_type,
                            url=url,
                            ok=True,
                            items_fetched=len(restored),
                            error=f"Served from cache ({msg[:100]})",
                            last_success_at=cached_entry.get("last_success_at", ""),
                            cached=True,
                        )
                    )
                else:
                    statuses.append(
                        SourceStatus(
                            ecosystem_id=eco_id,
                            ecosystem_name=eco_name,
                            source_name=src_name,
                            source_type=src_type,
                            url=url,
                            ok=False,
                            items_fetched=0,
                            error=msg,
                            last_success_at=(cached_entry or {}).get("last_success_at", ""),
                            cached=False,
                        )
                    )
    if cache_dirty:
        _save_rss_cache(cache)
    return all_items, statuses


def load_seen_ids(state_path: str) -> Dict[str, str]:
    if not os.path.exists(state_path):
        return {}
    try:
        with open(state_path, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return {}


def save_seen_ids(state_path: str, seen: Dict[str, str]) -> None:
    os.makedirs(os.path.dirname(state_path), exist_ok=True)
    with open(state_path, "w", encoding="utf-8") as f:
        json.dump(seen, f, indent=2, sort_keys=True)
