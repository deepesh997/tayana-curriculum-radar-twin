"""CLI entry point for Tayana Academy's Market & Ecosystem Radar Twin."""

from __future__ import annotations

import argparse
import json
import os
from datetime import datetime, timedelta, timezone
from typing import List

import yaml

from .analyzer import analyze_items
from .fetcher import (
    fetch_ecosystem_sources,
    load_rss_config,
    load_seen_ids,
    merge_custom_sources,
    save_seen_ids,
)
from .reporter import write_reports
from .tracker_loader import load_curriculum_baseline


def main(argv: List[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Run Tayana Academy Market & Ecosystem Radar Twin")
    parser.add_argument("--ecosystem", help="Optional comma-separated ecosystem IDs to filter (e.g. sap,salesforce)")
    parser.add_argument("--ignore-seen", action="store_true", help="Ignore seen_items.json state (useful for test/backfill)")
    parser.add_argument("--json-only", action="store_true", help="Print JSON summary to stdout for n8n integration")
    args = parser.parse_args(argv)

    pkg_dir = os.path.dirname(os.path.abspath(__file__))
    workspace_dir = os.path.dirname(pkg_dir)
    config_path = os.path.join(pkg_dir, "ecosystems.yaml")
    state_path = os.path.join(pkg_dir, "state", "seen_items.json")
    output_dir = os.path.join(pkg_dir, "output")

    with open(config_path, "r", encoding="utf-8") as f:
        cfg = yaml.safe_load(f)

    rss_cfg = load_rss_config(os.path.join(pkg_dir, "state"))
    rss_params = rss_cfg.get("params", {})
    ecosystems = merge_custom_sources(cfg.get("ecosystems", []), rss_cfg)
    if args.ecosystem:
        wanted = {x.strip().lower() for x in args.ecosystem.split(",") if x.strip()}
        ecosystems = [e for e in ecosystems if e["id"].lower() in wanted]

    curriculum = load_curriculum_baseline(workspace_dir)
    raw_items, statuses = fetch_ecosystem_sources(
        ecosystems,
        timeout=int(rss_params.get("timeout_sec", 12)),
        max_items=int(rss_params.get("max_items_per_feed", 15)),
        lookback_days=int(rss_params.get("lookback_days", 7)),
    )

    dedup_enabled = bool(rss_params.get("dedup_enabled", True))
    seen = {} if (args.ignore_seen or not dedup_enabled) else load_seen_ids(state_path)
    new_items = [item for item in raw_items if item.item_id not in seen]

    deltas = analyze_items(new_items, ecosystems, curriculum)
    paths = write_reports(output_dir, deltas, statuses, len(curriculum))

    # Persist all fetched item IDs so tomorrow's run only surfaces new deltas
    today = datetime.now(timezone(timedelta(hours=5, minutes=30))).strftime("%Y-%m-%d")
    full_seen = load_seen_ids(state_path)
    for item in raw_items:
        full_seen.setdefault(item.item_id, today)
    save_seen_ids(state_path, full_seen)

    if args.json_only:
        with open(paths["json"], "r", encoding="utf-8") as f:
            print(f.read())
    else:
        ok_cnt = sum(1 for s in statuses if s.ok)
        print(f"Baseline curriculum items loaded: {len(curriculum)}")
        print(f"Sources polled: {ok_cnt}/{len(statuses)} succeeded")
        print(f"Raw items fetched: {len(raw_items)} | New unseen: {len(new_items)} | Flagged deltas: {len(deltas)}")
        print(f"Reports written:\n  MD:   {paths['markdown']}\n  XLSX: {paths['excel']}\n  JSON: {paths['json']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
