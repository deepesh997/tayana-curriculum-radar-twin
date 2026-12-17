# Microsoft Copilot Studio Hands-On Course (Level 2)
## Enterprise AI Agent Architecture, Multi-System Orchestration & Production Deployment

Welcome to the **Microsoft Copilot Studio Hands-On Level 2** master training curriculum. This course is engineered for **Business Automation Engineers, AI Solution Architects, and Functional Consultants** who are ready to advance beyond introductory conversational bots and build complex, enterprise-grade cognitive agents.

In Level 2, learners engineer production-ready autonomous and semi-autonomous AI agents capable of orchestrating complex business processes across **Microsoft Dataverse, Power Automate, AI Builder, Microsoft Graph API, Microsoft 365 services (Teams, Outlook, SharePoint), and external REST APIs / enterprise SaaS platforms (ServiceNow, CRM, ERP)**.

---

## 🛠️ Course Prerequisites & Enterprise Architecture Setup

To successfully complete the hands-on projects in this course, learners will require:
* A Windows, macOS, or Linux workstation with modern web browsers (Google Chrome or Microsoft Edge).
* A **Microsoft Power Apps / Copilot Studio Developer Plan** tenant or enterprise sandbox environment providing:
  * Microsoft Copilot Studio authoring environment (https://copilotstudio.microsoft.com/)
  * Microsoft Dataverse database with custom table creation privileges
  * Power Automate cloud flow authoring with Premium connectors enabled
  * AI Builder credit capacity (trial or commercial sandbox)
  * Microsoft Teams and Office 365 Outlook connectivity
  * Microsoft Entra ID permissions to test Single Sign-On (SSO) and delegated application permissions
* Access to Power Platform Solutions: All projects must be developed inside the dedicated course solution:
  `	ext
  Solution Name: Copilot_Studio_HandsOn_L2
  Publisher: Contoso_Enterprise_Architecture
  Prefix: contoso_
  `

---

## 📁 Sample Data & Enterprise Lab Assets

All sample datasets, schemas, and payloads are located in the [sample_data/](sample_data/) directory:

| Asset Name | Target Topics | Format | Description & Enterprise Purpose |
| :--- | :--- | :---: | :--- |
| **sample_itsm_catalog.json** | Topic 1 | JSON | Hierarchical catalog containing hardware, software, and access tiers with approval flags and cost ratings. |
| **sample_employee_lifecycle.csv** | Topic 2 & Topic 10 | CSV | Relational personnel records tracking onboarding milestones, leave balances, assigned equipment, and managers. |
| **sample_product_pricing.csv** | Topic 4 | CSV | Enterprise product pricing matrix with SKU tiers, minimum order quantities, and tiered discount structures. |
| **sample_invoice_payload.json** | Topic 5 | JSON | Structured output payload extracted by AI Builder Invoice Processing model with confidence scores and table items. |
| **sample_procurement_budgets.csv** | Topic 8 | CSV | Cost center budget ledgers tracking allocated, committed, actual, and available departmental spend. |
| **sample_vendor_registry.csv** | Topic 8 & Topic 10 | CSV | Compliance-vetted vendor directory with tax IDs, payment terms (Net 30/60), and operational risk ratings. |
| **procurement_purchase_order_card.json**| Topic 8 | JSON | Interactive Adaptive Card (v1.5) with input validation, multi-select choice sets, and submission contracts. |
| **it_service_request_card.json** | Topic 1 | JSON | Dynamic Adaptive Card for submitting multi-tier IT support incidents, hardware requests, and priority tiers. |

---

## 📚 Master Topic Index (Topics 1 to 10)

Each topic folder adheres to the strict **4-Document Deliverable Standard**:
1. **Concept Guide (concept_guide.md):** Core technical concepts, mechanics, architectural Mermaid sequence diagrams, and design best practices.
2. **Requirement Document (
equirement_document.md):** Business requirements (BRD), product specs (PRD), functional/non-functional requirements (SRS), user stories with acceptance criteria, and traceability matrices.
3. **Implementation Plan (implementation_plan.md):** Complete click-by-click instructions, configuration parameters, and formulas.
4. **Test Plan (	est_plan.md):** Preconditions, detailed test cases, validation steps, and expected results.

| # | Project Name | Requirement Document | Implementation Plan | Concept Guide | Test Plan | Primary Technical & Architectural Focus |
| :---: | :--- | :---: | :---: | :---: | :---: | :--- |
| **01** | **Enterprise IT Service Management Copilot** | [RD](Topic_1/requirement_document.md) | [IP](Topic_1/implementation_plan.md) | [CG](Topic_1/concept_guide.md) | [TP](Topic_1/test_plan.md) | Self-service password resets, hardware provisioning, incident routing, ServiceNow / Lists integration, Scope try/catch error handling. |
| **02** | **HR Employee Lifecycle Copilot** | [RD](Topic_2/requirement_document.md) | [IP](Topic_2/implementation_plan.md) | [CG](Topic_2/concept_guide.md) | [TP](Topic_2/test_plan.md) | End-to-end employee lifecycle, onboarding milestones, leave accrual lookup in Dataverse, policy RAG, automated exit offboarding. |
| **03** | **AI-Powered Customer Support Agent** | [RD](Topic_3/requirement_document.md) | [IP](Topic_3/implementation_plan.md) | [CG](Topic_3/concept_guide.md) | [TP](Topic_3/test_plan.md) | Request categorization, generative grounding, sentiment analysis escalation, Dataverse conversation audit logging, Teams alerts. |
| **04** | **Intelligent Sales Assistant Copilot** | [RD](Topic_4/requirement_document.md) | [IP](Topic_4/implementation_plan.md) | [CG](Topic_4/concept_guide.md) | [TP](Topic_4/test_plan.md) | Inbound BANT qualification, CRM record lookups, dynamic pricing calculation, calendar scheduling via Graph, automated PDF quote creation. |
| **05** | **Intelligent Document Processing Copilot** | [RD](Topic_5/requirement_document.md) | [IP](Topic_5/implementation_plan.md) | [CG](Topic_5/concept_guide.md) | [TP](Topic_5/test_plan.md) | Chat attachment intake, AI Builder Document Processing execution, field validation, Dataverse document storage, Teams manager approvals. |
| **06** | **Enterprise Knowledge Assistant with RAG** | [RD](Topic_6/requirement_document.md) | [IP](Topic_6/implementation_plan.md) | [CG](Topic_6/concept_guide.md) | [TP](Topic_6/test_plan.md) | Multi-source enterprise RAG (SharePoint, Dataverse, PDFs), Entra ID SSO authentication, document security trimming, citation formatting. |
| **07** | **Multi-Channel Customer Engagement Copilot** | [RD](Topic_7/requirement_document.md) | [IP](Topic_7/implementation_plan.md) | [CG](Topic_7/concept_guide.md) | [TP](Topic_7/test_plan.md) | Cross-channel deployment (Teams, Web Chat, Mobile), channel context variables (System.User.Channel), state persistence, backend synchronization. |
| **08** | **Procurement & Purchase Request Copilot** | [RD](Topic_8/requirement_document.md) | [IP](Topic_8/implementation_plan.md) | [CG](Topic_8/concept_guide.md) | [TP](Topic_8/test_plan.md) | PO requisition intake, real-time budget ledger checks in Dataverse, vendor compliance validation, multi-stage approval flows in Power Automate. |
| **09** | **Enterprise AI Agent with Plugins & External APIs** | [RD](Topic_9/requirement_document.md) | [IP](Topic_9/implementation_plan.md) | [CG](Topic_9/concept_guide.md) | [TP](Topic_9/test_plan.md) | Custom OpenAPI connectors, Microsoft Graph API integration (/me, /manager), dynamic tool execution via Generative Orchestration (ReAct). |
| **10** | **Enterprise Agentic AI Capstone Solution** | [RD](Topic_10/requirement_document.md) | [IP](Topic_10/implementation_plan.md) | [CG](Topic_10/concept_guide.md) | [TP](Topic_10/test_plan.md) | Production-ready multi-agent architecture, master agent dispatching to domain child agents, full ALM solution packaging, monitoring & telemetry. |

---

## 💼 Professional Portfolio Showcase & Career Competencies

A complete, ready-to-use template for presenting these 10 projects on GitHub, LinkedIn, or personal portfolio sites is available in **[PORTFOLIO_SHOWCASE_TEMPLATE.md](PORTFOLIO_SHOWCASE_TEMPLATE.md)**.

### Core Level 2 Competencies Demonstrated:
* **Advanced Conversational AI:** Generative Orchestration, autonomous ReAct loops, multi-agent delegation, and custom system prompt engineering.
* **Cognitive AI Integration:** Calling prebuilt and custom AI Builder models (Document Processing, Category Classification, Sentiment Analysis).
* **Enterprise Data Integration:** Complex relational queries in Microsoft Dataverse, OData filtering, transactional record creation, and relational lookups.
* **Resilient Workflow Automation:** Chaining Power Automate cloud flows with Scope blocks (Try/Catch/Finally), exponential backoff retries, and strongly typed JSON schemas.
* **Security, Identity & Governance:** Entra ID SSO authentication, Document Security Trimming on SharePoint Online, Data Loss Prevention (DLP) compliance, and ALM solution packaging.
