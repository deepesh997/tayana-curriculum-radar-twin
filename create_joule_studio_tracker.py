import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side

def build_joule_studio_tracker():
    wb = openpyxl.Workbook()
    
    # -------------------------------------------------------------
    # Styles definition
    # -------------------------------------------------------------
    font_family = "Segoe UI"
    
    # Colors - Track 2: Agentic AI Engineering Theme (Deep Indigo & Navy)
    c_banner_bg = "0F172A"      # Deep Navy / Slate
    c_banner_sub_bg = "0F172A"  # Deep Navy
    c_header_bg = "1E1B4B"      # Deep Indigo Header
    c_zebra_bg = "F8FAFC"       # Light ice slate
    c_white = "FFFFFF"
    c_border = "CBD5E1"         # Slate border
    
    # Status Colors
    c_badge_complete_bg = "DCFCE7"    # Soft green
    c_badge_complete_fg = "166534"    # Dark green
    c_badge_standard_bg = "DBEAFE"    # Soft blue
    c_badge_standard_fg = "1E40AF"    # Dark blue
    c_badge_lms_bg = "EDE9FE"         # Soft purple
    c_badge_lms_fg = "5B21B6"         # Dark purple
    
    # Borders
    thin_border_side = Side(border_style="thin", color=c_border)
    cell_border = Border(left=thin_border_side, right=thin_border_side, top=thin_border_side, bottom=thin_border_side)
    
    # -------------------------------------------------------------
    # Sheet 1: Joule_Studio_Curriculum_Tracker
    # -------------------------------------------------------------
    ws1 = wb.active
    ws1.title = "Joule_Studio_Curriculum_Tracker"
    ws1.views.sheetView[0].showGridLines = True
    
    # Row 1: Course Title Banner
    ws1.merge_cells("A1:O1")
    title_cell = ws1["A1"]
    title_cell.value = "SAP JOULE STUDIO AGENTIC AI MASTERCLASS — ENTERPRISE CURRICULUM TRACKER"
    title_cell.font = Font(name=font_family, size=15, bold=True, color="FFFFFF")
    title_cell.fill = PatternFill(start_color=c_banner_bg, end_color=c_banner_bg, fill_type="solid")
    title_cell.alignment = Alignment(horizontal="center", vertical="center")
    ws1.row_dimensions[1].height = 36
    
    # Row 2: Subtitle Banner
    ws1.merge_cells("A2:O2")
    sub_cell = ws1["A2"]
    sub_cell.value = "Track 2 of 2: Full-Lifecycle Agentic AI Engineering | Intent-Based Development, FastMCP, SAP S/4HANA Cloud, AI Core & GitOps"
    sub_cell.font = Font(name=font_family, size=10, bold=False, color="E2E8F0")
    sub_cell.fill = PatternFill(start_color=c_banner_sub_bg, end_color=c_banner_sub_bg, fill_type="solid")
    sub_cell.alignment = Alignment(horizontal="center", vertical="center")
    ws1.row_dimensions[2].height = 24
    
    # Row 3: Headers
    headers = [
        "#",
        "Course",
        "Department / Role",
        "Topic",
        "Topic Description",
        "Lesson",
        "Description",
        "Est. Time (min)",
        "Material Type",
        "Source File",
        "NotebookLM Prompt",
        "Asset Generated",
        "File Renamed",
        "Uploaded to LMS",
        "Notes"
    ]
    
    ws1.row_dimensions[3].height = 32
    for col_idx, header in enumerate(headers, 1):
        c = ws1.cell(row=3, column=col_idx)
        c.value = header
        c.font = Font(name=font_family, size=10, bold=True, color="FFFFFF")
        c.fill = PatternFill(start_color=c_header_bg, end_color=c_header_bg, fill_type="solid")
        c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        c.border = cell_border
        
    # Module Rows Data (Modules 1 to 8 of Track 2)
    modules_data = [
        # Module 1
        (
            1,
            "SAP Joule Studio Masterclass: Agentic AI Engineering",
            "Enterprise AI Architecture / Cloud Solutions / SAP BTP CoE",
            "Topic 1: Foundations of SAP Joule Studio, Agentic AI & Intent-Based Development",
            "Architectural foundations of SAP Joule Studio and Intent-Based Development (IBD). Contrasting deterministic conversational chatbots with autonomous agentic AI, studio anatomy (Develop vs. Manage modes), the 5-phase lifecycle, and invoking deployed agents in Joule Work via @agent-name.",
            "Lesson 1: Studio Anatomy, Develop vs. Manage Modes, 5-Phase IBD Lifecycle & @feedback-classifier-agent",
            "Deconstruct the agentic paradigm shift, explore the dual-mode studio layout (Develop mode agentic authoring vs. Manage mode enterprise governance), master the 5-phase Intent-Based Development lifecycle, trace the @feedback-classifier-agent reference implementation, and audit 10-step execution telemetry in Response Details.",
            50,
            "Architectural Guide (.md) & Hands-on Lab",
            "Module 1 - Foundations of SAP Joule Studio Agentic AI and Intent-Based Development.md",
            "Explain the fundamental paradigm shift from conversational chatbots to autonomous agentic AI in SAP Joule Studio. Contrast Develop mode with Manage mode, detail the 5-phase Intent-Based Development (IBD) lifecycle, and walk through the @feedback-classifier-agent reference architecture showing how Joule Work routes user intents to specialized enterprise agents.",
            "Complete",
            "Standardized",
            "Ready for LMS",
            "Directly aligned with SAP TechEd 2026 AD161 reference architecture. References teched2026-AD161 repository. Covers 10-step Response Details execution telemetry, LangGraph state engine, and Joule Work @agent routing. Includes 10 embedded Base64 screenshots."
        ),
        # Module 2
        (
            2,
            "SAP Joule Studio Masterclass: Agentic AI Engineering",
            "Functional Consulting / Business Process Governance / AI Requirements Engineering",
            "Topic 2: Conversational Solution Elicitation (intent.md & prd.md)",
            "Interactive problem discovery, automated SAP Reference Architecture mapping, and requirements engineering in SAP Joule Studio. Eliciting business context through natural language, avoiding naive Quick Create templates, and synthesizing formal intent.md and prd.md specifications.",
            "Lesson 2: 7-Stage Clarifying Dialogue, Lead-to-Cash Alignment, 92% Intent Fit & PRD Formalization",
            "Execute the 7-stage conversational elicitation interview with Joule Studio. Map business challenges against the SAP Reference Business Architecture (Lead to Cash / S/4HANA Product Master), achieve 92% Intent Fit validation, discover backend OData APIs, and formalize intent.md and prd.md specifications.",
            60,
            "Elicitation Guide (.md) & Hands-on Lab",
            "Module 2 - Conversational Solution Elicitation From Business Need to intent.md and prd.md.md",
            "Walk through the conversational solution elicitation process in SAP Joule Studio. Contrast the 7-stage clarifying dialogue against naive Quick Create wizards, explain how Joule Studio calculates a 92% Intent Fit with the SAP Reference Business Architecture (Lead to Cash), and analyze how informal business ideas transform into rigorous intent.md and prd.md specifications.",
            "Complete",
            "Standardized",
            "Ready for LMS",
            "Covers the 7-stage elicitation interview pipeline, avoiding generic template pitfalls, mapping S/4HANA OData service catalogs, and validating 92% Intent Fit. Includes 10 embedded Base64 screenshots."
        ),
        # Module 3
        (
            3,
            "SAP Joule Studio Masterclass: Agentic AI Engineering",
            "Agentic AI Engineering / SAP BTP Developers / Python Core Architects",
            "Topic 3: Specification Engineering & Automated Solution Build",
            "Architectural design, S/4HANA tool bindings, pro-code Python generation, and automated solution synthesis in SAP Joule Studio via specification.md execution.",
            "Lesson 3: specification.md Checklist, \"execute specification\", LangGraph State Graph & 251 Auto-Generated Tools",
            "Deconstruct the 7-phase build checklist in specification.md. Issue the conversational instruction 'execute specification/specification.md', trigger autonomous code generation across LangGraph state graphs, configure Claude 3.5 Sonnet hyperparameters with circuit breakers, and synthesize 251 auto-generated tools from S/4HANA OData schemas.",
            60,
            "Build Engineering Guide (.md) & Hands-on Lab",
            "Module 3 - Specification Engineering and Automated Solution Build.md",
            "Deconstruct the specification engineering and automated solution build process in SAP Joule Studio. Detail how issuing the command 'execute specification/specification.md' directs the studio to generate LangGraph state graphs, configure LLM hyperparameters and circuit breakers, and automatically synthesize 251 Python tools from S/4HANA OData service definitions.",
            "Complete",
            "Standardized",
            "Ready for LMS",
            "Details the 7-phase specification.md build checklist, pro-code Python agent synthesis, LangGraph state machine configuration, and binding 251 FastMCP tools. Includes 10 embedded Base64 screenshots."
        ),
        # Module 4
        (
            4,
            "SAP Joule Studio Masterclass: Agentic AI Engineering",
            "Integration Architecture / S/4HANA Core Developers / API Specialists",
            "Topic 4: MCP Server Integration with SAP S/4HANA Cloud",
            "Bridging enterprise ERP systems to agentic reasoning via Model Context Protocol (MCP). Deconstructing OData-to-FastMCP translation mechanics, dual MCP server microservices, query optimization, and secure BTP Destination Service routing.",
            "Lesson 4: OData-to-FastMCP Protocol Translation, Dual Microservices (api_product_srv & clfn) & BTP Destinations",
            "Analyze why REST/OData protocols require MCP translation for LLM tool selection. Deconstruct dual FastMCP server architectures (api_product_srv for base products and sap-s4-clfn-product-srv for classifications), optimize JSON-RPC schemas ($select, $filter, pagination), and bind secure BTP destinations.",
            60,
            "Integration Architecture Guide (.md) & Hands-on Lab",
            "Module 4 - MCP Server Integration with SAP S4HANA Cloud.md",
            "Explain the architectural mechanics of bridging SAP S/4HANA Cloud OData APIs to Joule Studio agents via the Model Context Protocol (MCP). Compare REST/OData against FastMCP tool definitions, analyze the dual-server microservice pattern (base products vs classification attributes), and explain how BTP Destination Service guarantees zero-trust ERP connectivity.",
            "Complete",
            "Standardized",
            "Ready for LMS",
            "Details OData v2/v4 to FastMCP translation, list_A_Product tool schemas, dual microservice deployment, and latency optimization techniques. Includes 10 embedded Base64 screenshots."
        ),
        # Module 5
        (
            5,
            "SAP Joule Studio Masterclass: Agentic AI Engineering",
            "AI Quality Assurance / Cyber Security / Compliance & Validation Leads",
            "Topic 5: Sandboxed Testing, Unit Verification & Adversarial Defense",
            "Rigorous pre-deployment agent verification in SAP Joule Studio. Automated test harnesses, offline mock data simulation, adversarial prompt-injection defense, and execution trace inspection.",
            "Lesson 5: 127-Test Automated Verification Harness, Mock Simulation (mcp-mock.json) & Adversarial Attack Neutralization",
            "Execute the 127-test automated verification harness in sandboxed Develop mode. Simulate offline S/4HANA responses via mcp-mock.json, validate sub-millisecond adversarial prompt-injection defense, inspect OpenTelemetry trace trees, and verify out-of-scope intent redirection.",
            55,
            "Quality Assurance & Security Guide (.md) & Hands-on Lab",
            "Module 5 - Sandboxed Testing Automated Unit Verification and Agent Preview.md",
            "Analyze the enterprise verification methodology for SAP Joule Studio agents. Detail the execution of the 127-test automated verification harness, explain how offline mocking via mcp-mock.json isolates agents during development, and describe how sub-millisecond security guardrails neutralize adversarial prompt injection attacks targeting S/4HANA databases.",
            "Complete",
            "Standardized",
            "Ready for LMS",
            "Focuses on the 127-test automated suite, sub-millisecond security filters, offline mock data verification, and OpenTelemetry trace trees. Includes 10 embedded Base64 screenshots."
        ),
        # Module 6
        (
            6,
            "SAP Joule Studio Masterclass: Agentic AI Engineering",
            "DevOps / Cloud Platform Operations / Identity & Access Management (IAM)",
            "Topic 6: Deployment Lifecycle Management & Joule Work Invocation (@agent-name)",
            "Containerized deployment to SAP AI Core, enterprise access control, and cross-platform runtime invocation. Autonomous conversational deployment, role collection governance, and routing in Joule Work Desktop via @agent-name.",
            "Lesson 6: Conversational Deployment, SAP AI Core Containerization, CIS Role Collections & @agent-name Routing",
            "Execute conversational deployment ('deploy') in Develop mode. Track container compilation and rollout across SAP AI Core, manage lifecycle states in Manage mode, configure SAP Cloud Identity Services role collections, refresh desktop session tokens, and invoke live custom agents in Joule Work via @product-specialist-agent.",
            60,
            "Deployment & Lifecycle Guide (.md) & Hands-on Lab",
            "Module 6 - Deployment Lifecycle Management and Invoking Agents in Joule Work.md",
            "Walk through the end-to-end deployment and invocation lifecycle of a custom SAP Joule Studio agent. Describe how issuing the 'deploy' command triggers container compilation on SAP AI Core, how SAP Cloud Identity Services binds role collections to enterprise users, and how business analysts invoke the live agent in Joule Work Desktop using @agent-name syntax.",
            "Complete",
            "Standardized",
            "Ready for LMS",
            "Details autonomous conversational deploy, SAP AI Core infrastructure, Cloud Identity Services role assignments, desktop session re-authentication, and @agent invocation. Includes 12 embedded Base64 screenshots."
        ),
        # Module 7
        (
            7,
            "SAP Joule Studio Masterclass: Agentic AI Engineering",
            "Site Reliability Engineering (SRE) / Cloud Operations / FinOps & Governance",
            "Topic 7: Enterprise Observability, Telemetry & Agent Trace Drilldowns",
            "Operational governance and performance observability in SAP Joule Studio Manage mode. Aggregated KPIs, OpenTelemetry distributed tracing, token economics, and backend latency attribution.",
            "Lesson 7: Manage Mode Control Plane, Aggregated KPI Dashboards, OpenTelemetry Trace Waterfalls & Latency Attribution",
            "Navigate the Manage mode operations control plane. Monitor aggregated agent KPIs (94.2% success rate, latency P50/P90/P99 percentiles, token usage economics), execute live interactive testing via 'Try Now', and drill down into OpenTelemetry trace waterfalls to isolate S/4HANA OData latency bottlenecks.",
            60,
            "Observability & Operations Guide (.md) & Hands-on Lab",
            "Module 7 - Enterprise Observability Telemetry and Agent Trace Drilldowns.md",
            "Examine enterprise observability and distributed tracing for SAP Joule Studio agents. Detail the metrics tracked in Manage mode (success rates, P90/P99 latency, token consumption), walk through an OpenTelemetry trace waterfall drilldown, and explain how SREs isolate latency between LLM reasoning, FastMCP middleware, and backend S/4HANA OData queries.",
            "Complete",
            "Standardized",
            "Ready for LMS",
            "Details Manage mode operations control plane, aggregated agent health metrics, OpenTelemetry span hierarchy, and latency troubleshooting. Includes 11 embedded Base64 screenshots."
        ),
        # Module 8
        (
            8,
            "SAP Joule Studio Masterclass: Agentic AI Engineering",
            "Enterprise GitOps / Platform Engineering / Lead AI Architects",
            "Topic 8: Enterprise GitOps, CI/CD Pipelines & Production Promotion (Track 2 Capstone)",
            "Capstone project establishing enterprise-grade CI/CD and GitOps promotion for SAP Joule Studio agents. Git serialization, RFC 8628 OAuth 2.0 Device Authorization flow, GitHub Actions automation, and multi-tenant release management.",
            "Lesson 8: Git Serialization, RFC 8628 Device Flow, GitHub Actions Deployment & Multi-Environment Promotion",
            "Connect Joule Studio to enterprise GitHub using RFC 8628 Device Authorization. Serialize conversational intent, PRDs, specifications, and FastMCP schemas into Git repositories, automate regression testing and container deployment via GitHub Actions ('Deploy to Joule Studio'), and promote agents across Dev, Test, and Prod tenants.",
            75,
            "Capstone Project Guide (.md) & CI/CD Pipeline Blueprint",
            "Module 8 - Enterprise GitOps CICD Pipelines and Production Promotion.md",
            "Deliver a comprehensive architectural briefing on enterprise GitOps and CI/CD promotion for SAP Joule Studio. Explain how conversational solutions serialize into version-controlled Git repositories via the RFC 8628 Device Authorization flow, how GitHub Actions automate end-to-end verification and SAP AI Core deployment, and how multi-environment branching enforces enterprise compliance.",
            "Complete",
            "Standardized",
            "Ready for LMS",
            "Track 2 Capstone project. Covers RFC 8628 OAuth 2.0 Device Flow, GitHub Actions workflow automation, multi-stage branching strategies, and zero-downtime production deployment. Includes 10 embedded Base64 screenshots."
        )
    ]
    
    # Insert Data Rows
    for row_idx, row_data in enumerate(modules_data, 4):
        ws1.row_dimensions[row_idx].height = 95
        is_even = (row_idx % 2 == 0)
        row_bg = c_zebra_bg if is_even else c_white
        
        for col_idx, val in enumerate(row_data, 1):
            cell = ws1.cell(row=row_idx, column=col_idx)
            cell.value = val
            cell.border = cell_border
            
            # Base font
            cell.font = Font(name=font_family, size=9, bold=False, color="0F172A")
            cell.fill = PatternFill(start_color=row_bg, end_color=row_bg, fill_type="solid")
            
            # Alignments & Special Styling
            if col_idx == 1: # #
                cell.alignment = Alignment(horizontal="center", vertical="center")
                cell.font = Font(name=font_family, size=10, bold=True, color="0F172A")
            elif col_idx in [2, 3, 9, 10]: # Course, Dept, Material, Source File
                cell.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True)
            elif col_idx in [4, 6]: # Topic, Lesson
                cell.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True)
                cell.font = Font(name=font_family, size=9, bold=True, color="0F172A")
            elif col_idx in [5, 7, 11, 15]: # Descriptions, Prompts, Notes
                cell.alignment = Alignment(horizontal="left", vertical="top", wrap_text=True)
            elif col_idx == 8: # Est Time
                cell.alignment = Alignment(horizontal="center", vertical="center")
                cell.font = Font(name=font_family, size=10, bold=True, color="0F172A")
            elif col_idx == 12: # Asset Generated
                cell.alignment = Alignment(horizontal="center", vertical="center")
                cell.fill = PatternFill(start_color=c_badge_complete_bg, end_color=c_badge_complete_bg, fill_type="solid")
                cell.font = Font(name=font_family, size=9, bold=True, color=c_badge_complete_fg)
            elif col_idx == 13: # File Renamed
                cell.alignment = Alignment(horizontal="center", vertical="center")
                cell.fill = PatternFill(start_color=c_badge_standard_bg, end_color=c_badge_standard_bg, fill_type="solid")
                cell.font = Font(name=font_family, size=9, bold=True, color=c_badge_standard_fg)
            elif col_idx == 14: # Uploaded to LMS
                cell.alignment = Alignment(horizontal="center", vertical="center")
                cell.fill = PatternFill(start_color=c_badge_lms_bg, end_color=c_badge_lms_bg, fill_type="solid")
                cell.font = Font(name=font_family, size=9, bold=True, color=c_badge_lms_fg)

    # Column Widths
    col_widths = {
        "A": 6.0,   # #
        "B": 24.0,  # Course
        "C": 28.0,  # Department / Role
        "D": 32.0,  # Topic
        "E": 38.0,  # Topic Description
        "F": 34.0,  # Lesson
        "G": 42.0,  # Description
        "H": 15.0,  # Est. Time (min)
        "I": 24.0,  # Material Type
        "J": 34.0,  # Source File
        "K": 48.0,  # NotebookLM Prompt
        "L": 16.0,  # Asset Generated
        "M": 16.0,  # File Renamed
        "N": 16.0,  # Uploaded to LMS
        "O": 48.0   # Notes
    }
    for col_letter, width in col_widths.items():
        ws1.column_dimensions[col_letter].width = width

    # -------------------------------------------------------------
    # Sheet 2: Course_Metrics_&_Governance
    # -------------------------------------------------------------
    ws2 = wb.create_sheet(title="Course_Metrics_&_Governance")
    ws2.views.sheetView[0].showGridLines = True
    
    # Title Banner
    ws2.merge_cells("A1:G1")
    t2 = ws2["A1"]
    t2.value = "SAP JOULE STUDIO MASTERCLASS — EXECUTIVE METRICS & GOVERNANCE DASHBOARD"
    t2.font = Font(name=font_family, size=14, bold=True, color="FFFFFF")
    t2.fill = PatternFill(start_color=c_banner_bg, end_color=c_banner_bg, fill_type="solid")
    t2.alignment = Alignment(horizontal="center", vertical="center")
    ws2.row_dimensions[1].height = 36
    
    # Subtitle
    ws2.merge_cells("A2:G2")
    s2 = ws2["A2"]
    s2.value = "Track 2 of 2: Enterprise Agentic AI Engineering | SAP TechEd AD161 Reference Architecture, FastMCP & GitOps"
    s2.font = Font(name=font_family, size=10, bold=False, color="E2E8F0")
    s2.fill = PatternFill(start_color=c_banner_sub_bg, end_color=c_banner_sub_bg, fill_type="solid")
    s2.alignment = Alignment(horizontal="center", vertical="center")
    ws2.row_dimensions[2].height = 24
    
    # Section Header: KPIs
    ws2.cell(row=4, column=1, value="1. AGENTIC AI CURRICULUM KPI METRICS").font = Font(name=font_family, size=11, bold=True, color="1E293B")
    
    kpis = [
        ("Metric Description", "Value", "Benchmark & Standards"),
        ("Total Modules Authored", "8 Modules", "100% Track 2 Production Engineering Curriculum Completed"),
        ("Total Instructional Duration", "480 Minutes (~8.0 Hours)", "Deep Pro-Code & Low-Code Agentic Engineering Depth"),
        ("Step-by-Step Hands-On Labs", "8 Production Labs", "1 Core Lab per Module + Sub-Exercises (e.g. 127-Test Suite)"),
        ("Knowledge Check Questions", "40 Questions (5 per Module)", "Architectural Multiple Choice with Comprehensive Rationales"),
        ("Embedded Base64 Screenshots", "83 Screenshots", "Direct Studio Visual Telemetry (Zero Missing Assets)"),
        ("Reference Implementation", "SAP TechEd 2026 AD161", "teched2026-AD161 Repository & FastMCP Microservices"),
        ("LMS Compliance & Standardization", "100% Verified", "All Files Renamed, Standardized, and Validated")
    ]
    
    for r_idx, (m_desc, m_val, m_std) in enumerate(kpis, 5):
        ws2.row_dimensions[r_idx].height = 24
        is_hdr = (r_idx == 5)
        for c_idx, val in enumerate([m_desc, m_val, m_std], 1):
            cell = ws2.cell(row=r_idx, column=c_idx, value=val)
            cell.border = cell_border
            if is_hdr:
                cell.font = Font(name=font_family, size=10, bold=True, color="FFFFFF")
                cell.fill = PatternFill(start_color=c_header_bg, end_color=c_header_bg, fill_type="solid")
                cell.alignment = Alignment(horizontal="center" if c_idx == 2 else "left", vertical="center")
            else:
                cell.font = Font(name=font_family, size=9, bold=(c_idx == 2), color="0F172A")
                cell.fill = PatternFill(start_color=c_zebra_bg if r_idx % 2 == 0 else c_white, end_color=c_zebra_bg if r_idx % 2 == 0 else c_white, fill_type="solid")
                cell.alignment = Alignment(horizontal="center" if c_idx == 2 else "left", vertical="center")

    # Section Header: Architecture Components & Reference Repositories
    start_vid_row = 15
    ws2.cell(row=start_vid_row, column=1, value="2. SAP AGENTIC AI ARCHITECTURE STACK & REFERENCE REPOSITORIES").font = Font(name=font_family, size=11, bold=True, color="1E293B")
    
    arch_components = [
        ("Layer / Component", "Technology / Framework", "Scope & Functionality", "Enterprise Protocols", "Artifacts Generated", "Security / Boundary"),
        ("Agent Studio", "SAP Build Joule Studio", "Dual-mode authoring (Develop mode vs. Manage mode control plane)", "REST / WebSockets", "intent.md, prd.md, specification.md", "Role-Based Access Control (RBAC)"),
        ("Agent Reasoning", "LangGraph / Python Runtime", "Multi-turn state graphs, goal decomposition & tool selection", "JSON-RPC / Python SDK", "agent.py, state_graph.json", "Circuit Breakers & Max Iteration Bounds"),
        ("Foundation Models", "Claude 3.5 Sonnet / GPT-4o", "LLM reasoning via SAP AI Core Generative AI Hub", "HTTPS / TLS 1.3", "Dynamic Prompt Templates", "Zero Data Retention Agreements"),
        ("Tool Protocol", "Model Context Protocol (MCP)", "OData-to-FastMCP translation layer for S/4HANA Cloud", "FastMCP stdio & SSE", "251 Auto-Generated Tool Schemas", "mcp-mock.json Sandboxed Verification"),
        ("ERP Systems", "SAP S/4HANA Cloud (Product Master)", "OData v2/v4 APIs (A_Product, classification characteristics)", "OData / BTP Destination", "OData Metadata XML ($metadata)", "Principal Propagation & OAuth 2.0"),
        ("Testing Harness", "Pytest / Automated Unit Harness", "127-test automated verification suite & adversarial defense", "Local Virtualenv", "test_report.xml, trace_tree.json", "Sub-millisecond Prompt Injection Neutralization"),
        ("Deployment Target", "SAP AI Core / Cloud Foundry", "Dockerized container compilation, auto-scaling & rollout", "Docker / OCI Registry", "deployment.yaml, container logs", "SAP Cloud Identity Services (CIS) Roles"),
        ("Observability", "OpenTelemetry / Dynatrace", "Distributed tracing waterfalls, P50/P90/P99 latency & token metrics", "OTLP / gRPC", "telemetry_spans.json, KPI dashboard", "Tenant-Level Trace Anonymization"),
        ("GitOps & CI/CD", "GitHub Actions / RFC 8628", "Automated regression testing, multi-tenant promotion to Prod", "OAuth 2.0 Device Flow", "main.yml, deploy_to_joule.yml", "Multi-Environment Branch Protection Rules")
    ]
    
    for r_idx, v_row in enumerate(arch_components, start_vid_row + 1):
        ws2.row_dimensions[r_idx].height = 24
        is_hdr = (r_idx == start_vid_row + 1)
        for c_idx, val in enumerate(v_row, 1):
            cell = ws2.cell(row=r_idx, column=c_idx, value=val)
            cell.border = cell_border
            if is_hdr:
                cell.font = Font(name=font_family, size=10, bold=True, color="FFFFFF")
                cell.fill = PatternFill(start_color=c_header_bg, end_color=c_header_bg, fill_type="solid")
                cell.alignment = Alignment(horizontal="center" if c_idx in [1, 4] else "left", vertical="center")
            else:
                cell.font = Font(name=font_family, size=9, bold=(c_idx == 1), color="0F172A")
                cell.fill = PatternFill(start_color=c_zebra_bg if r_idx % 2 == 0 else c_white, end_color=c_zebra_bg if r_idx % 2 == 0 else c_white, fill_type="solid")
                cell.alignment = Alignment(horizontal="center" if c_idx in [1, 4] else "left", vertical="center")

    # Column widths for Sheet 2
    ws2_widths = {
        "A": 22.0,
        "B": 32.0,
        "C": 44.0,
        "D": 24.0,
        "E": 36.0,
        "F": 34.0
    }
    for col_letter, width in ws2_widths.items():
        ws2.column_dimensions[col_letter].width = width

    # Save destinations
    paths = [
        "SAP_Joule_Studio_Course_Tracker.xlsx",
        r"generated_docs\SAP Joule Studio Course\SAP_Joule_Studio_Course_Tracker.xlsx"
    ]
    
    for p in paths:
        wb.save(p)
        print(f"Saved: {p}")

if __name__ == "__main__":
    build_joule_studio_tracker()

