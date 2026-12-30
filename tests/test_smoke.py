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

    def test_dynamic_course_blueprint_varies_by_course_and_evidence(self) -> None:
        from radar_twin.market_intel import build_course_blueprint

        minimal_course = {
            "ecosystem": "Python Foundation",
            "proposed_title": "Python Foundation: FastAPI Basics",
            "supporting_items": [],
        }
        minimal_mkt = {
            "track_group": "Core Track",
            "market_maturity": "Mainstream",
            "buyer_pain_points": ["AsyncIO race conditions"],
            "white_space_gap": "",
            "competitors": [],
        }
        rich_course = {
            "ecosystem": "Salesforce",
            "proposed_title": "Salesforce: MCP & Agentic Tool Integration",
            "supporting_items": [
                {"title": "[GitHub] example/agentforce-mcp (5★)", "published_at": "2026-12-20"},
                {"title": "Salesforce Agentforce Release", "published_at": "2026-12-21"},
            ],
        }
        rich_mkt = {
            "track_group": "ERP Ecosystem",
            "market_maturity": "Production Ready",
            "buyer_pain_points": ["Incomplete CRM data", "Quote-to-cash ERP gaps"],
            "white_space_gap": "Pro-code MCP tool integration, external ERP sync",
            "what_they_cover": "Trailhead badges",
            "competitors": [{"provider": "Salesforce Trailhead"}],
            "topic4_lab_hook": "Build an Agentforce + MCP bridge",
        }
        bp_min = build_course_blueprint(minimal_course, minimal_mkt)
        bp_rich = build_course_blueprint(rich_course, rich_mkt)
        self.assertNotEqual(bp_min["total_topics"], bp_rich["total_topics"])
        self.assertGreater(bp_rich["total_topics"], bp_min["total_topics"])
        self.assertTrue(all(len(t["lessons"]) >= 2 for t in bp_rich["blueprint"]))

    def test_course_factory_generates_verified_ho_and_ku_packs(self) -> None:
        import tempfile
        from radar_twin.course_factory import generate_factory_package
        from radar_twin.market_intel import build_course_blueprint

        course = {
            "course_id": "test-sf-01",
            "ecosystem": "Salesforce",
            "proposed_title": "Salesforce: MCP & Agentic Tool Integration",
            "assigned_champion": "Durgesh (Pro-Code Champion)",
            "target_roles": "Solution Architects",
            "buyer_pain_points": ["Incomplete CRM data"],
            "topic4_lab_hook": "Build an Agentforce + MCP bridge",
            "supporting_items": [{"title": "Agentforce MCP Repo", "url": "https://example.com", "published_at": "2026-12-22"}],
        }
        mkt = {
            "track_group": "ERP Ecosystem",
            "market_maturity": "Production Ready",
            "buyer_pain_points": course["buyer_pain_points"],
            "white_space_gap": "Pro-code MCP integration",
            "what_they_cover": "Trailhead basics",
            "competitors": [{"provider": "Salesforce Trailhead"}],
            "topic4_lab_hook": course["topic4_lab_hook"],
        }
        bp = build_course_blueprint(course, mkt)
        course.update(bp)

        with tempfile.TemporaryDirectory() as tmp:
            res = generate_factory_package(course, tmp)
            self.assertTrue(res["ok"], f"verify failed: {res}")
            self.assertGreaterEqual(res["ho_projects"], 2)
            self.assertEqual(res["ku_modules"], bp["total_topics"])
            self.assertTrue(os.path.exists(res["zip_path"]))

    def test_lifecycle_matrix_returns_all_items_without_40_cap(self) -> None:
        from radar_twin.analyzer import build_lifecycle_matrix

        deltas = [
            {
                "item_id": f"new-{i}",
                "ecosystem_name": "SAP",
                "category": "NEW_AGENTIC_FEATURE",
                "title": f"SAP Feature {i}",
                "summary": "New capability",
            }
            for i in range(60)
        ] + [
            {
                "item_id": f"ret-{i}",
                "ecosystem_name": "SAP",
                "category": "OUTDATED_LESSON_ALERT",
                "title": f"SAP Update {i}",
                "summary": "Deprecated legacy flow",
            }
            for i in range(55)
        ]
        matrix = build_lifecycle_matrix(deltas, "2026-12-24")
        self.assertEqual(len(matrix["new_items"]), 60)
        self.assertEqual(len(matrix["retire_replace_pairs"]), 55)

    def test_phase1_rate_limiter_blocks_over_limit(self) -> None:
        from radar_twin.dashboard_server import _RateLimiter

        rl = _RateLimiter()
        self.assertEqual(rl.allow("k1", max_requests=2, window_sec=60.0)[0], True)
        self.assertEqual(rl.allow("k1", max_requests=2, window_sec=60.0)[0], True)
        allowed, retry_after = rl.allow("k1", max_requests=2, window_sec=60.0)
        self.assertFalse(allowed)
        self.assertGreaterEqual(retry_after, 1)

    def test_phase1_admin_token_constant_time_check(self) -> None:
        from radar_twin.dashboard_server import _is_expensive_post, _token_matches

        self.assertTrue(_token_matches("", ""))  # auth disabled
        self.assertFalse(_token_matches("", "secret123"))
        self.assertFalse(_token_matches("wrong", "secret123"))
        self.assertTrue(_token_matches("secret123", "secret123"))
        self.assertTrue(_is_expensive_post("/api/generate-factory-pack"))
        self.assertTrue(_is_expensive_post("/api/generate-course-draft"))
        self.assertTrue(_is_expensive_post("/api/run-radar"))
        self.assertFalse(_is_expensive_post("/api/approve"))

    def test_phase2_feature_flags_parsing(self) -> None:
        from unittest.mock import patch
        from radar_twin.dashboard_server import _feature_enabled

        with patch.dict(os.environ, {}, clear=False):
            os.environ.pop("FEATURE_TEST_FLAG", None)
            self.assertTrue(_feature_enabled("FEATURE_TEST_FLAG", default=True))
            self.assertFalse(_feature_enabled("FEATURE_TEST_FLAG", default=False))
        with patch.dict(os.environ, {"FEATURE_TEST_FLAG": "false"}):
            self.assertFalse(_feature_enabled("FEATURE_TEST_FLAG", default=True))
        with patch.dict(os.environ, {"FEATURE_TEST_FLAG": "0"}):
            self.assertFalse(_feature_enabled("FEATURE_TEST_FLAG", default=True))
        with patch.dict(os.environ, {"FEATURE_TEST_FLAG": "true"}):
            self.assertTrue(_feature_enabled("FEATURE_TEST_FLAG", default=False))

    def test_phase3_gzip_compression_helper(self) -> None:
        from radar_twin.dashboard_server import _gzip_if_accepted

        payload = (b'{"delta":"' + b"x" * 1024 + b'"}')
        raw, gz_off = _gzip_if_accepted(payload, "application/json", "")
        self.assertFalse(gz_off)
        self.assertEqual(raw, payload)

        comp, gz_on = _gzip_if_accepted(payload, "application/json; charset=utf-8", "gzip, deflate, br")
        self.assertTrue(gz_on)
        self.assertLess(len(comp), len(payload))

        small = b'{"ok":true}'
        same, gz_small = _gzip_if_accepted(small, "application/json", "gzip")
        self.assertFalse(gz_small)
        self.assertEqual(same, small)

    def test_scheduler_does_not_fire_before_8am_ist(self) -> None:
        from radar_twin.dashboard_server import _should_run_daily_scan

        # Midnight (00:01 IST) must NOT trigger stale catch-up scan
        self.assertEqual(_should_run_daily_scan("2026-12-28", "2026-12-29", 0, ""), (False, False))
        self.assertEqual(_should_run_daily_scan("2026-12-28", "2026-12-29", 7, ""), (False, False))
        # At 08:00 IST -> scheduled run
        self.assertEqual(_should_run_daily_scan("2026-12-28", "2026-12-29", 8, ""), (True, False))
        # After 08:00 IST with stale digest -> catch-up run
        self.assertEqual(_should_run_daily_scan("2026-12-28", "2026-12-29", 11, ""), (True, True))
        # Already ran today -> skip
        self.assertEqual(_should_run_daily_scan("2026-12-28", "2026-12-29", 8, "2026-12-29"), (False, False))

    def test_course_review_twin_rubric_and_security_gates(self) -> None:
        from radar_twin.course_reviewer import review_topic_doc

        good_ho = {
            "concept_guide.md": "# Project 1\n## Core Concepts\nOverview.\n```mermaid\nflowchart LR\n  A[\"User\"] --> B[\"Agent\"]\n```\n" + ("word " * 250),
            "requirement_document.md": "## 1. Project Overview\nBuild overview.\n## 2. Problem Statement\nPain point solved.\n### Security & Error-Handling Gates\nNever hardcode API keys.\n" + ("req " * 200),
            "implementation_plan.md": "### Step 0: Prerequisites\n### Phase 1: Build\n```text\nprompt\n```\n" + ("step " * 250),
            "test_plan.md": "### QA Test Matrix\n### Marking Criteria (100 Marks)\nPassing: >= 75\n" + ("test " * 200),
        }
        res_good = review_topic_doc("c1", "Test Course", "p1.zip", "ho", good_ho, topic_index=2, use_ai=False)
        self.assertGreaterEqual(res_good["score"], 85)
        self.assertEqual(res_good["verdict"], "Ready for Champion")

        bad_ku = {
            "mod.md": "TODO finish this\nLead Course Director: X\n```mermaid\nflowchart LR\n  A[\"\"Bad\"\"] --> B[X]\n```\nKey: sk-1234567890abcdefghijklmnop"
        }
        res_bad = review_topic_doc("c1", "Test Course", "m2.md", "ku", bad_ku, topic_index=2, use_ai=False)
        self.assertEqual(res_bad["verdict"], "Reject")
        failed_ids = {c["id"] for c in res_bad["checks"] if c["status"] == "fail"}
        self.assertIn("secrets", failed_ids)
        self.assertIn("mermaid", failed_ids)

    def test_master_html_template_renders_safely(self) -> None:
        from radar_twin.html_renderer import render_master_course_html

        out = render_master_course_html(
            course_id="course-sn-1",
            title="ServiceNow: Agentic AI",
            ecosystem="ServiceNow",
            mode="ho",
            file_name="topic1_ho.zip",
            files={
                "concept_guide.md": "# Concept\n</script> safe test",
                "implementation_plan.md": "## Step 0\n```mermaid\nflowchart LR\n  A[\"Start\"] --> B[\"End\"]\n```",
            },
            topic_index=1,
            champion="Durgesh",
            review_status="Approved",
        )
        self.assertIn("Tayana Academy", out)
        self.assertIn("ServiceNow: Agentic AI", out)
        self.assertIn("doc-payload", out)
        self.assertNotIn("</script> safe test", out)
        self.assertIn("<\\/script> safe test", out)


if __name__ == "__main__":
    unittest.main()
