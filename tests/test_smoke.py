"""Smoke tests for Tayana Academy Market & Curriculum Radar Twin."""

from __future__ import annotations

import os
import unittest

import yaml

from radar_twin.fetcher import _parse_rss_or_atom
from radar_twin.tracker_loader import load_curriculum_baseline

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class RadarTwinSmokeTests(unittest.TestCase):
    def test_ecosystems_config_has_16_tracks(self) -> None:
        cfg_path = os.path.join(REPO_ROOT, "radar_twin", "ecosystems.yaml")
        with open(cfg_path, "r", encoding="utf-8") as f:
            cfg = yaml.safe_load(f)
        ecosystems = cfg.get("ecosystems", [])
        self.assertEqual(len(ecosystems), 16)
        for eco in ecosystems:
            self.assertIn("id", eco)
            self.assertIn("name", eco)
            self.assertTrue(eco.get("sources"), f"Track {eco.get('id')} has no sources")

    def test_curriculum_baseline_loads_from_data_baselines(self) -> None:
        items = load_curriculum_baseline(REPO_ROOT)
        self.assertGreaterEqual(len(items), 200)

    def test_rss_parser_handles_standard_item(self) -> None:
        xml = """<?xml version="1.0" encoding="UTF-8"?>
        <rss version="2.0"><channel>
          <item>
            <title>SAP Joule Studio Update</title>
            <link>https://example.com/joule</link>
            <description><![CDATA[<p>New agentic capability.</p>]]></description>
            <pubDate>Mon, 21 Dec 2026 08:00:00 GMT</pubDate>
          </item>
        </channel></rss>"""
        parsed = _parse_rss_or_atom(xml, "sap", "SAP", "Test Feed", max_items=5)
        self.assertEqual(len(parsed), 1)
        self.assertEqual(parsed[0].title, "SAP Joule Studio Update")
        self.assertEqual(parsed[0].published_at, "2026-12-21")

    def test_core_modules_importable(self) -> None:
        import radar_twin.analyzer  # noqa: F401
        import radar_twin.dashboard_server  # noqa: F401
        import radar_twin.market_intel  # noqa: F401
        import radar_twin.reporter  # noqa: F401
        import radar_twin.run_radar  # noqa: F401
        import radar_twin.supabase_sync  # noqa: F401

    def test_lifecycle_does_not_cross_match_sap_joule_to_other_ecosystems(self) -> None:
        from radar_twin.analyzer import build_lifecycle_matrix

        deltas = [
            {
                "item_id": "d1",
                "ecosystem_name": "Microsoft Dynamics",
                "category": "OUTDATED_LESSON_ALERT",
                "title": "[GitHub] akess93/power-platform-alm (0★)",
                "summary": "Power Platform ALM with GitHub Actions",
                "matched_lessons": ["SAP_Joule_Studio_Course_Tracker.xlsx: Lesson 8"],
            },
            {
                "item_id": "d2",
                "ecosystem_name": "SAP",
                "category": "OUTDATED_LESSON_ALERT",
                "title": "[GitHub] SAP-samples/agent-interoperability (0★)",
                "summary": "SAP Joule agent update",
                "matched_lessons": ["SAP_Joule_Work_Course_Tracker.xlsx: Lesson 3"],
            },
        ]
        matrix = build_lifecycle_matrix(deltas, "2026-12-22")
        by_eco = {p["ecosystem"]: p["to_retire"] for p in matrix["retire_replace_pairs"]}
        self.assertNotIn("SAP_Joule", by_eco["Microsoft Dynamics"])
        self.assertIn("SAP_Joule_Work_Course_Tracker.xlsx", by_eco["SAP"])


if __name__ == "__main__":
    unittest.main()
