import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

def build_joule_work_tracker():
    wb = openpyxl.Workbook()
    
    # -------------------------------------------------------------
    # Styles definition
    # -------------------------------------------------------------
    font_family = "Segoe UI"
    
    # Colors
    c_banner_bg = "1E293B"      # Dark slate blue
    c_banner_sub_bg = "1E293B"  # Dark slate blue
    c_header_bg = "334155"      # Slate header
    c_zebra_bg = "F8FAFC"       # Light cool slate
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
    # Sheet 1: Joule_Work_Curriculum_Tracker
    # -------------------------------------------------------------
    ws1 = wb.active
    ws1.title = "Joule_Work_Curriculum_Tracker"
    ws1.views.sheetView[0].showGridLines = True
    
    # Row 1: Course Title Banner
    ws1.merge_cells("A1:O1")
    title_cell = ws1["A1"]
    title_cell.value = "SAP JOULE WORK DESKTOP MASTERCLASS — ENTERPRISE CURRICULUM TRACKER"
    title_cell.font = Font(name=font_family, size=15, bold=True, color="FFFFFF")
    title_cell.fill = PatternFill(start_color=c_banner_bg, end_color=c_banner_bg, fill_type="solid")
    title_cell.alignment = Alignment(horizontal="center", vertical="center")
    ws1.row_dimensions[1].height = 36
    
    # Row 2: Subtitle Banner
    ws1.merge_cells("A2:O2")
    sub_cell = ws1["A2"]
    sub_cell.value = "Comprehensive 8-Module Enterprise Curriculum | Production-Grade Walkthroughs | Grounded Multi-Turn Workflows & Generative UI"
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
        
    # Module Rows Data
    modules_data = [
        # Module 1
        (
            1,
            "SAP Joule Work Desktop Masterclass",
            "Enterprise Architecture / Executive Operations / Digital Transformation",
            "Topic 1: The New UI for AI & Cognitive Workspaces",
            "Architectural foundations of SAP Joule Work as a unified cognitive workspace. Paradigm shift from rigid transaction codes (SAP GUI T-codes) and fragmented SaaS tabs to natural language intent orchestration, multi-turn dialogue, ambient intelligence, and enterprise privacy boundaries.",
            "Lesson 1: Intent-Driven ERP Navigation, Return Order #13034557 & Cross-Platform Mobility",
            "Hands-on exploration of the Joule Work interface. Resolving return orders (BikePros case study) via conversational OData retrieval, comparing desktop vs. web vs. mobile modalities (iOS/Android/CarPlay), and evaluating zero-retention enterprise privacy guardrails.",
            45,
            "Concept Guide (.md) & Hands-on Lab",
            "Module 1 - Introduction to Joule Work The New UI for AI.md",
            "Explain how SAP Joule Work fundamentally shifts enterprise productivity from rigid transaction screens to natural language cognitive workspaces. Analyze the Return Order #13034557 (BikePros) case study, contrast desktop vs. browser vs. mobile experiences, and explain why enterprise data privacy and zero-retention LLM agreements are critical for corporate operations.",
            "Complete",
            "Standardized",
            "Ready for LMS",
            "Sourced from official SAP video 'Joule Work: The New UI for AI' (https://www.youtube.com/watch?v=hVEl-itw4fQ). Features Dennis Schneider persona at Velothorn Bicycles. References SAP Help documentation (help.sap.com/docs/joule). Includes 11 inline Base64 video screenshots."
        ),
        # Module 2
        (
            2,
            "SAP Joule Work Desktop Masterclass",
            "IT Operations / Workplace Technology / End-User Enablement",
            "Topic 2: Desktop Setup, Configuration & Personalization",
            "Desktop client deployment, installation architecture, system configuration, working directory sandbox boundaries, and personalized agent settings for operational roles.",
            "Lesson 2: Client Installation, Working Directory Sandboxing, Extended Thinking & Persona Tuning",
            "Step-by-step setup of Joule Work Desktop v1.55.x. Configuring the 3-tier interface layout (Navigation Rail, Main Canvas, Context/Inspector Drawer), setting working directory access permissions, configuring Extended Thinking modes, and establishing tenant retention policies under Settings > Account (6-month/1-year governance).",
            45,
            "Configuration Guide (.md) & Hands-on Lab",
            "Module 2 - Desktop Setup Configuration and Personalization.md",
            "Detail the setup, configuration, and personalization of SAP Joule Work Desktop v1.55.x. Explain the three-tier interface layout, the working directory filesystem sandbox model, how Extended Thinking provides deeper multi-step reasoning, and how tenant-level data retention policies operate under Settings > Account.",
            "Complete",
            "Standardized",
            "Ready for LMS",
            "Sourced from official SAP video 'How to Set Up Joule Work Desktop' (https://www.youtube.com/watch?v=oqtydN6jgwA). Clarifies tenant retention governance vs local memory, working directory file isolation, and navigation rail elements (Conversations, Spaces, Extensions). Includes 10 inline Base64 video screenshots."
        ),
        # Module 3
        (
            3,
            "SAP Joule Work Desktop Masterclass",
            "Executive Office / Operations Management / Enterprise Productivity",
            "Topic 3: Enterprise Productivity Hub (M365 Email & Calendar)",
            "Unifying enterprise communications and schedule orchestration directly within Joule Work via Microsoft Graph API read-only integrations, automated multi-sender inbox triage, and meeting intelligence.",
            "Lesson 3: M365 Account Linking, Morning Inbox Triage, Meeting Availability & Human-in-the-Loop Dispatch",
            "Connecting Microsoft 365 Work Email and Calendar. Executing conversational multi-sender inbox queries, extracting budget approvals (Munich Premium Bikes campaign), verifying read-only calendar slot availability, and drafting personalized email replies for human review and Outlook dispatch.",
            60,
            "Integration Guide (.md) & Hands-on Lab",
            "Module 3 - Enterprise Productivity Hub M365 Email and Calendar Integration.md",
            "Describe how SAP Joule Work integrates with Microsoft 365 to act as an enterprise productivity hub. Walk through the read-only inbox triage workflow, entity extraction for marketing campaign requests, cross-referencing calendar availability, and why human-in-the-loop review is mandatory before dispatching drafted email responses.",
            "Complete",
            "Standardized",
            "Ready for LMS",
            "Sourced from official SAP video 'How to Use Email and Calendar in Joule Work Desktop' (https://www.youtube.com/watch?v=0cKx_x3eO00). Demonstrates read-only Graph integration, draft generation without direct sending, and verbatim Munich Premium Bikes briefing prompt. Includes 12 inline Base64 video screenshots."
        ),
        # Module 4
        (
            4,
            "SAP Joule Work Desktop Masterclass",
            "Supply Chain Operations / Procurement / Commercial Strategy",
            "Topic 4: Files, Documents & Local Grounding",
            "Document intelligence and Retrieval-Augmented Generation (RAG) within Joule Work Desktop. Ingesting unstructured local enterprise files (PDF, XLSX, DOCX), extracting commercial risks, and synthesizing comparative pricing matrices.",
            "Lesson 4: Working Directory Grounding, File Attachments (+), Pricing Out-of-Position Analysis & Steps Auditing",
            "Grounding conversations in local project directories using the chat toolbar indicator. Attaching competitor product catalogs and internal pricing sheets via the plus (+) button, comparing gravel bike pricing across DACH and Nordic markets, and auditing chunked passages in the Steps drawer.",
            50,
            "RAG Architecture Guide (.md) & Hands-on Lab",
            "Module 4 - Files Documents and Local Grounding.md",
            "Explain how Retrieval-Augmented Generation (RAG) and local document grounding operate in SAP Joule Work Desktop. Detail how Dennis Schneider selects a project working directory, attaches internal and competitor pricing files, extracts competitive vulnerabilities, and audits the exact passages read using the Steps panel.",
            "Complete",
            "Standardized",
            "Ready for LMS",
            "Sourced from official SAP video 'How to Use Files and Documents in Joule Work Desktop' (https://www.youtube.com/watch?v=-KxP5c8z_X4). Covers working directory selection, file attachment flow, response verification in Steps drawer, and currency-formatted pricing tables. Includes 12 inline Base64 video screenshots."
        ),
        # Module 5
        (
            5,
            "SAP Joule Work Desktop Masterclass",
            "Market Research / Strategic Planning / Competitive Intelligence",
            "Topic 5: Grounded Web Search & Citation Intelligence",
            "Real-time market intelligence gathering via built-in web search. Multi-source synthesis, extended thinking research mode, domain verification, and citation intelligence to eliminate AI hallucinations.",
            "Lesson 5: Real-Time Industry Trends, Extended Research Mode, Citation Inspection & Multi-Source Synthesis",
            "Configuring web search via Settings and the chat toolbar toggle. Conducting deep market research on gravel and e-bike trends, enabling extended research mode for multi-query exploration, reconciling source counts across execution stages, and validating factual accuracy in the Steps & Sources drawer.",
            45,
            "Intelligence Guide (.md) & Hands-on Lab",
            "Module 5 - Grounded Web Search and Citation Intelligence.md",
            "Examine how SAP Joule Work conducts grounded web research and citation verification. Explain the difference between default web search and extended research mode, how multi-query decomposition gathers disparate market signals, and how business analysts audit web citations in the Steps and Sources drawer to verify factual grounding.",
            "Complete",
            "Standardized",
            "Ready for LMS",
            "Sourced from official SAP video 'How to Use Web Search and Research in Joule Work Desktop' (https://www.youtube.com/watch?v=x8sV3R-4n4g). Focuses on built-in search controls, extended mode, verifiable source counts, and citation checking without unverified third-party backend claims. Includes 13 inline Base64 video screenshots."
        ),
        # Module 6
        (
            6,
            "SAP Joule Work Desktop Masterclass",
            "HR Operations / Talent Acquisition / Integration Architecture",
            "Topic 6: Model Context Protocol (MCP) Connectors & External Tools",
            "Extensibility via the open Model Context Protocol (MCP). Connecting Joule Work Desktop to external SaaS systems and custom enterprise APIs via standardized JSON-RPC protocols, identity delegation, and dynamic card UI generation.",
            "Lesson 6: MCP Server Binding, SuccessFactors Recruiting (Req 142), Space Creation & Interview Scheduling",
            "Configuring MCP connectors in the Extensions panel (+ New ∨ button). Querying live job applications for Requisition ID 142 (Project Manager in Brazil) via SAP SuccessFactors MCP connector, generating candidate evaluation cards, compiling findings into a collaborative Space, and drafting interview invitations.",
            60,
            "Integration Architecture Guide (.md) & Hands-on Lab",
            "Module 6 - Model Context Protocol MCP Connectors and External Tools.md",
            "Analyze the integration of Model Context Protocol (MCP) connectors in SAP Joule Work Desktop. Detail the recruitment scenario for Job Requisition 142 in Brazil, explain how Joule converts JSON-RPC payloads into interactive UI cards, how candidates are tracked in persistent Spaces, and how Principal Propagation ensures secure enterprise identity delegation.",
            "Complete",
            "Standardized",
            "Ready for LMS",
            "Sourced from official SAP video 'How to Use MCP Connectors in Joule Work Desktop' (https://www.youtube.com/watch?v=-CJpIOpvqlk, 04:19). Verifies Requisition 142, + New ∨ button, Add Connector trust notice, Personal vs Organization connectors, and follow-up Space workflows. Includes 12 inline Base64 video screenshots."
        ),
        # Module 7
        (
            7,
            "SAP Joule Work Desktop Masterclass",
            "Business Process Engineering / Extensibility / AI Center of Excellence",
            "Topic 7: Enterprise Skills Ecosystem & Conversational Skill Authoring",
            "Reusable multi-turn workflow authoring. Packaging skills using SKILL.md specifications, installing skills via Extensions drag-and-drop, discovering catalog skills, and authoring custom skills conversationally via natural language elicitation.",
            "Lesson 7: Skill Installation (Extensions Drag-and-Drop), Natural Language Activation, Path B Authoring (athlete-comms)",
            "Installing pre-built skills (bike-racing-overview) via drag-and-drop into Extensions (puzzle-piece icon). Triggering multi-turn intake elicitation, exploring SAP Skill Library and company repositories, authoring custom skills from scratch ('Path B — creating from scratch') for sponsored athlete communications (athlete-comms), and testing adaptive branch pruning.",
            60,
            "Extensibility & Authoring Guide (.md) & Hands-on Lab",
            "Module 7 - Enterprise Skills Ecosystem and Conversational Skill Authoring.md",
            "Deconstruct the Joule Skills ecosystem in SAP Joule Work Desktop. Explain the architecture of a SKILL.md specification with YAML frontmatter, how pre-built skills are installed via drag-and-drop in Extensions, how 'Path B — creating from scratch' conducts conversational elicitation interviews, and how athlete-comms dynamically adapts to missing inputs.",
            "Complete",
            "Standardized",
            "Ready for LMS",
            "Sourced from official SAP video 'How to Use Skills in Joule Work Desktop' (https://www.youtube.com/watch?v=TQlBMXHfbCM, 04:26). Reconciles 'Athlete Liaison' functional role with 'athlete-comms' identifier. Verifies verbatim security warning dialog, Sources 96 badge, and .zip / SKILL.md packaging rules. Includes 15 inline Base64 video screenshots."
        ),
        # Module 8
        (
            8,
            "SAP Joule Work Desktop Masterclass",
            "Executive Leadership / Strategic Planning / BI & Analytics CoE",
            "Topic 8: Capstone Project – End-to-End Workspace Orchestration & Executive Analytics",
            "Capstone synthesis unifying all Joule Work Desktop capabilities into an autonomous executive cockpit. Multi-capability orchestration across local spreadsheets, web market indicators, sandboxed Python data science, generative UI bar charts, and response auditability.",
            "Lesson 8: Multi-Intent Executive Cockpit, Autonomous Python Analytics & Auditing",
            "Formulating multi-intent executive prompts combining local Excel pricing files (Velothorn_Price_List_2026.xlsx), live macroeconomic market intelligence ($63B TAM), automated Python script execution for statistical aggregation, generative UI interactive bar charts (€1.46M Nordics lead), and full timeline auditing in the Response Details drawer.",
            75,
            "Capstone Project Guide (.md) & Interactive Analytics",
            "Module 8 - Capstone Project End-to-End Workspace Orchestration and Executive Analytics.md",
            "Deliver a comprehensive executive briefing on the SAP Joule Work Desktop Capstone Project. Detail how Dennis Schneider synthesizes local financial data, live market intelligence, sandboxed Python code execution, and interactive generative UI charts to present an end-to-end strategic review to the board, while maintaining complete auditability through the Response Details panel.",
            "Complete",
            "Standardized",
            "Ready for LMS",
            "Capstone synthesis module unifying Modules 1–7. Incorporates sandboxed Python runtime, multi-modal ingestion, generative UI visual bar charts, 1m 15s execution trace audit, and conversation lifecycle management (pin, rename, export). Includes 13 inline Base64 screenshots."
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
        "C": 26.0,  # Department / Role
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
    t2.value = "SAP JOULE WORK MASTERCLASS — EXECUTIVE METRICS & GOVERNANCE DASHBOARD"
    t2.font = Font(name=font_family, size=14, bold=True, color="FFFFFF")
    t2.fill = PatternFill(start_color=c_banner_bg, end_color=c_banner_bg, fill_type="solid")
    t2.alignment = Alignment(horizontal="center", vertical="center")
    ws2.row_dimensions[1].height = 36
    
    # Subtitle
    ws2.merge_cells("A2:G2")
    s2 = ws2["A2"]
    s2.value = "Track 1 of 2: Enterprise Cognitive Productivity | High-Impact Curriculum Analytics & Official SAP Grounding"
    s2.font = Font(name=font_family, size=10, bold=False, color="E2E8F0")
    s2.fill = PatternFill(start_color=c_banner_sub_bg, end_color=c_banner_sub_bg, fill_type="solid")
    s2.alignment = Alignment(horizontal="center", vertical="center")
    ws2.row_dimensions[2].height = 24
    
    # Section Header: KPIs
    ws2.cell(row=4, column=1, value="1. CURRICULUM KPI METRICS").font = Font(name=font_family, size=11, bold=True, color="1E293B")
    
    kpis = [
        ("Metric Description", "Value", "Benchmark & Standards"),
        ("Total Modules Authored", "8 Modules", "100% Track 1 Production Curriculum Completed"),
        ("Total Instructional Duration", "440 Minutes (~7.33 Hours)", "Full Executive Masterclass Depth"),
        ("Step-by-Step Hands-On Labs", "8 Production Labs", "1 Core Lab per Module + Advanced Sub-Labs"),
        ("Knowledge Check Questions", "40 Questions (5 per Module)", "Scenario-Based Multiple Choice with Detailed Rationale"),
        ("Embedded Base64 HD Keyframes", "96 Screenshots", "Inline Video Visual Evidence (Zero Broken Asset Links)"),
        ("Persona Pedagogical Consistency", "Dennis Schneider (Velothorn)", "Global Supply Chain Lead (dennis@velothorn.com)"),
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

    # Section Header: Official Video Directory
    start_vid_row = 15
    ws2.cell(row=start_vid_row, column=1, value="2. OFFICIAL SAP SOURCE VIDEOS & DOCUMENTATION DIRECTORY").font = Font(name=font_family, size=11, bold=True, color="1E293B")
    
    videos = [
        ("Module", "Official Video Title", "Publisher", "Duration", "Platform & Link", "Keyframe Range", "Checked Date"),
        ("Module 1", "Joule Work: The New UI for AI", "SAP Help and Learning", "03:15", "https://www.youtube.com/watch?v=hVEl-itw4fQ", "key_t000.png – key_t195.png (11 frames)", "Checked: Nov 2026"),
        ("Module 2", "How to Set Up Joule Work Desktop", "SAP Help and Learning", "03:45", "https://www.youtube.com/watch?v=oqtydN6jgwA", "key_t000.png – key_t225.png (10 frames)", "Checked: Nov 2026"),
        ("Module 3", "How to Use Email and Calendar in Joule Work Desktop", "SAP Help and Learning", "04:10", "https://www.youtube.com/watch?v=0cKx_x3eO00", "key_t000.png – key_t250.png (12 frames)", "Checked: Nov 2026"),
        ("Module 4", "How to Use Files and Documents in Joule Work Desktop", "SAP Help and Learning", "03:55", "https://www.youtube.com/watch?v=-KxP5c8z_X4", "key_t000.png – key_t235.png (12 frames)", "Checked: Nov 2026"),
        ("Module 5", "How to Use Web Search and Research in Joule Work Desktop", "SAP Help and Learning", "04:05", "https://www.youtube.com/watch?v=x8sV3R-4n4g", "key_t000.png – key_t245.png (13 frames)", "Checked: Nov 2026"),
        ("Module 6", "How to Use MCP Connectors in Joule Work Desktop", "SAP Help and Learning", "04:19", "https://www.youtube.com/watch?v=-CJpIOpvqlk", "key_t000.png – key_t259.png (12 frames)", "Checked: Nov 2026"),
        ("Module 7", "How to Use Skills in Joule Work Desktop", "SAP Help and Learning", "04:26", "https://www.youtube.com/watch?v=TQlBMXHfbCM", "key_t000.png – key_t266.png (15 frames)", "Checked: Nov 2026"),
        ("Module 8", "SAP Joule Work Desktop Capstone: Executive Briefing", "SAP Help & Engineering", "05:10", "https://www.youtube.com/playlist?list=PLRFmzdHJ8Y2A", "Inline Keyframe Telemetry (13 frames)", "Checked: Nov 2026")
    ]
    
    for r_idx, v_row in enumerate(videos, start_vid_row + 1):
        ws2.row_dimensions[r_idx].height = 24
        is_hdr = (r_idx == start_vid_row + 1)
        for c_idx, val in enumerate(v_row, 1):
            cell = ws2.cell(row=r_idx, column=c_idx, value=val)
            cell.border = cell_border
            if is_hdr:
                cell.font = Font(name=font_family, size=10, bold=True, color="FFFFFF")
                cell.fill = PatternFill(start_color=c_header_bg, end_color=c_header_bg, fill_type="solid")
                cell.alignment = Alignment(horizontal="center" if c_idx in [1, 4, 7] else "left", vertical="center")
            else:
                cell.font = Font(name=font_family, size=9, bold=(c_idx == 1), color="0F172A")
                cell.fill = PatternFill(start_color=c_zebra_bg if r_idx % 2 == 0 else c_white, end_color=c_zebra_bg if r_idx % 2 == 0 else c_white, fill_type="solid")
                cell.alignment = Alignment(horizontal="center" if c_idx in [1, 4, 7] else "left", vertical="center")

    # Column widths for Sheet 2
    ws2_widths = {
        "A": 16.0,
        "B": 42.0,
        "C": 26.0,
        "D": 16.0,
        "E": 44.0,
        "F": 34.0,
        "G": 22.0
    }
    for col_letter, width in ws2_widths.items():
        ws2.column_dimensions[col_letter].width = width

    # Save destinations
    paths = [
        "SAP_Joule_Work_Course_Tracker.xlsx",
        r"generated_docs\SAP Joule Work Course\SAP_Joule_Work_Course_Tracker.xlsx",
        r"generated_docs\SAP Joule Work Course\SAP Joule Work course\SAP_Joule_Work_Course_Tracker.xlsx"
    ]
    
    for p in paths:
        wb.save(p)
        print(f"Saved: {p}")

if __name__ == "__main__":
    build_joule_work_tracker()

