"""Market Analyst Intelligence: Competitor Watch & White-Space Matrix across all 16 tracks."""

from __future__ import annotations

from typing import Any, Dict, List

COMPETITOR_SIGNALS_KW = {
    "udemy", "coursera", "deeplearning", "pluralsight", "udacity", "edx",
    "bootcamp", "certification", "certificate", "course", "academy", "training",
    "trailhead", "sap learning", "microsoft learn", "now learning", "workshop",
}

COMPETITOR_BENCHMARKS: Dict[str, Dict[str, Any]] = {
    "Low-Code": {
        "track_group": "Core Track",
        "saturation": "Medium",
        "price_band": "$29–$199 Self-Paced / $950 Cohort",
        "competitors": [
            {"provider": "Udemy / YouTube Creators", "offering": "n8n & No-Code AI Automation Workflows", "price": "$19–$89"},
            {"provider": "Microsoft Learn", "offering": "Copilot Studio & Power Automate Paths", "price": "Free / Docs"},
            {"provider": "n8n Academy", "offering": "n8n Level 1 & Level 2 Workflow Certs", "price": "Free"},
        ],
        "what_they_cover": "Toy webhook demos, personal productivity bots, and isolated SaaS triggers.",
        "white_space_gap": "Enterprise ERP webhooks, error-recovery queues, RBAC governance, and voice-to-ERP escalation.",
        "tayana_edge": "8-Topic Enterprise Low-Code + ERP Integration with Topic 4 Live Production Sandbox.",
    },
    "Pro-Code": {
        "track_group": "Core Track",
        "saturation": "Medium",
        "price_band": "$0–$49/mo Platform / $1,400 Cohort",
        "competitors": [
            {"provider": "DeepLearning.AI", "offering": "AI Agents in LangGraph / Multi-Agent CrewAI", "price": "$49/mo"},
            {"provider": "LangChain Academy", "offering": "Introduction to LangGraph & LangSmith", "price": "Free"},
            {"provider": "Udemy", "offering": "Agentic AI Engineering Bootcamps", "price": "$24–$99"},
        ],
        "what_they_cover": "Python toy agents, single-notebook demos, and basic tool-calling loops.",
        "white_space_gap": "FastMCP server design for legacy enterprise APIs, deterministic guardrails, and CI/CD evals.",
        "tayana_edge": "Pro-Code Agent Engineering wired to real ERP/CRM schemas + Topic 4 Capstone.",
    },
    "Python Foundation": {
        "track_group": "Core Track",
        "saturation": "High",
        "price_band": "$15–$79 Self-Paced / $600 Bootcamp",
        "competitors": [
            {"provider": "Coursera / University of Michigan", "offering": "Python for Everybody", "price": "$49/mo"},
            {"provider": "Udemy", "offering": "100 Days of Code / FastAPI Complete Course", "price": "$19–$85"},
            {"provider": "Real Python", "offering": "AsyncIO, Pydantic & Testing Tracks", "price": "$240/yr"},
        ],
        "what_they_cover": "General web/scripting syntax, basic CRUD APIs, and beginner exercises.",
        "white_space_gap": "AI-ready Python (AsyncIO + Pydantic v2 + FastAPI + uv) tailored specifically for agentic backends.",
        "tayana_edge": "Fast-track Python Foundation built as the direct launchpad into Pro-Code & AI Engineering.",
    },
    "ML Engineering": {
        "track_group": "Core Track",
        "saturation": "High",
        "price_band": "$49–$79/mo / $1,800 Cert",
        "competitors": [
            {"provider": "DeepLearning.AI / Coursera", "offering": "Machine Learning Engineering for Production (MLOps)", "price": "$49/mo"},
            {"provider": "Udemy / Made With ML", "offering": "PyTorch, MLflow & Deployment", "price": "$29–$120"},
            {"provider": "AWS / GCP Training", "offering": "SageMaker & Vertex AI Specialty Prep", "price": "$300 Exam"},
        ],
        "what_they_cover": "Classic tabular/vision training, model registries, and cloud-vendor-locked pipelines.",
        "white_space_gap": "Fine-tuning & serving small open-weight models (vLLM/LoRA) for private enterprise ERP data.",
        "tayana_edge": "Enterprise Private-Model Fine-Tuning, vLLM Serving & Cost-Optimized Inference Labs.",
    },
    "AI Engineering": {
        "track_group": "Core Track",
        "saturation": "Medium",
        "price_band": "$49/mo / $1,500–$2,800 Cohort",
        "competitors": [
            {"provider": "DeepLearning.AI", "offering": "MCP, RAG & Agentic Design Patterns", "price": "$49/mo"},
            {"provider": "Maven Cohorts", "offering": "AI Engineering for Software Engineers", "price": "$1,500–$3,000"},
            {"provider": "Anthropic / OpenAI Docs", "offering": "Prompting & Tool Use Cookbooks", "price": "Free"},
        ],
        "what_they_cover": "Generic RAG chatbots, prompt engineering, and consumer-app prototypes.",
        "white_space_gap": "Cross-model MCP architecture (Claude/Gemini/OpenAI), structured eval harnesses, and enterprise guardrails.",
        "tayana_edge": "Production AI Engineering with MCP + Evals + Enterprise Security Governance.",
    },
    "Full Stack Foundation": {
        "track_group": "Core Track",
        "saturation": "High",
        "price_band": "$20–$99 Self-Paced / $1,200 Bootcamp",
        "competitors": [
            {"provider": "Udemy / Frontend Masters", "offering": "Next.js, React, TypeScript & Postgres", "price": "$25–$39/mo"},
            {"provider": "Scrimba / Codecademy", "offering": "Full-Stack Career Paths", "price": "$35/mo"},
            {"provider": "Supabase Docs / YouTube", "offering": "Next.js + Supabase Starter Builds", "price": "Free"},
        ],
        "what_they_cover": "Standard SaaS CRUD apps, auth boilerplate, and UI cloning.",
        "white_space_gap": "Agentic UIs (streaming tool calls, human-in-the-loop approval UX, Supabase RLS for multi-tenant AI).",
        "tayana_edge": "Full Stack AI App Engineering: Next.js + TypeScript + Supabase + Agent Control Planes.",
    },
    "SAP": {
        "track_group": "ERP Ecosystem",
        "saturation": "Low",
        "price_band": "$1,200–$3,500 Enterprise / SAP Learning Hub",
        "competitors": [
            {"provider": "SAP Learning", "offering": "SAP Joule & SAP BTP AI Core Fundamentals", "price": "$1,400+/yr Hub"},
            {"provider": "openSAP / YouTube", "offering": "Overview Webinars on Business AI", "price": "Free (High-level)"},
            {"provider": "ERP Consultancies", "offering": "Traditional S/4HANA & ABAP Bootcamps", "price": "$2,000–$4,000"},
        ],
        "what_they_cover": "Slideware overviews of SAP Business AI and legacy BTP/CAP tutorials.",
        "white_space_gap": "Hands-on Joule Studio + FastMCP + OData tool binding and multi-agent S/4HANA orchestration.",
        "tayana_edge": "Production SAP Agentic Architecture (Joule + MCP + Pro-Code) backed by live SAP labs.",
    },
    "Microsoft Dynamics": {
        "track_group": "ERP Ecosystem",
        "saturation": "Medium",
        "price_band": "Free Docs / $1,200–$2,400 Partner Bootcamps",
        "competitors": [
            {"provider": "Microsoft Learn", "offering": "Dynamics 365 Copilot & Copilot Studio", "price": "Free"},
            {"provider": "Pluralsight / Udemy", "offering": "Power Platform & Dataverse Basics", "price": "$29–$45/mo"},
            {"provider": "Microsoft Partners", "offering": "D365 Finance & Supply Chain Cert Prep", "price": "$1,800+"},
        ],
        "what_they_cover": "Out-of-the-box Copilot toggles and basic Power Automate flows.",
        "white_space_gap": "Autonomous D365 finance/supply-chain agents combining Copilot Studio + Azure AI + MCP.",
        "tayana_edge": "Low-Code + Pro-Code hybrid D365 agent workflows with Topic 4 enterprise capstone.",
    },
    "Acumatica": {
        "track_group": "ERP Ecosystem",
        "saturation": "Low",
        "price_band": "$1,500–$2,500 Partner Only",
        "competitors": [
            {"provider": "Acumatica Open University", "offering": "Acumatica ERP Implementation & Customization", "price": "Partner / Free"},
            {"provider": "VAR Partner Webinars", "offering": "AI & AP Automation Add-on Demos", "price": "Vendor Demos"},
        ],
        "what_they_cover": "Classic Acumatica customization, GI/reports, and static REST integration.",
        "white_space_gap": "Virtually zero hands-on agentic AI or MCP integration training exists in the market.",
        "tayana_edge": "First-mover Blue Ocean Acumatica Agentic AI curriculum for VARs & consultants.",
    },
    "Oracle": {
        "track_group": "ERP Ecosystem",
        "saturation": "Low",
        "price_band": "$2,000–$4,500 Oracle University",
        "competitors": [
            {"provider": "Oracle University", "offering": "OCI Generative AI & Fusion AI Agents", "price": "$245–$4,000"},
            {"provider": "Udemy", "offering": "Oracle Fusion Cloud Functional/Technical", "price": "$49–$129"},
        ],
        "what_they_cover": "OCI LLM APIs and static Oracle Fusion functional setup.",
        "white_space_gap": "Practical multi-step Fusion ERP agent orchestration, guardrails, and external MCP bridges.",
        "tayana_edge": "Applied Oracle Fusion + OCI Agentic Workflows without enterprise-bloat pricing.",
    },
    "Sage": {
        "track_group": "ERP Ecosystem",
        "saturation": "Low",
        "price_band": "$800–$2,000 Partner Training",
        "competitors": [
            {"provider": "Sage University", "offering": "Sage Intacct & Sage X3 Core Certification", "price": "$500–$2,000"},
            {"provider": "Accounting Tech Webinars", "offering": "Sage Copilot Finance Automation Overviews", "price": "Free"},
        ],
        "what_they_cover": "Standard GL/AP/AR configuration and basic Sage Copilot previews.",
        "white_space_gap": "No practical training on building custom audit-ready finance agents over Sage APIs.",
        "tayana_edge": "Blue Ocean Sage Finance Agentic Automation + Audit/Governance Capstone.",
    },
    "SYSPRO": {
        "track_group": "ERP Ecosystem",
        "saturation": "Low",
        "price_band": "$1,200–$2,500 Partner Only",
        "competitors": [
            {"provider": "SYSPRO Learning Channel", "offering": "SYSPRO ERP & Manufacturing Modules", "price": "Partner Portal"},
            {"provider": "Boutique Consultants", "offering": "Custom SYSPRO e.net Integration", "price": "Custom"},
        ],
        "what_they_cover": "Legacy manufacturing ERP workflows and static e.net business objects.",
        "white_space_gap": "Zero public courses on AI agents for shop-floor scheduling, BOMs, or supply-chain exceptions.",
        "tayana_edge": "First-mover SYSPRO Manufacturing Agentic AI & MCP Integration Track.",
    },
    "NetSuite": {
        "track_group": "ERP Ecosystem",
        "saturation": "Low",
        "price_band": "$1,500–$3,500 NetSuite LCS",
        "competitors": [
            {"provider": "Oracle NetSuite LCS", "offering": "SuiteScript & NetSuite Administrator", "price": "$2,000+/yr"},
            {"provider": "Udemy / SuiteRep", "offering": "SuiteScript 2.1 & RESTlet Basics", "price": "$49–$299"},
        ],
        "what_they_cover": "SuiteScript scripting, saved searches, and traditional integrations.",
        "white_space_gap": "Connecting NetSuite RESTlets/SuiteQL to autonomous MCP/LangGraph finance agents.",
        "tayana_edge": "NetSuite + MCP/Pro-Code Agent Engineering for Mid-Market Finance & Ops.",
    },
    "ServiceNow": {
        "track_group": "ERP Ecosystem",
        "saturation": "Medium",
        "price_band": "$300–$2,400 Now Learning",
        "competitors": [
            {"provider": "ServiceNow Now Learning", "offering": "Now Assist & AI Agent Orchestrator", "price": "$300–$2,000"},
            {"provider": "Udemy", "offering": "ServiceNow CSA / CAD & Flow Designer", "price": "$29–$99"},
        ],
        "what_they_cover": "Platform-native Now Assist configuration and ITSM/CSM ticket routing.",
        "white_space_gap": "Cross-system agent orchestration (ServiceNow ↔ SAP/Jira/MCP) and custom evaluation.",
        "tayana_edge": "Enterprise ServiceNow + External MCP Multi-Agent Workflows.",
    },
    "Salesforce": {
        "track_group": "ERP Ecosystem",
        "saturation": "Medium",
        "price_band": "Free Trailhead / $1,500–$3,000 Bootcamps",
        "competitors": [
            {"provider": "Salesforce Trailhead", "offering": "Agentforce Specialist & Prompt Builder", "price": "Free / $200 Cert"},
            {"provider": "Udemy / Focus on Force", "offering": "Agentforce & Apex AI Prep", "price": "$25–$79"},
            {"provider": "SI Partner Academies", "offering": "Enterprise Agentforce Rollout", "price": "$2,500+"},
        ],
        "what_they_cover": "Trailhead badges, Data Cloud basics, and standard Agentforce actions.",
        "white_space_gap": "Pro-code MCP tool integration, external ERP sync, and production hallucination testing.",
        "tayana_edge": "Salesforce Agentforce + MCP + Cross-ERP Action Orchestration.",
    },
    "Workday": {
        "track_group": "ERP Ecosystem",
        "saturation": "Low",
        "price_band": "$2,500–$5,000 Workday Partner Only",
        "competitors": [
            {"provider": "Workday Education", "offering": "Workday Extend & Illuminate AI Overview", "price": "Partner / $3,000+"},
            {"provider": "Udemy", "offering": "Workday HCM / Integration Concepts", "price": "$39–$99"},
        ],
        "what_they_cover": "Closed-ecosystem HCM/Fin configuration and vendor marketing overviews.",
        "white_space_gap": "Open, practical training on Workday APIs + agentic HR/finance workflows with privacy guardrails.",
        "tayana_edge": "Blue Ocean Workday Agentic Integration & Compliance-First Capstone.",
    },
}


def build_competitor_intel(
    ecosystems: List[Dict[str, Any]],
    deltas: List[Dict[str, Any]],
) -> Dict[str, Any]:
    """Combine structured competitor benchmarks with live course/cert signals from market deltas."""
    live_launch_feed: List[Dict[str, Any]] = []
    by_eco_live: Dict[str, List[Dict[str, Any]]] = {}

    for d in deltas:
        txt = f"{d.get('title', '')} {d.get('summary', '')}".lower()
        if any(kw in txt for kw in COMPETITOR_SIGNALS_KW):
            entry = {
                "item_id": d.get("item_id", ""),
                "ecosystem": d.get("ecosystem_name", ""),
                "title": d.get("title", ""),
                "url": d.get("url", ""),
                "source_name": d.get("source_name", ""),
                "published_at": d.get("published_at", ""),
                "impact": d.get("impact", "Medium"),
            }
            by_eco_live.setdefault(entry["ecosystem"], []).append(entry)
            live_launch_feed.append(entry)

    rows: List[Dict[str, Any]] = []
    for eco in ecosystems:
        ename = eco["name"]
        bench = COMPETITOR_BENCHMARKS.get(ename, {})
        live_hits = by_eco_live.get(ename, [])
        rows.append({
            "ecosystem": ename,
            "roadmap_stage": eco.get("roadmap_stage", ""),
            "track_group": bench.get("track_group", "Core Track" if "Core Track" in eco.get("roadmap_stage", "") else "ERP Ecosystem"),
            "saturation": bench.get("saturation", "Medium"),
            "price_band": bench.get("price_band", "Custom"),
            "competitors": bench.get("competitors", []),
            "what_they_cover": bench.get("what_they_cover", ""),
            "white_space_gap": bench.get("white_space_gap", ""),
            "tayana_edge": bench.get("tayana_edge", ""),
            "live_signals_count": len(live_hits),
            "live_signals": live_hits[:3],
        })

    blue_ocean = sum(1 for r in rows if r["saturation"] == "Low")
    growing = sum(1 for r in rows if r["saturation"] == "Medium")
    crowded = sum(1 for r in rows if r["saturation"] == "High")

    return {
        "summary": {
            "total_tracks": len(rows),
            "blue_ocean_count": blue_ocean,
            "growing_count": growing,
            "crowded_count": crowded,
            "live_signals_count": len(live_launch_feed),
        },
        "rows": rows,
        "live_launch_feed": live_launch_feed[:15],
    }
