"""Market Analyst Intelligence: Competitor Watch & White-Space Matrix across all 16 tracks."""

from __future__ import annotations

from typing import Any, Dict, List

COMPETITOR_SIGNALS_KW = {
    "udemy", "coursera", "deeplearning", "pluralsight", "udacity", "edx",
    "bootcamp", "certification", "certificate", "course", "academy", "training",
    "trailhead", "sap learning", "microsoft learn", "now learning", "workshop",
}

DEMAND_BENCHMARKS: Dict[str, Dict[str, Any]] = {
    "Low-Code": {"hiring_signal": "Very High", "base_demand": 88, "market_maturity": "Production Ready", "top_roles": "n8n Automation Engineer, Copilot Studio Architect, RevOps AI Builder", "rate_band": "$85–$145/hr Consulting"},
    "Pro-Code": {"hiring_signal": "Very High", "base_demand": 92, "market_maturity": "Production Ready", "top_roles": "Agentic AI Engineer, LangGraph / CrewAI Developer, FastMCP Architect", "rate_band": "$140–$210/hr Consulting"},
    "Python Foundation": {"hiring_signal": "Very High", "base_demand": 86, "market_maturity": "Mainstream", "top_roles": "Python Backend Developer, FastAPI Engineer, AI Platform Associate", "rate_band": "$95k–$155k USD"},
    "ML Engineering": {"hiring_signal": "High", "base_demand": 82, "market_maturity": "Mainstream", "top_roles": "MLOps Engineer, Fine-Tuning Specialist, Inference Platform Engineer", "rate_band": "$150k–$220k USD"},
    "AI Engineering": {"hiring_signal": "Very High", "base_demand": 94, "market_maturity": "Production Ready", "top_roles": "AI Systems Engineer, MCP Integration Lead, RAG & Evals Architect", "rate_band": "$160k–$240k USD"},
    "Full Stack Foundation": {"hiring_signal": "High", "base_demand": 84, "market_maturity": "Mainstream", "top_roles": "Full-Stack AI Engineer, Next.js + Supabase Developer", "rate_band": "$115k–$180k USD"},
    "SAP": {"hiring_signal": "Very High", "base_demand": 90, "market_maturity": "Production Ready", "top_roles": "SAP BTP / Joule AI Architect, S/4HANA Agentic Consultant", "rate_band": "$150–$230/hr Enterprise"},
    "Microsoft Dynamics": {"hiring_signal": "High", "base_demand": 85, "market_maturity": "Production Ready", "top_roles": "D365 Copilot Architect, Power Platform + Dataverse AI Lead", "rate_band": "$125–$185/hr Enterprise"},
    "Acumatica": {"hiring_signal": "Growing", "base_demand": 74, "market_maturity": "Production Ready", "top_roles": "Acumatica Integration Developer, ERP Automation Specialist", "rate_band": "$110–$165/hr Partner"},
    "Oracle": {"hiring_signal": "High", "base_demand": 82, "market_maturity": "Production Ready", "top_roles": "Oracle Fusion AI Consultant, OCI GenAI Architect", "rate_band": "$140–$210/hr Enterprise"},
    "Sage": {"hiring_signal": "Growing", "base_demand": 70, "market_maturity": "Early Preview", "top_roles": "Sage Intacct Automation Lead, Finance AI Consultant", "rate_band": "$105–$160/hr Partner"},
    "SYSPRO": {"hiring_signal": "Emerging", "base_demand": 68, "market_maturity": "Early Preview", "top_roles": "SYSPRO Manufacturing Integration Lead, Supply-Chain AI Builder", "rate_band": "$110–$165/hr Partner"},
    "NetSuite": {"hiring_signal": "High", "base_demand": 80, "market_maturity": "Production Ready", "top_roles": "NetSuite SuiteScript + AI Architect, ERP Automation Lead", "rate_band": "$120–$180/hr Mid-Market"},
    "ServiceNow": {"hiring_signal": "Very High", "base_demand": 89, "market_maturity": "Production Ready", "top_roles": "ServiceNow Now Assist Architect, ITSM Agentic Developer", "rate_band": "$140–$205/hr Enterprise"},
    "Salesforce": {"hiring_signal": "Very High", "base_demand": 91, "market_maturity": "Production Ready", "top_roles": "Agentforce Solution Architect, Salesforce AI + MCP Developer", "rate_band": "$140–$215/hr Enterprise"},
    "Workday": {"hiring_signal": "High", "base_demand": 78, "market_maturity": "Early Preview", "top_roles": "Workday Extend + AI Integration Lead, HCM Automation Architect", "rate_band": "$145–$215/hr Enterprise"},
}

PAIN_POINT_PATTERNS: Dict[str, set[str]] = {
    "Auth, SSO & Permissions": {"auth", "oauth", "sso", "rbac", "permission", "token", "credential", "security"},
    "Licensing, Cost & Quotas": {"license", "licensing", "cost", "pricing", "quota", "rate limit", "latency"},
    "Legacy Integration & Schema Drift": {"legacy", "migrate", "migration", "deprecated", "odata", "webhook", "connector", "schema"},
    "Reliability, Evals & Guardrails": {"hallucination", "eval", "guardrail", "error", "retry", "timeout", "debug", "observability", "audit"},
}

TRACK_PAIN_HOOKS: Dict[str, Dict[str, Any]] = {
    "Low-Code": {
        "buyer_pain_points": ["Webhook retries & silent failures in multi-step ERP flows", "Copilot Studio licensing & connector auth bottlenecks"],
        "topic4_lab_hook": "Build an idempotent n8n + webhook ERP approval workflow with dead-letter error recovery & Slack escalation.",
    },
    "Pro-Code": {
        "buyer_pain_points": ["Unbounded agent loops & non-deterministic tool calls in production", "Wiring FastMCP servers safely to legacy enterprise APIs"],
        "topic4_lab_hook": "Build a bounded LangGraph + FastMCP agent with Pydantic tool schemas, retry guardrails & automated eval suite.",
    },
    "Python Foundation": {
        "buyer_pain_points": ["AsyncIO race conditions & blocking I/O in AI API backends", "Broken dependency/schema contracts before deploying agents"],
        "topic4_lab_hook": "Build a typed FastAPI + Pydantic v2 + AsyncIO microservice ready to host MCP tools with pytest coverage.",
    },
    "ML Engineering": {
        "buyer_pain_points": ["High GPU inference cost & latency on enterprise RAG/agent workloads", "Data leakage when fine-tuning on sensitive ERP records"],
        "topic4_lab_hook": "Fine-tune & benchmark a private domain model with vLLM serving, MLflow tracking & PII-redacted evals.",
    },
    "AI Engineering": {
        "buyer_pain_points": ["Prompt brittleness across Claude/OpenAI/Gemini model swaps", "No objective pass/fail evals before shipping agent changes"],
        "topic4_lab_hook": "Build a multi-model MCP client + automated regression eval harness scoring tool accuracy and hallucination rate.",
    },
    "Full Stack Foundation": {
        "buyer_pain_points": ["Streaming long-running agent tool calls cleanly in React/Next.js UI", "Multi-tenant Supabase RLS leaks between enterprise orgs"],
        "topic4_lab_hook": "Build a Next.js + Supabase RLS human-in-the-loop approval console streaming live agent steps.",
    },
    "SAP": {
        "buyer_pain_points": ["SAP BTP / Joule OAuth & principal propagation across S/4HANA", "OData v2/v4 schema drift breaking autonomous agent actions"],
        "topic4_lab_hook": "Build an authenticated FastMCP server over S/4HANA OData with SAP BTP role checks & human approval.",
    },
    "Microsoft Dynamics": {
        "buyer_pain_points": ["Dataverse permission boundaries & Copilot Studio action limits", "Syncing Finance & Supply Chain exceptions without duplicate posts"],
        "topic4_lab_hook": "Build a D365 Copilot Studio + Azure AI agent that triages PO/invoice exceptions with Dataverse RBAC.",
    },
    "Acumatica": {
        "buyer_pain_points": ["REST API session/rate-limit throttling during batch ERP syncs", "Manual AP/order exception handling across VAR customizations"],
        "topic4_lab_hook": "Build a rate-limited Acumatica REST + MCP agent that reconciles vendor bills with human sign-off.",
    },
    "Oracle": {
        "buyer_pain_points": ["Complex Oracle Fusion REST/SOAP payloads & OCI auth setup", "Auditability of autonomous finance/procurement updates"],
        "topic4_lab_hook": "Build an OCI + Oracle Fusion procurement triage agent with immutable audit logging & approval gates.",
    },
    "Sage": {
        "buyer_pain_points": ["Audit-readiness & SOX compliance fears for GL/AP AI automation", "Fragmented Sage Intacct vs. X3 API integration patterns"],
        "topic4_lab_hook": "Build an audit-ready Sage finance reconciliation agent that outputs explainable variance trails.",
    },
    "SYSPRO": {
        "buyer_pain_points": ["Legacy e.net XML business objects blocking modern AI tooling", "Shop-floor BOM & inventory stockout alerts arriving too late"],
        "topic4_lab_hook": "Wrap SYSPRO e.net into a clean JSON/MCP tool server for real-time BOM & inventory exception agents.",
    },
    "NetSuite": {
        "buyer_pain_points": ["NetSuite RESTlet governance limits & SuiteQL query timeouts", "Manual month-end close & order-to-cash exception chasing"],
        "topic4_lab_hook": "Build a SuiteQL + MCP close-assistant agent that flags unbilled orders and drafts journal adjustments.",
    },
    "ServiceNow": {
        "buyer_pain_points": ["Now Assist siloed inside ITSM without cross-ERP context", "Inconsistent ticket routing & hallucinated KB resolutions"],
        "topic4_lab_hook": "Build a ServiceNow + external MCP triage agent that verifies entitlements in ERP before auto-resolving.",
    },
    "Salesforce": {
        "buyer_pain_points": ["Agentforce prompt/action failures when CRM data is incomplete", "Cross-system quote-to-cash gaps between Salesforce and ERP"],
        "topic4_lab_hook": "Build an Agentforce + MCP tool bridge that validates ERP inventory & pricing live inside opportunity flows.",
    },
    "Workday": {
        "buyer_pain_points": ["Strict HCM/payroll PII privacy & role-scoped data access", "Brittle custom reports & Workday Extend integration handoffs"],
        "topic4_lab_hook": "Build a privacy-scoped Workday Extend + MCP onboarding/approval agent with PII redaction & audit logs.",
    },
}

COMMERCIAL_PACKAGING: Dict[str, Dict[str, str]] = {
    "Low-Code": {"target_buyer": "RevOps, Citizen Builders & Consulting Teams", "recommended_format": "8-Topic Paid Cohort", "recommended_price": "$799 Seat / $6,500 Team"},
    "Pro-Code": {"target_buyer": "AI Engineers & Partner Solution Architects", "recommended_format": "8-Topic Technical Cohort", "recommended_price": "$1,499 Seat / $11,000 Team"},
    "Python Foundation": {"target_buyer": "Junior Devs & Functional Consultants Upskilling", "recommended_format": "Self-Paced + Weekly Lab", "recommended_price": "$499 Seat / $4,500 Team"},
    "ML Engineering": {"target_buyer": "Enterprise Data/ML Teams & Private-AI Leads", "recommended_format": "8-Topic Enterprise Bootcamp", "recommended_price": "$1,799 Seat / $14,000 Team"},
    "AI Engineering": {"target_buyer": "Platform Engineers & Agentic AI Leads", "recommended_format": "8-Topic Flagship Cohort", "recommended_price": "$1,599 Seat / $12,500 Team"},
    "Full Stack Foundation": {"target_buyer": "Web Devs Building Agentic Control Planes", "recommended_format": "8-Topic Applied Cohort", "recommended_price": "$899 Seat / $7,500 Team"},
    "SAP": {"target_buyer": "SAP SIs, BTP Architects & Enterprise L&D", "recommended_format": "Corporate Team Bootcamp", "recommended_price": "$2,400 Seat / $18,000 Team"},
    "Microsoft Dynamics": {"target_buyer": "D365 Partner Practices & Solution Architects", "recommended_format": "8-Topic Partner Cohort", "recommended_price": "$1,800 Seat / $14,000 Team"},
    "Acumatica": {"target_buyer": "Acumatica VARs & Integration Developers", "recommended_format": "First-Mover Partner Cohort", "recommended_price": "$1,500 Seat / $10,500 Team"},
    "Oracle": {"target_buyer": "Oracle Fusion SIs & OCI Technical Leads", "recommended_format": "Corporate Team Bootcamp", "recommended_price": "$2,200 Seat / $16,500 Team"},
    "Sage": {"target_buyer": "Sage Intacct/X3 Partners & Finance Tech Leads", "recommended_format": "90-Min Exec Workshop + Lab", "recommended_price": "$1,200 Seat / $8,500 Team"},
    "SYSPRO": {"target_buyer": "Manufacturing ERP Consultants & VARs", "recommended_format": "Partner Pilot Workshop", "recommended_price": "$1,400 Seat / $9,500 Team"},
    "NetSuite": {"target_buyer": "Mid-Market NetSuite SIs & SuiteScript Devs", "recommended_format": "8-Topic Partner Cohort", "recommended_price": "$1,600 Seat / $12,000 Team"},
    "ServiceNow": {"target_buyer": "ServiceNow Architects & ITSM AI Practices", "recommended_format": "Corporate Team Bootcamp", "recommended_price": "$1,950 Seat / $15,000 Team"},
    "Salesforce": {"target_buyer": "Salesforce SIs & Agentforce Solution Leads", "recommended_format": "8-Topic Enterprise Cohort", "recommended_price": "$1,850 Seat / $14,500 Team"},
    "Workday": {"target_buyer": "Workday Partner Practices & HRIS Architects", "recommended_format": "Exec Briefing + Partner Pilot", "recommended_price": "$2,200 Seat / $16,000 Team"},
}

COMPETITOR_BENCHMARKS: Dict[str, Dict[str, Any]] = {
    "Low-Code": {
        "track_group": "Core Track",
        "saturation": "Medium",
        "price_band": "$29–$199 Self-Paced / $950 Cohort",
        "competitors": [
            {"provider": "Udemy / YouTube Creators", "offering": "n8n & No-Code AI Automation Workflows", "url": "https://www.udemy.com/courses/search/?q=n8n+ai+automation", "price": "$19–$89"},
            {"provider": "Microsoft Learn", "offering": "Copilot Studio & Power Automate Paths", "url": "https://learn.microsoft.com/en-us/microsoft-copilot-studio/", "price": "Free / Docs"},
            {"provider": "n8n Academy", "offering": "n8n Level 1 & Level 2 Workflow Certs", "url": "https://docs.n8n.io/courses/", "price": "Free"},
            {"provider": "Make Academy", "offering": "Make Foundation, Scenarios & AI Automation", "url": "https://academy.make.com/", "price": "Free"},
            {"provider": "Zapier Learn", "offering": "AI Automation & Workflow Orchestration", "url": "https://learn.zapier.com/", "price": "Free"},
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
            {"provider": "DeepLearning.AI", "offering": "AI Agents in LangGraph / Multi-Agent CrewAI", "url": "https://www.deeplearning.ai/short-courses/ai-agents-in-langgraph/", "price": "$49/mo"},
            {"provider": "LangChain Academy", "offering": "Introduction to LangGraph & LangSmith", "url": "https://academy.langchain.com/", "price": "Free"},
            {"provider": "Udemy", "offering": "Agentic AI Engineering Bootcamps", "url": "https://www.udemy.com/courses/search/?q=agentic+ai+langgraph", "price": "$24–$99"},
            {"provider": "Coursera", "offering": "Multi-AI Agent Systems with CrewAI", "url": "https://www.coursera.org/search?query=multi+agent+systems", "price": "$49/mo"},
            {"provider": "Anthropic Academy / MCP Docs", "offering": "Model Context Protocol & Agent SDK Guides", "url": "https://modelcontextprotocol.io/introduction", "price": "Free"},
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
            {"provider": "Coursera / University of Michigan", "offering": "Python for Everybody", "url": "https://www.coursera.org/specializations/python", "price": "$49/mo"},
            {"provider": "Udemy", "offering": "100 Days of Code / FastAPI Complete Course", "url": "https://www.udemy.com/course/100-days-of-code/", "price": "$19–$85"},
            {"provider": "Real Python", "offering": "AsyncIO, Pydantic & Testing Tracks", "url": "https://realpython.com/learning-paths/", "price": "$240/yr"},
            {"provider": "FastAPI Official Tutorial", "offering": "FastAPI + Pydantic v2 Interactive Guide", "url": "https://fastapi.tiangolo.com/tutorial/", "price": "Free"},
            {"provider": "DataCamp", "offering": "Python Developer & API Engineering Track", "url": "https://www.datacamp.com/tracks/python-developer", "price": "$25/mo"},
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
            {"provider": "DeepLearning.AI / Coursera", "offering": "Machine Learning Engineering for Production (MLOps)", "url": "https://www.coursera.org/specializations/machine-learning-engineering-for-production-mlops", "price": "$49/mo"},
            {"provider": "Udemy / Made With ML", "offering": "PyTorch, MLflow & Deployment", "url": "https://madewithml.com/", "price": "$29–$120"},
            {"provider": "AWS / GCP Training", "offering": "SageMaker & Vertex AI Specialty Prep", "url": "https://aws.amazon.com/training/learn-about/machine-learning/", "price": "$300 Exam"},
            {"provider": "Hugging Face Learn", "offering": "Fine-Tuning, PEFT & Open-Weight Models", "url": "https://huggingface.co/learn", "price": "Free"},
            {"provider": "Databricks Academy", "offering": "MLflow & Production GenAI Engineering", "url": "https://www.databricks.com/learn/training/catalog", "price": "Free / Paid"},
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
            {"provider": "DeepLearning.AI", "offering": "MCP, RAG & Agentic Design Patterns", "url": "https://www.deeplearning.ai/short-courses/", "price": "$49/mo"},
            {"provider": "Maven Cohorts", "offering": "AI Engineering for Software Engineers", "url": "https://maven.com/search?query=AI+Engineering", "price": "$1,500–$3,000"},
            {"provider": "Anthropic / OpenAI Docs", "offering": "Prompting & Tool Use Cookbooks", "url": "https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/overview", "price": "Free"},
            {"provider": "Coursera", "offering": "Generative AI with LLMs (AWS & DeepLearning.AI)", "url": "https://www.coursera.org/learn/generative-ai-with-llms", "price": "$49/mo"},
            {"provider": "Udemy", "offering": "LLM Engineering, RAG & Evals Bootcamps", "url": "https://www.udemy.com/courses/search/?q=llm+engineering+rag+evals", "price": "$24–$99"},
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
            {"provider": "Udemy / Frontend Masters", "offering": "Next.js, React, TypeScript & Postgres", "url": "https://frontendmasters.com/learn/react/", "price": "$25–$39/mo"},
            {"provider": "Scrimba / Codecademy", "offering": "Full-Stack Career Paths", "url": "https://scrimba.com/fullstack-path-c0fullstack", "price": "$35/mo"},
            {"provider": "Supabase Docs / YouTube", "offering": "Next.js + Supabase Starter Builds", "url": "https://supabase.com/docs/guides/getting-started/quickstarts/nextjs", "price": "Free"},
            {"provider": "Next.js Learn", "offering": "Official App Router & Full-Stack Foundations", "url": "https://nextjs.org/learn", "price": "Free"},
            {"provider": "freeCodeCamp", "offering": "Full-Stack Web Development & APIs Certification", "url": "https://www.freecodecamp.org/learn/", "price": "Free"},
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
            {"provider": "SAP Learning", "offering": "SAP Joule & SAP BTP AI Core Fundamentals", "url": "https://learning.sap.com/courses?query=Joule", "price": "$1,400+/yr Hub"},
            {"provider": "openSAP / YouTube", "offering": "Overview Webinars on Business AI", "url": "https://learning.sap.com/courses?query=business+ai", "price": "Free (High-level)"},
            {"provider": "ERP Consultancies", "offering": "Traditional S/4HANA & ABAP Bootcamps", "url": "https://learning.sap.com/courses?query=S%2F4HANA", "price": "$2,000–$4,000"},
            {"provider": "SAP Discovery Center", "offering": "AI Agent Missions & BTP Reference Architectures", "url": "https://discovery-center.cloud.sap/index.html", "price": "Free"},
            {"provider": "Udemy", "offering": "SAP BTP, Joule & CAP Development Courses", "url": "https://www.udemy.com/courses/search/?q=sap+joule+btp", "price": "$29–$99"},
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
            {"provider": "Microsoft Learn", "offering": "Dynamics 365 Copilot & Copilot Studio", "url": "https://learn.microsoft.com/en-us/training/dynamics365/", "price": "Free"},
            {"provider": "Pluralsight / Udemy", "offering": "Power Platform & Dataverse Basics", "url": "https://www.pluralsight.com/search?q=power%20platform%20dataverse", "price": "$29–$45/mo"},
            {"provider": "Microsoft Partners", "offering": "D365 Finance & Supply Chain Cert Prep", "url": "https://learn.microsoft.com/en-us/credentials/certifications/d365-functional-consultant-finance/", "price": "$1,800+"},
            {"provider": "LinkedIn Learning", "offering": "Dynamics 365 & Power Platform Essential Training", "url": "https://www.linkedin.com/learning/search?keywords=dynamics+365+copilot", "price": "$39/mo"},
            {"provider": "Coursera", "offering": "Microsoft Power Platform & Dynamics Fundamentals", "url": "https://www.coursera.org/search?query=dynamics+365", "price": "$49/mo"},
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
            {"provider": "Acumatica Open University", "offering": "Acumatica ERP Implementation & Customization", "url": "https://openuni.acumatica.com/", "price": "Partner / Free"},
            {"provider": "VAR Partner Webinars", "offering": "AI & AP Automation Add-on Demos", "url": "https://www.acumatica.com/events/", "price": "Vendor Demos"},
            {"provider": "Acumatica Developer Network", "offering": "xRP Platform, REST APIs & Customization Guides", "url": "https://www.acumatica.com/developers/", "price": "Free"},
            {"provider": "Udemy", "offering": "Acumatica Cloud ERP Training & Reporting", "url": "https://www.udemy.com/courses/search/?q=acumatica+erp", "price": "$29–$89"},
            {"provider": "YouTube Partner Channels", "offering": "Acumatica Workflow & Automation Walkthroughs", "url": "https://www.youtube.com/results?search_query=acumatica+ai+automation", "price": "Free"},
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
            {"provider": "Oracle University", "offering": "OCI Generative AI & Fusion AI Agents", "url": "https://education.oracle.com/learning-explorer?q=Generative%20AI", "price": "$245–$4,000"},
            {"provider": "Udemy", "offering": "Oracle Fusion Cloud Functional/Technical", "url": "https://www.udemy.com/courses/search/?q=oracle+fusion+cloud", "price": "$49–$129"},
            {"provider": "Coursera", "offering": "Oracle Cloud Infrastructure & AI Foundations", "url": "https://www.coursera.org/search?query=oracle+cloud+generative+ai", "price": "$49/mo"},
            {"provider": "Oracle LiveLabs", "offering": "Hands-On OCI & Fusion AI Workshops", "url": "https://apexapps.oracle.com/pls/apex/r/dbpm/livelabs/home", "price": "Free"},
            {"provider": "Pluralsight", "offering": "Oracle Cloud & Enterprise ERP Integration", "url": "https://www.pluralsight.com/search?q=oracle%20fusion", "price": "$29–$45/mo"},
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
            {"provider": "Sage University", "offering": "Sage Intacct & Sage X3 Core Certification", "url": "https://sageu.com/", "price": "$500–$2,000"},
            {"provider": "Accounting Tech Webinars", "offering": "Sage Copilot Finance Automation Overviews", "url": "https://www.sage.com/en-us/products/sage-copilot/", "price": "Free"},
            {"provider": "Sage Developer Portal", "offering": "Sage Intacct REST & XML API Documentation", "url": "https://developer.sage.com/", "price": "Free"},
            {"provider": "Udemy", "offering": "Sage Intacct & Sage X3 Accounting Training", "url": "https://www.udemy.com/courses/search/?q=sage+intacct", "price": "$24–$89"},
            {"provider": "LinkedIn Learning", "offering": "Sage Financial Workflows & Reporting", "url": "https://www.linkedin.com/learning/search?keywords=sage+intacct", "price": "$39/mo"},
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
            {"provider": "SYSPRO Learning Channel", "offering": "SYSPRO ERP & Manufacturing Modules", "url": "https://www.syspro.com/services/education/", "price": "Partner Portal"},
            {"provider": "Boutique Consultants", "offering": "Custom SYSPRO e.net Integration", "url": "https://www.syspro.com/", "price": "Custom"},
            {"provider": "SYSPRO Info Zone", "offering": "SYSPRO API, e.net & Release Documentation", "url": "https://infozone.syspro.com/", "price": "Partner Portal"},
            {"provider": "Udemy", "offering": "Manufacturing ERP & Supply Chain Fundamentals", "url": "https://www.udemy.com/courses/search/?q=syspro+erp", "price": "$29–$79"},
            {"provider": "SYSPRO Webinars", "offering": "Manufacturing AI & Digital Factory Sessions", "url": "https://www.syspro.com/resources/", "price": "Free"},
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
            {"provider": "Oracle NetSuite LCS", "offering": "SuiteScript & NetSuite Administrator", "url": "https://education.oracle.com/netsuite", "price": "$2,000+/yr"},
            {"provider": "Udemy / SuiteRep", "offering": "SuiteScript 2.1 & RESTlet Basics", "url": "https://www.udemy.com/courses/search/?q=netsuite+suitescript", "price": "$49–$299"},
            {"provider": "NetSuite Help Center", "offering": "SuiteCloud, SuiteQL & REST Web Services Docs", "url": "https://docs.oracle.com/en/cloud/saas/netsuite/", "price": "Free"},
            {"provider": "LinkedIn Learning", "offering": "NetSuite ERP Administration & Reporting", "url": "https://www.linkedin.com/learning/search?keywords=netsuite", "price": "$39/mo"},
            {"provider": "YouTube NetSuite Creators", "offering": "SuiteScript & NetSuite AI Integration Demos", "url": "https://www.youtube.com/results?search_query=netsuite+ai+suitescript", "price": "Free"},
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
            {"provider": "ServiceNow Now Learning", "offering": "Now Assist & AI Agent Orchestrator", "url": "https://nowlearning.servicenow.com/lxp?id=search&q=Now%20Assist", "price": "$300–$2,000"},
            {"provider": "Udemy", "offering": "ServiceNow CSA / CAD & Flow Designer", "url": "https://www.udemy.com/courses/search/?q=servicenow+now+assist", "price": "$29–$99"},
            {"provider": "ServiceNow Developer Portal", "offering": "REST APIs, IntegrationHub & AI Agent Studio", "url": "https://developer.servicenow.com/", "price": "Free"},
            {"provider": "Coursera", "offering": "ServiceNow Administration & Workflow Automation", "url": "https://www.coursera.org/search?query=servicenow", "price": "$49/mo"},
            {"provider": "Pluralsight", "offering": "ServiceNow Platform & ITSM Automation Paths", "url": "https://www.pluralsight.com/search?q=servicenow", "price": "$29–$45/mo"},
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
            {"provider": "Salesforce Trailhead", "offering": "Agentforce Specialist & Prompt Builder", "url": "https://trailhead.salesforce.com/en/credentials/agentforcespecialist", "price": "Free / $200 Cert"},
            {"provider": "Udemy / Focus on Force", "offering": "Agentforce & Apex AI Prep", "url": "https://focusonforce.com/", "price": "$25–$79"},
            {"provider": "SI Partner Academies", "offering": "Enterprise Agentforce Rollout", "url": "https://trailhead.salesforce.com/content/learn/trails/build-ai-agents-with-agentforce", "price": "$2,500+"},
            {"provider": "Coursera", "offering": "Salesforce Sales & AI CRM Specializations", "url": "https://www.coursera.org/search?query=salesforce+agentforce", "price": "$49/mo"},
            {"provider": "Pluralsight", "offering": "Salesforce Developer & Data Cloud Integration", "url": "https://www.pluralsight.com/search?q=salesforce%20data%20cloud", "price": "$29–$45/mo"},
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
            {"provider": "Workday Education", "offering": "Workday Extend & Illuminate AI Overview", "url": "https://www.workday.com/en-us/customer-experience/education-training.html", "price": "Partner / $3,000+"},
            {"provider": "Udemy", "offering": "Workday HCM / Integration Concepts", "url": "https://www.udemy.com/courses/search/?q=workday+hcm", "price": "$39–$99"},
            {"provider": "Workday Developer Portal", "offering": "Workday Extend, REST APIs & Orchestrate Docs", "url": "https://developer.workday.com/", "price": "Partner / Free"},
            {"provider": "LinkedIn Learning", "offering": "Workday HCM & Analytics Essential Training", "url": "https://www.linkedin.com/learning/search?keywords=workday+hcm", "price": "$39/mo"},
            {"provider": "Coursera", "offering": "HR Tech & Enterprise HCM Cloud Workflows", "url": "https://www.coursera.org/search?query=workday+hcm", "price": "$49/mo"},
        ],
        "what_they_cover": "Closed-ecosystem HCM/Fin configuration and vendor marketing overviews.",
        "white_space_gap": "Open, practical training on Workday APIs + agentic HR/finance workflows with privacy guardrails.",
        "tayana_edge": "Blue Ocean Workday Agentic Integration & Compliance-First Capstone.",
    },
}


def _compute_opportunity(saturation: str, demand_score: int) -> tuple[int, str]:
    adj = 12 if saturation == "Low" else (4 if saturation == "Medium" else -10)
    opp_score = max(35, min(99, demand_score + adj))
    if saturation == "Low":
        quadrant = "Blue Ocean" if demand_score >= 72 else "Niche / Watch"
    elif saturation == "Medium":
        quadrant = "High Growth" if demand_score >= 75 else "Differentiate"
    else:
        quadrant = "Crowded"
    return opp_score, quadrant


def build_competitor_intel(
    ecosystems: List[Dict[str, Any]],
    deltas: List[Dict[str, Any]],
) -> Dict[str, Any]:
    """Combine structured competitor benchmarks, job demand & opportunity scoring with live deltas."""
    live_launch_feed: List[Dict[str, Any]] = []
    by_eco_live: Dict[str, List[Dict[str, Any]]] = {}
    eco_signal_counts: Dict[str, int] = {}
    eco_pain_counts: Dict[str, Dict[str, int]] = {}

    for d in deltas:
        ename = d.get("ecosystem_name", "")
        eco_signal_counts[ename] = eco_signal_counts.get(ename, 0) + 1
        txt = f"{d.get('title', '')} {d.get('summary', '')}".lower()
        for theme, kws in PAIN_POINT_PATTERNS.items():
            if any(k in txt for k in kws):
                bucket = eco_pain_counts.setdefault(ename, {})
                bucket[theme] = bucket.get(theme, 0) + 1
        if any(kw in txt for kw in COMPETITOR_SIGNALS_KW):
            entry = {
                "item_id": d.get("item_id", ""),
                "ecosystem": ename,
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
        dem = DEMAND_BENCHMARKS.get(ename, {})
        live_hits = by_eco_live.get(ename, [])
        sig_count = eco_signal_counts.get(ename, 0)
        base_demand = dem.get("base_demand", 75)
        demand_score = min(99, round(base_demand * 0.78 + min(22, sig_count * 0.6)))
        saturation = bench.get("saturation", "Medium")
        opp_score, opp_quadrant = _compute_opportunity(saturation, demand_score)
        pain_hook = TRACK_PAIN_HOOKS.get(ename, {})
        pkg = COMMERCIAL_PACKAGING.get(ename, {})
        pain_map = eco_pain_counts.get(ename, {})
        top_pain_themes = [k for k, _ in sorted(pain_map.items(), key=lambda kv: kv[1], reverse=True)[:3]]

        rows.append({
            "ecosystem": ename,
            "roadmap_stage": eco.get("roadmap_stage", ""),
            "track_group": bench.get("track_group", "Core Track" if "Core Track" in eco.get("roadmap_stage", "") else "ERP Ecosystem"),
            "saturation": saturation,
            "price_band": bench.get("price_band", "Custom"),
            "competitors": bench.get("competitors", []),
            "what_they_cover": bench.get("what_they_cover", ""),
            "white_space_gap": bench.get("white_space_gap", ""),
            "tayana_edge": bench.get("tayana_edge", ""),
            "hiring_signal": dem.get("hiring_signal", "High"),
            "demand_score": demand_score,
            "market_maturity": dem.get("market_maturity", "Production Ready"),
            "top_roles": dem.get("top_roles", ""),
            "rate_band": dem.get("rate_band", ""),
            "opportunity_score": opp_score,
            "opportunity_quadrant": opp_quadrant,
            "buyer_pain_points": pain_hook.get("buyer_pain_points", []),
            "topic4_lab_hook": pain_hook.get("topic4_lab_hook", ""),
            "pain_signal_count": sum(pain_map.values()),
            "top_pain_themes": top_pain_themes,
            "target_buyer": pkg.get("target_buyer", "Enterprise Consulting & L&D Teams"),
            "recommended_format": pkg.get("recommended_format", "8-Topic Paid Cohort"),
            "recommended_price": pkg.get("recommended_price", "$1,499 Seat / $12,000 Team"),
            "total_market_signals": sig_count,
            "live_signals_count": len(live_hits),
            "live_signals": live_hits[:3],
        })

    blue_ocean = sum(1 for r in rows if r["saturation"] == "Low")
    growing = sum(1 for r in rows if r["saturation"] == "Medium")
    crowded = sum(1 for r in rows if r["saturation"] == "High")
    prod_ready = sum(1 for r in rows if r["market_maturity"] == "Production Ready")
    avg_opp = round(sum(r["opportunity_score"] for r in rows) / max(len(rows), 1))

    return {
        "summary": {
            "total_tracks": len(rows),
            "blue_ocean_count": blue_ocean,
            "growing_count": growing,
            "crowded_count": crowded,
            "production_ready_count": prod_ready,
            "avg_opportunity_score": avg_opp,
            "live_signals_count": len(live_launch_feed),
        },
        "rows": rows,
        "live_launch_feed": live_launch_feed[:15],
    }


def build_costing_stack(
    ecosystems: List[Dict[str, Any]],
    sources_total: int,
    est_hours_saved: float,
    intel_rows: List[Dict[str, Any]],
) -> Dict[str, Any]:
    """Summarize the real tools, models, hosting, and costing behind the Digital Twin."""
    intel_by_eco = {r["ecosystem"]: r for r in intel_rows}
    components = [
        {
            "layer": "Data Collection & Feed Ingestion",
            "tool_or_model": "Python (requests, BeautifulSoup, ElementTree)",
            "usage": f"Polls {sources_total} RSS/Atom feeds, Google News RSS, and GitHub Search API",
            "tier": "Free / Public APIs",
            "monthly_cost_usd": 0,
            "notes": "No paid scraping proxy or paid API key required.",
        },
        {
            "layer": "Diffing, Classification & Opportunity Scoring",
            "tool_or_model": "Deterministic Python Engine (analyzer.py + market_intel.py)",
            "usage": "Token-overlap diffing against .xlsx baselines, lifecycle audit, and opportunity scoring",
            "tier": "Pro-Code (0 LLM tokens)",
            "monthly_cost_usd": 0,
            "notes": "Zero per-token API spend; runs in ~35s per full scan.",
        },
        {
            "layer": "Orchestration & Daily Scheduling",
            "tool_or_model": "n8n Workflow (wYgEWH933bzCHkNR) + Python IST Scheduler + cron-job.org",
            "usage": "Daily 08:00 IST scan trigger, n8n notifications, and Render keep-alive",
            "tier": "Existing / Free Tier",
            "monthly_cost_usd": 0,
            "notes": "Low-Code n8n handles alerts; Python handles deterministic scheduling.",
        },
        {
            "layer": "Database & State Persistence",
            "tool_or_model": "Supabase Postgres (qeqxvyfmanvxymszyfhm) + Local JSON State",
            "usage": "Stores approvals, activity logs, scheduled tasks, and synced market deltas",
            "tier": "Supabase Free Tier",
            "monthly_cost_usd": 0,
            "notes": "Upgrade to Supabase Pro ($25/mo) only if exceeding 500 MB DB.",
        },
        {
            "layer": "Web App Hosting & Auto-Deploy",
            "tool_or_model": "Render Web Service + GitHub (main auto-deploy)",
            "usage": "Serves Control Dashboard, /intel, /course, and .xlsx/.md exports",
            "tier": "Free ($0/mo) / Starter ($7/mo)",
            "monthly_cost_usd": 0,
            "notes": "Free tier sleeps after 15m idle; $7/mo Starter keeps 24/7 always-on without cron wake.",
        },
        {
            "layer": "Optional AI Syllabus / Deep Synthesis Upgrade",
            "tool_or_model": "Claude / OpenAI / Gemini API (Optional)",
            "usage": "On-demand deep lesson-plan drafting or semantic clustering if enabled later",
            "tier": "Pay-as-you-go (Currently Off)",
            "monthly_cost_usd": 0,
            "notes": "Estimated $5–$25/mo if enabled for daily LLM summarization.",
        },
    ]

    track_stack = []
    for eco in ecosystems:
        ename = eco["name"]
        mkt = intel_by_eco.get(ename, {})
        track_stack.append({
            "ecosystem": ename,
            "roadmap_stage": eco.get("roadmap_stage", ""),
            "platforms_tools": ", ".join(eco.get("platforms", [])),
            "twin_tools": "RSS + GitHub API + Python Analyzer",
            "recommended_format": mkt.get("recommended_format", "8-Topic Paid Cohort"),
            "recommended_price": mkt.get("recommended_price", ""),
            "twin_run_cost": "$0 / run",
        })

    current_monthly = sum(c["monthly_cost_usd"] for c in components)
    est_value_saved = round(est_hours_saved * 50)
    return {
        "summary": {
            "current_monthly_usd": current_monthly,
            "always_on_monthly_usd": 7,
            "llm_tokens_used": "0 (Deterministic Python)",
            "research_hours_saved": est_hours_saved,
            "est_monthly_value_usd": est_value_saved,
            "tools_count": len(components),
        },
        "components": components,
        "track_stack": track_stack,
    }


def build_course_blueprint(course: Dict[str, Any], mkt: Dict[str, Any]) -> Dict[str, Any]:
    """Generate a dynamic, variable-length curriculum blueprint tailored to the course, competitors, pain points, and evidence."""
    eco = course.get("ecosystem", "Enterprise AI")
    title = course.get("proposed_title", eco)
    theme = title.split(":", 1)[1].strip() if ":" in title else title
    champ = course.get("assigned_champion") or course.get("suggested_champion") or "First Champion"
    maturity = mkt.get("market_maturity", "Production Ready")
    track_group = mkt.get("track_group", "ERP Ecosystem")
    what_they_cover = mkt.get("what_they_cover", "")
    white_space = mkt.get("white_space_gap", "")
    pain_points = list(mkt.get("buyer_pain_points") or [])
    lab_hook = mkt.get("topic4_lab_hook", "")
    competitors = list(mkt.get("competitors") or [])
    evidence = list(course.get("supporting_items") or [])

    topics: List[Dict[str, Any]] = []

    # 1. Foundations & Competitor Baseline
    comp_names = ", ".join(c.get("provider", "") for c in competitors[:3] if c.get("provider"))
    topics.append({
        "title": f"{eco} Foundations & {theme} Architecture",
        "mins": 45,
        "type": "Concept & Architecture",
        "source_tag": "Core",
        "is_capstone": False,
        "lessons": [
            f"Map where {eco} fits in modern enterprise AI stacks vs. legacy workflows",
            f"Compare market baseline ({comp_names or 'vendor training'}): {what_they_cover or 'core vendor patterns'}",
            f"Identify the differentiation gap: {white_space or 'production readiness & enterprise integration'}",
        ],
    })

    # 2. Environment, Auth & Sandbox Setup
    topics.append({
        "title": f"{eco} Sandbox Setup, APIs & Auth Boundaries",
        "mins": 45,
        "type": "Setup Guide",
        "source_tag": "Core",
        "is_capstone": False,
        "lessons": [
            f"Configure {eco} developer/sandbox tenant, API credentials, and least-privilege scopes",
            "Verify live request/response schemas and connector rate limits",
            "Establish reproducible starter repo and environment configuration (.env)",
        ],
    })

    # 3. White-Space Gap Deep-Dive (only if competitors leave a clear gap)
    if white_space:
        topics.append({
            "title": f"Closing the Market Gap: {white_space.split(',')[0].strip()}",
            "mins": 55,
            "type": "Differentiator Lab",
            "source_tag": "Competitor Gap",
            "is_capstone": False,
            "lessons": [
                f"Why existing offerings stop short: {what_they_cover or 'demo-only coverage'}",
                f"Design blueprint addressing: {white_space}",
                f"Build minimal working pattern beyond standard {eco} tutorials",
            ],
        })

    # 4. First Champion Capstone (always anchored to the concrete lab hook)
    capstone_desc = lab_hook or f"Build and demo an end-to-end {eco} {theme} workflow"
    topics.append({
        "title": f"First Champion Capstone — {champ}",
        "mins": 65,
        "type": "First Champion Capstone",
        "source_tag": "Capstone",
        "is_capstone": True,
        "lessons": [
            capstone_desc,
            "Record live walkthrough, architecture diagram, and failure-path demo",
            "Package starter templates, prompts, and grading rubric for cohort rollout",
        ],
    })

    # 5+. Pain-Point Driven Hands-On Labs (variable count!)
    for idx, pain in enumerate(pain_points, start=1):
        topics.append({
            "title": f"Lab {idx}: Solving {pain}",
            "mins": 50,
            "type": "Hands-On Lab",
            "source_tag": "Pain Point",
            "is_capstone": False,
            "lessons": [
                f"Reproduce the failure mode in sandbox: {pain}",
                "Implement guardrails, retries, validation, or RBAC remediation",
                "Add automated pass/fail regression check proving the fix",
            ],
        })

    # Live Market Evidence Teardown (only when fresh strong signals exist)
    strong_ev = [e for e in evidence if e.get("title")][:2]
    if strong_ev:
        topics.append({
            "title": f"Market Evidence Teardown: {len(strong_ev)} Live {eco} Case{'s' if len(strong_ev) > 1 else ''}",
            "mins": 45,
            "type": "Case Study Lab",
            "source_tag": "Market Evidence",
            "is_capstone": False,
            "lessons": [
                f"Analyze reference implementation: {e['title']}" + (f" ({e['published_at']})" if e.get("published_at") else "")
                for e in strong_ev
            ] + [f"Adapt the strongest architecture pattern into your {eco} team backlog"],
        })

    # Enterprise Governance / Production Deployment (added for ERP or Production Ready tracks)
    if track_group == "ERP Ecosystem" or maturity == "Production Ready":
        topics.append({
            "title": f"{eco} Production Deployment, Security & Observability",
            "mins": 50,
            "type": "Deployment & Ops",
            "source_tag": "Enterprise",
            "is_capstone": False,
            "lessons": [
                "Roll out with role-based governance, audit logs, and human-in-the-loop approvals",
                "Monitor latency, cost/token usage, error rates, and schema drift",
                "Run rollback and incident-response checklist before go-live",
            ],
        })

    # Final Assessment / Applied Project
    topics.append({
        "title": f"End-to-End {eco} Assessment & Architecture Review",
        "mins": 60,
        "type": "Final Assessment",
        "source_tag": "Assessment",
        "is_capstone": False,
        "lessons": [
            f"Present solution architecture and trade-offs for {theme}",
            "Verify evaluation rubric: accuracy, security, reliability, and business ROI",
            "Complete oral/voice or scenario-based competency sign-off",
        ],
    })

    for i, t in enumerate(topics, start=1):
        t["num"] = f"Topic {i}"

    total_mins = sum(t["mins"] for t in topics)
    return {
        "blueprint": topics,
        "total_topics": len(topics),
        "total_mins": total_mins,
    }
