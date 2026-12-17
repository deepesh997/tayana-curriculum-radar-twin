# Tayana Academy — Market & Curriculum Radar Twin

Automated Digital Twin for monitoring **13 Enterprise ERP & AI Tracks** (SAP, Microsoft Dynamics, Acumatica, Oracle, Sage, SYSPRO, NetSuite, ServiceNow, Salesforce, Workday, Foundation Models & MCP, Low-Code & Voice AI, Pro-Code Agent Frameworks).

## Features
- **Executive Overview:** 2026–2027 ERP & AI Course Readiness Scorecard with interactive drill-down.
- **Daily Lifecycle:** Tracks **What is New**, **To Be Retired**, and **Modern Replacement**.
- **Trending Courses:** Auto-synthesized course proposals with **8-Lesson Spec** generation and **Lesson 4** First Champion milestone tracking.
- **Schedule & Activity Log:** Automated daily 08:00 IST scan + execution audit log.

## Run Locally
```bash
pip install -r requirements.txt
python -m radar_twin.dashboard_server --host 127.0.0.1 --port 8765
```

## Deploy on Render / Koyeb (Free Tier)
- **Build Command:** `pip install -r requirements.txt`
- **Start Command:** `python -m radar_twin.dashboard_server --host 0.0.0.0 --port $PORT`
