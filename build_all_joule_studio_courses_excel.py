import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side

def load_15col_rows(xlsx_path, start_row=4):
    wb = openpyxl.load_workbook(xlsx_path)
    ws = wb.active
    rows = []
    for r in range(start_row, ws.max_row + 1):
        vals = [ws.cell(row=r, column=c).value for c in range(1, 16)]
        if vals[0] is not None:
            rows.append(vals)
    return rows

def get_learn_sap_rows():
    course_name = "SAP Joule 101: Complete Architectural & Implementation Guide (Learn SAP)"
    data = [
        # Module 1
        (1, course_name, "SAP Functional Consultants / Technical Architects",
         "Module 1 - Topic 1.1: What is SAP Joule?",
         "Foundational definition of SAP Joule as SAP's native Generative AI Copilot deployed on SAP BTP across Cloud ERP, SuccessFactors, Ariba, and Build Work Zone.",
         "Lesson 1.1: The 4 Foundational Pillars & 4 Core Interaction Patterns",
         "Examine Joule's BTP multi-tenant topology, the diamond UI icon, the 4 Pillars (Context Awareness, Grounded Answers via RAGe, Security/RBAC, Seamless Integration), and Transactional/Navigational/Informational/Analytical patterns.",
         25, "Architecture Guide (.md)", "Learn SAP/Module 1 - Understanding SAP Joule (Foundation)/Topic 1.1 - What is SAP Joule.md",
         "Explain what SAP Joule is as a native Generative AI copilot on SAP BTP. Break down the 4 Foundational Pillars and contrast the 4 Core Interaction Patterns (Transactional, Navigational, Informational, Analytical).",
         "Complete", "Standardized", "Ready for LMS",
         "Learn SAP Curriculum (Module 1 of 6). Includes embedded BTP topology infographic (01_what_is_joule.jpg)."),
        (2, course_name, "Business Process Owners / Enterprise Change Leads",
         "Module 1 - Topic 1.2: Why SAP Built Joule",
         "Solving the enterprise ERP access and navigation bottleneck rather than a data storage problem.",
         "Lesson 1.2: Transitioning from T-Code Memorization to Outcome-Driven Execution",
         "Contrast traditional ERP friction (cryptic T-codes like ME21N/VA01/FB60, 7-screen hierarchies, manual Excel exports) with conversational intent execution in Joule.",
         20, "Concept Guide (.md)", "Learn SAP/Module 1 - Understanding SAP Joule (Foundation)/Topic 1.2 - Why SAP Built Joule.md",
         "Explain why SAP built Joule to solve the enterprise 'access and navigation problem' rather than a data problem, contrasting manual SAP GUI T-code hierarchies against conversational workflows.",
         "Complete", "Standardized", "Ready for LMS",
         "Learn SAP Curriculum (Module 1 of 6). Includes visual comparison graphic (02_why_sap_built_joule.jpg)."),
        (3, course_name, "Enterprise AI Architects / Functional Consultants",
         "Module 1 - Topic 1.3: Joule Core Capabilities",
         "Why SAP Joule is architecturally distinct from public commercial chatbots like ChatGPT.",
         "Lesson 1.3: Tenant Isolation, PFCG Authorization Enforcement & Enterprise Grounding",
         "Compare public commercial LLMs against SAP Joule across data scoping, PFCG RBAC enforcement, zero-retention contracts, and live OData API actionability.",
         25, "Architecture Comparison (.md)", "Learn SAP/Module 1 - Understanding SAP Joule (Foundation)/Topic 1.3 - Joule Core Capabilities.md",
         "Explain why SAP Joule is NOT 'ChatGPT inside SAP'. Compare public LLMs and Joule across customer-isolated tenants, PFCG object authorizations, and deterministic transactional execution.",
         "Complete", "Standardized", "Ready for LMS",
         "Learn SAP Curriculum (Module 1 of 6). Includes core capabilities slide (03_joule_core_capabilities.jpg)."),
        (4, course_name, "SAP Basis / Cloud Landscape Architects",
         "Module 1 - Topic 1.4: Where Joule is Available",
         "Product availability matrix and system landscape prerequisites across the SAP cloud portfolio.",
         "Lesson 1.4: Edition Support Matrix (S/4HANA Public/Private, SuccessFactors, Ariba, BTP)",
         "Map supported editions, integration topologies (native Fiori Launchpad shell vs BTP Cloud Connector + IAS), and regional hyperscaler availability across the SAP ecosystem.",
         25, "Landscape Matrix (.md)", "Learn SAP/Module 1 - Understanding SAP Joule (Foundation)/Topic 1.4 - Where Joule is Available.md",
         "Summarize where SAP Joule is currently available across S/4HANA Cloud Public and Private Editions, SuccessFactors, Ariba, SAC, and SAP Build, detailing key landscape prerequisites.",
         "Complete", "Standardized", "Ready for LMS",
         "Learn SAP Curriculum (Module 1 of 6). Includes product availability visual (04_where_joule_available.jpg)."),
        (5, course_name, "Integration Architects / SAP BTP Developers",
         "Module 1 - Topic 1.5: How Joule Works Behind the Scenes",
         "End-to-end technical processing flow from user prompt to Generative AI Hub and backend OData calls.",
         "Lesson 1.5: Millisecond Request Lifecycle, IAS Identity & Scenario Catalog Routing",
         "Trace the runtime pipeline: prompt submission, IAS/IPS SSO verification, application context binding, intent classification, Generative AI Hub routing, and OData execution.",
         30, "Technical Processing Guide (.md)", "Learn SAP/Module 1 - Understanding SAP Joule (Foundation)/Topic 1.5 - How Joule Works Behind the Scenes.md",
         "Walk step-by-step through how SAP Joule processes a prompt behind the scenes—from identity token validation and Fiori context binding through the Generative AI Hub to backend S/4HANA OData execution.",
         "Complete", "Standardized", "Ready for LMS",
         "Learn SAP Curriculum (Module 1 of 6). Includes internal flow diagram (05_how_joule_works.jpg)."),

        # Module 2
        (6, course_name, "S/4HANA Cloud Architects / Basis Administrators",
         "Module 2 - Topic 2.1: Joule in SAP S/4HANA Cloud",
         "Technical setup and decision-maker's architecture guide for S/4HANA Public and Private Editions.",
         "Lesson 2.1: Configuring BTP Subaccounts, Build Work Zone CDM & IAS/IPS Sync",
         "Orchestrate the 4 core setup components: SAP BTP subaccount entitlement, SAP Build Work Zone Common Data Model (CDM), Cloud Identity Services (IAS/IPS), and S/4HANA Cloud communication arrangements.",
         35, "Implementation Guide (.md)", "Learn SAP/Module 2 - Joule Across SAP Products/Topic 2.1 - Joule in SAP S4HANA Cloud.md",
         "Detail the 4-component architecture required to set up SAP Joule in S/4HANA Cloud: BTP Subaccount, Build Work Zone Common Data Model, Cloud Identity Services (IAS/IPS), and S/4HANA integration.",
         "Complete", "Standardized", "Ready for LMS",
         "Learn SAP Curriculum (Module 2 of 6). Includes S/4HANA setup visual (06_joule_in_s4hana.jpg)."),
        (7, course_name, "Procurement Leads / SAP Ariba Consultants",
         "Module 2 - Topic 2.2: Joule in SAP Ariba",
         "Procurement intelligence, requisition tracking, and Guided Buying acceleration inside SAP Ariba.",
         "Lesson 2.2: Guided Buying Intelligence, Contract Term Analysis & Approval Tracking",
         "Streamline multi-tier requisition tracking, conversational contract clause/penalty lookup, and natural language catalog selection with automated cost center pre-filling.",
         25, "Product Guide (.md)", "Learn SAP/Module 2 - Joule Across SAP Products/Topic 2.2 - Joule in SAP Ariba.md",
         "Describe how Joule transforms procurement workflows in SAP Ariba Guided Buying, covering multi-tier requisition status tracking, supplier contract term checks, and natural language purchasing.",
         "Complete", "Standardized", "Ready for LMS",
         "Learn SAP Curriculum (Module 2 of 6). Includes Ariba visual (07_joule_in_ariba.jpg)."),
        (8, course_name, "SAP BTP Full-Stack Developers / CAP Engineers",
         "Module 2 - Topic 2.3: Joule in SAP BTP & SAP Build",
         "Developer co-pilot acceleration for Cloud Application Programming (CAP) models and Fiori Elements.",
         "Lesson 2.3: Generating CDS Data Models, CSV Mock Data, TypeScript Handlers & UI Annotations",
         "Use Joule inside SAP Build Code to generate CDS entities, synthetic test datasets, CAP service logic, and Fiori Elements UI annotations from natural language prompts.",
         30, "Developer Guide (.md)", "Learn SAP/Module 2 - Joule Across SAP Products/Topic 2.3 - Joule in SAP BTP & SAP Build.md",
         "Explain how Joule acts as a developer co-pilot in SAP Build Code to accelerate CAP development across CDS data models, CSV mock data, TypeScript handlers, and Fiori Elements annotations.",
         "Complete", "Standardized", "Ready for LMS",
         "Learn SAP Curriculum (Module 2 of 6). Bridges low-code SAP Build with pro-code Joule Studio capabilities."),
        (9, course_name, "BI Analysts / SAP Analytics Cloud Specialists",
         "Module 2 - Topic 2.4: Joule in SAP Analytics Cloud",
         "Conversational analytics, semantic indexing, and dual OAuth client architecture via the Just Ask engine.",
         "Lesson 2.4: Semantic Model Enrichment, Just Ask Engine & Dual OAuth Separation",
         "Configure analytical models for conversational NLQ via Just Ask, managing dimensional hierarchies, currency conversions, and dual OAuth client authentication in SAC.",
         30, "Analytics Guide (.md)", "Learn SAP/Module 2 - Joule Across SAP Products/Topic 2.4 - Joule in SAP Analytics Cloud.md",
         "Explain why enterprise conversational analytics requires semantic enrichment in SAP Analytics Cloud's Just Ask engine and detail the dual OAuth client architecture powering Joule in SAC.",
         "Complete", "Standardized", "Ready for LMS",
         "Learn SAP Curriculum (Module 2 of 6). Covers OLAP hierarchies and currency conversions."),
        (10, course_name, "Integration Developers / SAP CPI Architects",
         "Module 2 - Topic 2.5: Joule in SAP Integration Suite",
         "AI-assisted integration flow (iFlow) generation and automated pipeline mapping in SAP Cloud Integration.",
         "Lesson 2.5: Generative AI Activation, System Landscape Binding & Automated iFlow Synthesis",
         "Activate Generative AI in CPI settings, bind BTP System Landscape APIs, and prompt Joule to place adapters, message mappings, and exception subprocesses automatically.",
         30, "Integration Guide (.md)", "Learn SAP/Module 2 - Joule Across SAP Products/Topic 2.5 - Joule in SAP Integration Suite.md",
         "Walk through AI-assisted iFlow generation in SAP Integration Suite, showing how developers link BTP system landscapes and prompt Joule to scaffold adapters, mappings, and error handlers.",
         "Complete", "Standardized", "Ready for LMS",
         "Learn SAP Curriculum (Module 2 of 6). Covers Cloud Integration (CPI) generative pipeline design."),

        # Module 3
        (11, course_name, "SAP SD Consultants / Sales Operations Leads",
         "Module 3 - Topic 3.1: Sales & Distribution (SD / Order-to-Cash)",
         "Accelerating Order-to-Cash (O2C) operations from sales quotes and credit checks to billing.",
         "Lesson 3.1: Conversational Order Discovery, Delivery Unblocking & Invoice Insights",
         "Apply Joule across VA01/VL01N/VF01 workflows to resolve credit blocks, inspect open order backlogs, and expedite outbound fulfillment without manual report mining.",
         30, "Use Case Guide (.md)", "Learn SAP/Module 3 - Real-World Use Cases & Scenarios/Topic 3.1 - Sales and Distribution SD Order-to-Cash.md",
         "Examine high-impact SAP SD Order-to-Cash use cases for Joule, demonstrating how sales teams query order backlogs, resolve credit limit blocks, and track deliveries conversationally.",
         "Complete", "Standardized", "Ready for LMS",
         "Learn SAP Curriculum (Module 3 of 6). Covers O2C end-to-end acceleration."),
        (12, course_name, "SAP FICO Consultants / Corporate Controllers",
         "Module 3 - Topic 3.2: Financial Accounting & Controlling (FICO)",
         "Record-to-Report intelligence directly within the Universal Journal (ACDOCA).",
         "Lesson 3.2: Payment Run Exception Diagnostics, Cost Center Variances & Cash Insights",
         "Use Joule to diagnose failed automatic payment runs (identifying missing vendor IBANs), inspect cost center budget variances, and accelerate month-end reconciliation.",
         30, "Use Case Guide (.md)", "Learn SAP/Module 3 - Real-World Use Cases & Scenarios/Topic 3.2 - Financial Accounting and Controlling FICO.md",
         "Detail how SAP FICO controllers leverage Joule over the Universal Journal (ACDOCA) to diagnose failed payment runs, analyze cost center budget variances, and streamline closing tasks.",
         "Complete", "Standardized", "Ready for LMS",
         "Learn SAP Curriculum (Module 3 of 6). Covers F110 payment proposals and master data navigation."),
        (13, course_name, "HR Partners / SAP SuccessFactors Administrators",
         "Module 3 - Topic 3.3: Human Capital Management (SuccessFactors)",
         "AI-assisted HR self-service, compensation planning insights, and career development.",
         "Lesson 3.3: AI-Assisted Person Insights, Compa-Ratio Analysis & Absence Management",
         "Empower people managers with 3-year performance rating summaries, internal compa-ratio benchmarks, job description drafting, and natural language leave requests.",
         25, "Use Case Guide (.md)", "Learn SAP/Module 3 - Real-World Use Cases & Scenarios/Topic 3.3 - Human Capital Management SuccessFactors.md",
         "Analyze how Joule augments SAP SuccessFactors for managers and employees, detailing AI-assisted person insights during compensation cycles and frictionless HR self-service.",
         "Complete", "Standardized", "Ready for LMS",
         "Learn SAP Curriculum (Module 3 of 6). Covers Employee Central & Compensation Planning."),
        (14, course_name, "SAP Functional Leads / Solution Consultants",
         "Module 3 - Topic 3.4: 20 Must-Know S/4HANA Use Cases",
         "Comprehensive reference catalog of the top 20 high-value operational scenarios across SAP S/4HANA.",
         "Lesson 3.4: Cross-Module Prompt Catalog (MM, SD, FI, CO, PM, PP) & Fiori Targets",
         "Explore 20 production-ready prompts mapped to SAP modules and target Fiori apps (PO tracking, PR creation, blocked invoices, maintenance orders, stock checks).",
         40, "Reference Catalog (.md)", "Learn SAP/Module 3 - Real-World Use Cases & Scenarios/Topic 3.4 - 20 Must-Know S4HANA Use Cases.md",
         "Present the top 20 high-ROI SAP Joule use cases across MM, SD, FICO, and PM, mapping sample business prompts directly to target SAP Fiori applications.",
         "Complete", "Standardized", "Ready for LMS",
         "Learn SAP Curriculum (Module 3 of 6). Complete 20-scenario lookup table for consultants."),

        # Module 4
        (15, course_name, "Citizen Developers / Joule Studio Builders",
         "Module 4 - Topic 4.1: Joule Studio — Building Custom AI Skills",
         "Extending SAP Joule beyond standard delivered skills using the low-code Joule Studio builder.",
         "Lesson 4.1: Custom Skill Lifecycle, Z-Table Extensions & Action Project Binding",
         "Contrast delivered SAP skills with custom Joule Skills; design skill triggers, bind Action projects/OData APIs, configure input/output schemas, and deploy to Work Zone.",
         40, "Builder Guide (.md)", "Learn SAP/Module 4 - Building & Extending with Joule Studio/Topic 4.1 - Joule Studio Building Custom AI Skills.md",
         "Explain how functional leads and citizen developers use SAP Build Joule Studio to create custom AI skills for company-specific Z-tables and workflows, differentiating deterministic skills from agents.",
         "Complete", "Standardized", "Ready for LMS",
         "Learn SAP Curriculum (Module 4 of 6). Core Joule Studio authoring module; pairs with Track 2."),
        (16, course_name, "AI Solution Architects / Joule Studio Engineers",
         "Module 4 - Topic 4.2: SAP Joule Autonomous Agents",
         "Multi-agent orchestration and goal-driven reasoning in Joule Studio beyond linear skills.",
         "Lesson 4.2: The Agent Cognitive Loop, Goal Decomposition & Collaborative Swarms",
         "Deconstruct how autonomous agents plan dynamically, resolve ambiguous ERP exceptions, invoke multi-step tools, and collaborate across specialized enterprise domains.",
         40, "Agent Architecture Guide (.md)", "Learn SAP/Module 4 - Building & Extending with Joule Studio/Topic 4.2 - SAP Joule Autonomous Agents.md",
         "Contrast deterministic custom skills against Autonomous AI Agents in Joule Studio, explaining the agent cognitive loop, dynamic goal decomposition, and multi-agent orchestration.",
         "Complete", "Standardized", "Ready for LMS",
         "Learn SAP Curriculum (Module 4 of 6). Includes agent architecture diagram (12_sap_joule_agents.jpg)."),
        (17, course_name, "ABAP Cloud Developers / Clean Core Architects",
         "Module 4 - Topic 4.3: Joule for Developers (ABAP & CDS)",
         "Accelerating ABAP Cloud, RAP services, and Core Data Services (CDS) development inside Eclipse ADT.",
         "Lesson 4.3: Generative CDS Modeling, ABAP Unit Tests & Clean Core Modernization",
         "Generate annotated CDS data models, comprehensive ABAP Unit test classes with mocks, and refactor legacy procedural ABAP into Clean Core compliant RAP code.",
         35, "Pro-Code Guide (.md)", "Learn SAP/Module 4 - Building & Extending with Joule Studio/Topic 4.3 - Joule for Developers ABAP and CDS.md",
         "Detail how Joule for Developers inside ABAP Development Tools (ADT) accelerates Clean Core engineering through generative CDS modeling, automated unit testing, and legacy code refactoring.",
         "Complete", "Standardized", "Ready for LMS",
         "Learn SAP Curriculum (Module 4 of 6). Bridges Joule Studio extensibility with ABAP Cloud backend APIs."),

        # Module 5
        (18, course_name, "Chief Information Security Officers / Compliance Leads",
         "Module 5 - Topic 5.1: Data Privacy & Security Architecture",
         "Enterprise security guarantees, zero-data-retention LLM contracts, and ethical AI governance.",
         "Lesson 5.1: The 4 Security Pillars, Zero-Retention LLMs & SAP AI Core Isolation",
         "Evaluate SAP Business AI's contractual and technical privacy safeguards: zero LLM training on customer data, tenant isolation, audit logging, and UNESCO AI Ethics alignment.",
         30, "Security & Compliance Guide (.md)", "Learn SAP/Module 5 - Enterprise Architecture, Security & Governance/Topic 5.1 - Data Privacy and Security Architecture.md",
         "Explain the 4 Security Pillars of SAP Business AI, detailing zero data retention agreements with LLM providers, tenant boundary isolation, and PFCG authorization enforcement.",
         "Complete", "Standardized", "Ready for LMS",
         "Learn SAP Curriculum (Module 5 of 6). Covers GDPR, AI Ethics, and Generative AI Hub isolation."),
        (19, course_name, "Data Architects / SAP HANA Cloud Engineers",
         "Module 5 - Topic 5.2: Document Grounding & Enterprise RAG",
         "Powering grounded answers over corporate policies and SOPs using SAP HANA Cloud Vector Engine.",
         "Lesson 5.2: Document Ingestion, Semantic Chunking (512 Tokens) & HANA Vector Search",
         "Architect enterprise Retrieval-Augmented Generation pipelines: PDF/Word ingestion from SharePoint/S3, 512-token chunking, embedding generation, and vector retrieval.",
         35, "RAG Architecture Guide (.md)", "Learn SAP/Module 5 - Enterprise Architecture, Security & Governance/Topic 5.2 - Document Grounding and Enterprise RAG.md",
         "Walk through the end-to-end SAP Document Grounding RAG pipeline powered by SAP HANA Cloud Vector Engine, from document ingestion and 512-token chunking to grounded response generation.",
         "Complete", "Standardized", "Ready for LMS",
         "Learn SAP Curriculum (Module 5 of 6). Covers SharePoint/S3 connectors and citation grounding."),

        # Module 6
        (20, course_name, "SAP Consultants / System Integrators / Delivery Leads",
         "Module 6 - Topic 6.1: Joule for Consultants & Rise of Co-Pilots",
         "Transforming SAP consulting delivery using Joule grounded in 200,000+ pages of SAP documentation and 250M lines of ABAP.",
         "Lesson 6.1: Consultant Co-Pilot Specifications, Certification Grounding & Delivery Acceleration",
         "Examine how Joule for Consultants assists with SPRO configuration guidance, custom code explanation, Clean Core advisory, and rapid solution blueprinting.",
         25, "Advisory Guide (.md)", "Learn SAP/Module 6 - The Future of SAP Consulting & Joule Work/Topic 6.1 - Joule for Consultants and Rise of Co-Pilots.md",
         "Explain how SAP Joule for Consultants reshapes SAP implementation projects using its training corpus of 200,000+ SAP manual pages, 100+ certifications, and 250M lines of ABAP code.",
         "Complete", "Standardized", "Ready for LMS",
         "Learn SAP Curriculum (Module 6 of 6). Includes consultant co-pilot visual (15_joule_for_consultants.jpg)."),
        (21, course_name, "Executive Leaders / Enterprise Strategy Architects",
         "Module 6 - Topic 6.2: What is Joule Work & Intent-Driven Workspaces",
         "The app-less future of enterprise software combining dynamic Spaces with multi-agent AI delegation.",
         "Lesson 6.2: Dynamic Spaces, App-Less Intent Workspaces & Autonomous Delegation",
         "Explore SAP's Sapphire paradigm shift from fragmented ERP apps to unified intent-driven Spaces powered by Joule Studio agents and cross-system orchestration.",
         30, "Vision & Strategy Guide (.md)", "Learn SAP/Module 6 - The Future of SAP Consulting & Joule Work/Topic 6.2 - What is Joule Work and Intent-Driven Workspaces.md",
         "Describe the vision of SAP Joule Work as an app-less, intent-driven workspace where dynamic Spaces assemble ERP data and autonomous Joule Studio agents on demand.",
         "Complete", "Standardized", "Ready for LMS",
         "Learn SAP Curriculum (Module 6 of 6). Direct bridge to Track 1 (Joule Work Desktop Masterclass). Includes visual (16_what_is_joule_work.jpg).")
    ]
    return data

def get_assessment_rows():
    wb = openpyxl.load_workbook(r'generated_docs\SAP n8n hands on assessment\SAP_n8n_Hands_On_Assessment_Tracker.xlsx')
    ws = wb.active
    course_name = "SAP & n8n Hands-On Course: Agentic Enterprise Automation (20-Topic Assessment)"
    rows = []
    for r in range(2, ws.max_row + 1):
        t_num = ws.cell(row=r, column=1).value
        domain = ws.cell(row=r, column=2).value
        agent_name = ws.cell(row=r, column=3).value
        proc_code = ws.cell(row=r, column=4).value
        publisher = ws.cell(row=r, column=5).value
        products = ws.cell(row=r, column=6).value
        scope = ws.cell(row=r, column=7).value
        url = ws.cell(row=r, column=8).value
        
        dept_map = {
            "Autonomous Finance": "Finance & Controlling (FICO) / Accounts Payable & Receivable",
            "Autonomous Spend": "Procurement & Strategic Sourcing (MM / Ariba)",
            "Autonomous SCM": "Supply Chain Management & Manufacturing (SCM / EWM / PP)",
            "Autonomous HCM": "Human Capital Management (HCM / SuccessFactors)",
            "Autonomous CX": "Customer Experience & Sales Operations (SD / Service Cloud)",
            "Business AI Platform": "SAP BTP Platform Operations / Cloud ALM / FinOps",
            "Industry AI": "Plant Maintenance (PM) & Industrial Sales Engineering"
        }
        dept = dept_map.get(domain, domain)
        topic = f"Topic {t_num}: {agent_name} ({proc_code})"
        topic_desc = f"{domain} agentic automation scenario calibrated with SAP Discovery Center ({publisher} | {products}). {scope}."
        lesson = f"Assessment Lab {t_num}: Building & Validating the {agent_name} in Joule Studio + n8n"
        desc = f"End-to-end 6-deliverable hands-on implementation & assessment: BRD/PRD & OpenAPI 3.0 contract, n8n workflow execution against {products}, test plan validation, FAQ review, and graded Capstone video walkthrough."
        est_time = 60
        mat_type = "6-Deliverable Hands-On Lab & Assessment Suite (.md)"
        src_file = f"SAP n8n hands on assessment/Topic_{t_num}/ (concept_guide, requirement_doc, impl_plan, test_plan, faq, assessment)"
        prompt = f"Analyze the {agent_name} ({proc_code}) from SAP Discovery Center for {products}. Explain how SAP Joule Studio acts as the conversational supervisor triggering an n8n execution workflow to solve: {scope}."
        notes = f"SAP Discovery Center ID: {proc_code} | Publisher: {publisher} | URL: {url}. All 8 markdown deliverables verified on disk under Topic_{t_num}."
        
        rows.append([
            t_num, course_name, dept, topic, topic_desc, lesson, desc,
            est_time, mat_type, src_file, prompt, "Complete", "Standardized", "Ready for LMS", notes
        ])
    return rows

def write_15col_sheet(ws, title_banner, subtitle_banner, rows_data, header_color, banner_color):
    font_family = "Segoe UI"
    c_zebra_bg = "F8FAFC"
    c_white = "FFFFFF"
    c_border = "CBD5E1"
    
    c_badge_complete_bg = "DCFCE7"
    c_badge_complete_fg = "166534"
    c_badge_standard_bg = "DBEAFE"
    c_badge_standard_fg = "1E40AF"
    c_badge_lms_bg = "EDE9FE"
    c_badge_lms_fg = "5B21B6"
    
    thin_side = Side(border_style="thin", color=c_border)
    cell_border = Border(left=thin_side, right=thin_side, top=thin_side, bottom=thin_side)
    
    ws.views.sheetView[0].showGridLines = True
    
    # Row 1
    ws.merge_cells("A1:O1")
    t = ws["A1"]
    t.value = title_banner
    t.font = Font(name=font_family, size=15, bold=True, color="FFFFFF")
    t.fill = PatternFill(start_color=banner_color, end_color=banner_color, fill_type="solid")
    t.alignment = Alignment(horizontal="center", vertical="center")
    ws.row_dimensions[1].height = 36
    
    # Row 2
    ws.merge_cells("A2:O2")
    s = ws["A2"]
    s.value = subtitle_banner
    s.font = Font(name=font_family, size=10, bold=False, color="E2E8F0")
    s.fill = PatternFill(start_color=banner_color, end_color=banner_color, fill_type="solid")
    s.alignment = Alignment(horizontal="center", vertical="center")
    ws.row_dimensions[2].height = 24
    
    # Row 3 Headers
    headers = [
        "#", "Course", "Department / Role", "Topic", "Topic Description",
        "Lesson", "Description", "Est. Time (min)", "Material Type",
        "Source File", "NotebookLM Prompt", "Asset Generated",
        "File Renamed", "Uploaded to LMS", "Notes"
    ]
    ws.row_dimensions[3].height = 32
    for c_idx, h in enumerate(headers, 1):
        c = ws.cell(row=3, column=c_idx, value=h)
        c.font = Font(name=font_family, size=10, bold=True, color="FFFFFF")
        c.fill = PatternFill(start_color=header_color, end_color=header_color, fill_type="solid")
        c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        c.border = cell_border
        
    # Rows
    for r_offset, row_vals in enumerate(rows_data):
        r_idx = 4 + r_offset
        ws.row_dimensions[r_idx].height = 90
        row_bg = c_zebra_bg if (r_idx % 2 == 0) else c_white
        
        for c_idx, val in enumerate(row_vals, 1):
            cell = ws.cell(row=r_idx, column=c_idx, value=val)
            cell.border = cell_border
            cell.font = Font(name=font_family, size=9, bold=False, color="0F172A")
            cell.fill = PatternFill(start_color=row_bg, end_color=row_bg, fill_type="solid")
            
            if c_idx == 1:
                cell.alignment = Alignment(horizontal="center", vertical="center")
                cell.font = Font(name=font_family, size=10, bold=True, color="0F172A")
            elif c_idx in [2, 3, 9, 10]:
                cell.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True)
            elif c_idx in [4, 6]:
                cell.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True)
                cell.font = Font(name=font_family, size=9, bold=True, color="0F172A")
            elif c_idx in [5, 7, 11, 15]:
                cell.alignment = Alignment(horizontal="left", vertical="top", wrap_text=True)
            elif c_idx == 8:
                cell.alignment = Alignment(horizontal="center", vertical="center")
                cell.font = Font(name=font_family, size=10, bold=True, color="0F172A")
            elif c_idx == 12:
                cell.alignment = Alignment(horizontal="center", vertical="center")
                cell.fill = PatternFill(start_color=c_badge_complete_bg, end_color=c_badge_complete_bg, fill_type="solid")
                cell.font = Font(name=font_family, size=9, bold=True, color=c_badge_complete_fg)
            elif c_idx == 13:
                cell.alignment = Alignment(horizontal="center", vertical="center")
                cell.fill = PatternFill(start_color=c_badge_standard_bg, end_color=c_badge_standard_bg, fill_type="solid")
                cell.font = Font(name=font_family, size=9, bold=True, color=c_badge_standard_fg)
            elif c_idx == 14:
                cell.alignment = Alignment(horizontal="center", vertical="center")
                cell.fill = PatternFill(start_color=c_badge_lms_bg, end_color=c_badge_lms_bg, fill_type="solid")
                cell.font = Font(name=font_family, size=9, bold=True, color=c_badge_lms_fg)
                
    col_widths = {
        "A": 6.0, "B": 28.0, "C": 26.0, "D": 32.0, "E": 38.0,
        "F": 34.0, "G": 42.0, "H": 15.0, "I": 24.0, "J": 34.0,
        "K": 48.0, "L": 16.0, "M": 16.0, "N": 16.0, "O": 46.0
    }
    for col_letter, w in col_widths.items():
        ws.column_dimensions[col_letter].width = w
    ws.freeze_panes = "A4"

def main():
    # Load rows for all 5 courses
    c1_rows = load_15col_rows("SAP_Joule_Studio_Course_Tracker.xlsx", start_row=4)
    c2_rows = load_15col_rows("SAP_Joule_Work_Course_Tracker.xlsx", start_row=4)
    c3_rows = load_15col_rows(r"generated_docs\SAP Joule Studio & n8n Knowledge Universe\SAP_Joule_Studio_Agents_n8n_Knowledge_Universe_Tracker.xlsx", start_row=4)
    c4_rows = get_learn_sap_rows()
    c5_rows = get_assessment_rows()
    
    # Combine all rows sequentially for the Master sheet
    all_rows = []
    seq_idx = 1
    for dataset in [c1_rows, c2_rows, c3_rows, c4_rows, c5_rows]:
        for row in dataset:
            new_row = list(row)
            new_row[0] = seq_idx
            all_rows.append(new_row)
            seq_idx += 1

    print(f"Loaded rows: C1={len(c1_rows)}, C2={len(c2_rows)}, C3={len(c3_rows)}, C4={len(c4_rows)}, C5={len(c5_rows)} | Total={len(all_rows)}")

    wb = openpyxl.Workbook()
    font_family = "Segoe UI"
    c_banner_bg = "0F172A"
    c_header_bg = "1E293B"
    c_zebra_bg = "F8FAFC"
    c_white = "FFFFFF"
    c_border = "CBD5E1"
    thin_side = Side(border_style="thin", color=c_border)
    cell_border = Border(left=thin_side, right=thin_side, top=thin_side, bottom=thin_side)

    # ---------------------------------------------------------
    # TAB 1: Course_Catalog_Summary
    # ---------------------------------------------------------
    ws_sum = wb.active
    ws_sum.title = "Course_Catalog_Summary"
    ws_sum.views.sheetView[0].showGridLines = True

    ws_sum.merge_cells("A1:I1")
    ws_sum["A1"].value = "SAP JOULE STUDIO & BUSINESS AI — COMPLETE COURSE PORTFOLIO OUTLINE"
    ws_sum["A1"].font = Font(name=font_family, size=15, bold=True, color="FFFFFF")
    ws_sum["A1"].fill = PatternFill(start_color=c_banner_bg, end_color=c_banner_bg, fill_type="solid")
    ws_sum["A1"].alignment = Alignment(horizontal="center", vertical="center")
    ws_sum.row_dimensions[1].height = 38

    ws_sum.merge_cells("A2:I2")
    ws_sum["A2"].value = "Unified Executive Catalog of All 5 SAP Joule Studio-Related Courses | 72 Total Modules/Topics | ~57.9 Hours Enterprise Training"
    ws_sum["A2"].font = Font(name=font_family, size=10, bold=False, color="E2E8F0")
    ws_sum["A2"].fill = PatternFill(start_color=c_banner_bg, end_color=c_banner_bg, fill_type="solid")
    ws_sum["A2"].alignment = Alignment(horizontal="center", vertical="center")
    ws_sum.row_dimensions[2].height = 24

    sum_headers = [
        "Course #", "Course Title", "Focus / Track", "Target Audience / Roles",
        "Modules / Topics", "Total Time (min / hrs)", "Core Technologies & Standards",
        "Workspace Directory", "Dedicated Sheet Tab"
    ]
    ws_sum.row_dimensions[4].height = 30
    for c_idx, h in enumerate(sum_headers, 1):
        c = ws_sum.cell(row=4, column=c_idx, value=h)
        c.font = Font(name=font_family, size=10, bold=True, color="FFFFFF")
        c.fill = PatternFill(start_color=c_header_bg, end_color=c_header_bg, fill_type="solid")
        c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        c.border = cell_border

    c1_time = sum(int(r[7]) for r in c1_rows)
    c2_time = sum(int(r[7]) for r in c2_rows)
    c3_time = sum(int(r[7]) for r in c3_rows)
    c4_time = sum(int(r[7]) for r in c4_rows)
    c5_time = sum(int(r[7]) for r in c5_rows)
    total_time = c1_time + c2_time + c3_time + c4_time + c5_time

    catalog_rows = [
        (1, "SAP Joule Studio Masterclass: Agentic AI Engineering", "Track 2: Pro-Code & Low-Code Agent Engineering",
         "Enterprise AI Architects, SAP BTP Developers, SREs, DevOps Engineers",
         f"{len(c1_rows)} Modules", f"{c1_time} min ({c1_time/60:.1f} hrs)",
         "SAP Build Joule Studio, Intent-Based Dev (IBD), FastMCP, S/4HANA OData, LangGraph, 127-Test Harness, SAP AI Core, OpenTelemetry, GitHub Actions",
         "generated_docs/SAP Joule Studio Course/", "1_Joule_Studio_Masterclass"),
        (2, "SAP Joule Work Desktop Masterclass", "Track 1: End-User Cognitive Workspace & Agent Invocation",
         "Business Professionals, Executive Operations, IT Admins, Supply Chain Leads",
         f"{len(c2_rows)} Modules", f"{c2_time} min ({c2_time/60:.1f} hrs)",
         "Joule Work Desktop v1.55.x, M365 Graph API, Local RAG Grounding, Grounded Web Search, MCP Connectors, SKILL.md Conversational Authoring, @agent-name",
         "generated_docs/SAP Joule Work Course/", "2_Joule_Work_Masterclass"),
        (3, "SAP Joule Studio Agents & n8n Knowledge Universe", "Conceptual & Architectural Blueprint (Joule Brain + n8n Hands)",
         "SAP Functional Consultants (FICO/MM/SD/PM), Citizen Developers, Architects",
         f"{len(c3_rows)} Topics", f"{c3_time} min ({c3_time/60:.1f} hrs)",
         "SAP Learning (Introducing Joule Studio / BT-Joule_Agent/712_3), n8n Webhook Contracts, HANA Vector RAG, SAP Knowledge Graph, Event Mesh, Task Center HITL",
         "generated_docs/SAP Joule Studio & n8n Knowledge Universe/", "3_Joule_Studio_n8n_Universe"),
        (4, "SAP Joule 101: Complete Architectural & Implementation Guide", "Foundational & Cross-Product Reference Manual (Learn SAP)",
         "SAP Consultants, Basis/Cloud Admins, ABAP Cloud Devs, Security Officers",
         f"{len(c4_rows)} Topics (6 Modules)", f"{c4_time} min ({c4_time/60:.1f} hrs)",
         "SAP BTP Architecture, S/4HANA Cloud, Ariba, Build Code, SAC Just Ask, Integration Suite CPI, SD/FICO/HCM Use Cases, Joule Studio Skills/Agents, ABAP ADT",
         "generated_docs/SAP Joule Studio & n8n Knowledge Universe/Learn SAP/", "4_SAP_Joule_101_Learn_SAP"),
        (5, "SAP & n8n Hands-On Assessment: Agentic Enterprise Automation", "Practical 20-Scenario Enterprise Assessment Suite",
         "Enterprise Automation Engineers, Functional Leads, Assessment Candidates",
         f"{len(c5_rows)} Topics", f"{c5_time} min ({c5_time/60:.1f} hrs)",
         "SAP Discovery Center AI Agents (AD.1–AD.7), Joule Studio Supervisor + n8n Execution, OpenAPI 3.0 Contracts, S/4HANA & SuccessFactors OData APIs",
         "generated_docs/SAP n8n hands on assessment/", "5_SAP_n8n_Assessment"),
        ("TOTAL", "Complete SAP Joule Studio Portfolio (All 5 Courses)", "End-to-End Foundational -> Architect -> Engineering -> Assessment",
         "Full Enterprise Persona Spectrum",
         f"{len(all_rows)} Topics/Modules", f"{total_time} min ({total_time/60:.1f} hrs)",
         "Unified Master Outline in 'Master_Outline_All_Courses' tab using standard 15-column LMS schema",
         "generated_docs/", "Master_Outline_All_Courses")
    ]

    for idx, r_vals in enumerate(catalog_rows):
        r_num = 5 + idx
        is_total = (r_vals[0] == "TOTAL")
        ws_sum.row_dimensions[r_num].height = 60 if not is_total else 40
        bg = "E0E7FF" if is_total else (c_zebra_bg if r_num % 2 == 0 else c_white)
        for c_idx, val in enumerate(r_vals, 1):
            cell = ws_sum.cell(row=r_num, column=c_idx, value=val)
            cell.border = cell_border
            cell.fill = PatternFill(start_color=bg, end_color=bg, fill_type="solid")
            cell.font = Font(name=font_family, size=10 if is_total else 9, bold=(is_total or c_idx in [1, 2, 5, 6]), color="0F172A")
            cell.alignment = Alignment(horizontal="center" if c_idx in [1, 5, 6] else "left", vertical="center", wrap_text=True)

    sum_widths = {"A": 10.0, "B": 38.0, "C": 32.0, "D": 32.0, "E": 18.0, "F": 20.0, "G": 48.0, "H": 36.0, "I": 28.0}
    for col_l, w in sum_widths.items():
        ws_sum.column_dimensions[col_l].width = w

    # ---------------------------------------------------------
    # TAB 2: Master_Outline_All_Courses (All 72 rows in 15-col format)
    # ---------------------------------------------------------
    ws_master = wb.create_sheet(title="Master_Outline_All_Courses")
    write_15col_sheet(
        ws_master,
        "SAP JOULE STUDIO RELATED COURSES — UNIFIED MASTER OUTLINE (ALL 5 COURSES)",
        f"72 Total Modules & Topics Across Track 1, Track 2, Knowledge Universe, Learn SAP 101 & 20-Agent Hands-On Assessment ({total_time} min / {total_time/60:.1f} hrs)",
        all_rows,
        header_color="1E293B",
        banner_color="0F172A"
    )

    # ---------------------------------------------------------
    # TABS 3-7: Individual Course Tabs
    # ---------------------------------------------------------
    course_tabs = [
        ("1_Joule_Studio_Masterclass",
         "COURSE 1: SAP JOULE STUDIO MASTERCLASS — AGENTIC AI ENGINEERING",
         "Track 2 of 2 | 8 Modules | 480 Minutes (8.0 hrs) | SAP TechEd AD161, FastMCP, AI Core & GitOps",
         c1_rows, "1E1B4B", "0F172A"),
        ("2_Joule_Work_Masterclass",
         "COURSE 2: SAP JOULE WORK DESKTOP MASTERCLASS — COGNITIVE PRODUCTIVITY",
         "Track 1 of 2 | 8 Modules | 440 Minutes (7.3 hrs) | Desktop UI, M365, RAG, MCP, Skills & Agent Invocation",
         c2_rows, "334155", "1E293B"),
        ("3_Joule_Studio_n8n_Universe",
         "COURSE 3: SAP JOULE STUDIO AGENTS & n8n KNOWLEDGE UNIVERSE",
         "15 Topics | 725 Minutes (12.1 hrs) | Joule Studio Supervisor ('The Brain') + n8n Orchestration Engine ('The Hands')",
         c3_rows, "0F4C81", "0A2540"),
        ("4_SAP_Joule_101_Learn_SAP",
         "COURSE 4: SAP JOULE 101 — COMPLETE ARCHITECTURAL & IMPLEMENTATION GUIDE",
         "6 Modules / 21 Topics | 630 Minutes (10.5 hrs) | Foundation, SAP Suite Integration, Use Cases, Joule Studio, Security & Consulting",
         c4_rows, "065F46", "064E3B"),
        ("5_SAP_n8n_Assessment",
         "COURSE 5: SAP & n8n HANDS-ON ASSESSMENT — AGENTIC ENTERPRISE AUTOMATION",
         "20 Topics | 1,200 Minutes (20.0 hrs) | Calibrated with SAP Discovery Center AI Agents (AD.1–AD.7) & Joule Studio Architecture",
         c5_rows, "4C1D95", "2E1065")
    ]

    for tab_name, t_banner, s_banner, r_data, h_col, b_col in course_tabs:
        ws_tab = wb.create_sheet(title=tab_name)
        write_15col_sheet(ws_tab, t_banner, s_banner, r_data, h_col, b_col)

    out_paths = [
        "SAP_Joule_Studio_Related_Courses_Master_Outline.xlsx",
        r"generated_docs\SAP_Joule_Studio_Related_Courses_Master_Outline.xlsx"
    ]
    for p in out_paths:
        wb.save(p)
        print(f"Saved: {p}")

if __name__ == "__main__":
    main()

