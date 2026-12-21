# Tayana Academy — Market & Curriculum Radar Twin

Automated Digital Twin for monitoring **16 Tracks** (**6 Core Tracks** — Low-Code, Pro-Code, Python Foundation, ML Engineering, AI Engineering, Full Stack Foundation — plus **10 Enterprise ERP/CRM Ecosystems** — SAP, Microsoft Dynamics, Acumatica, Oracle, Sage, SYSPRO, NetSuite, ServiceNow, Salesforce, Workday).

## Features
- **Executive Overview:** 2026–2027 ERP & AI Course Readiness Scorecard with interactive drill-down.
- **Daily Lifecycle:** Tracks **What is New**, **To Be Retired**, and **Modern Replacement**.
- **Trending Courses:** Auto-synthesized course proposals with **8-Topic Spec** generation and **Topic 4** First Champion milestone tracking.
- **Schedule & Activity Log:** Automated daily 08:00 IST scan + execution audit log.

## Run Locally
```bash
pip install -r requirements.txt
python -m radar_twin.dashboard_server --host 127.0.0.1 --port 8765
```

## Deploy on Render / Koyeb (Free Tier)
- **Build Command:** `pip install -r requirements.txt`
- **Start Command:** `python -m radar_twin.dashboard_server --host 0.0.0.0 --port $PORT`
