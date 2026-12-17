# Microsoft Copilot Studio Hands-On Course (Level 1)
## Master Curriculum, Documentation & Portfolio Showcase Guide

Welcome to the **Microsoft Copilot Studio Hands-On Level 1** training course. This course is engineered to build a rock-solid foundation for **Business Automation Engineers, Citizen Developers, and Functional Consultants** by developing practical, production-ready enterprise conversational AI agents.

Every topic is designed around real business solutions that integrate **conversational topics, Generative Answers (RAG), Power Automate cloud workflows, Microsoft Dataverse, and Microsoft 365 services (Teams, Outlook, SharePoint)**.

---

## 🛠️ Course Prerequisites & Environment Setup

To complete the hands-on labs in this course, trainees will need:
* A Windows, macOS, or Linux machine with an active internet connection.
* A modern web browser (Google Chrome or Microsoft Edge).
* A free **Microsoft Power Apps / Copilot Studio Developer Plan account** (or Microsoft 365 Developer sandbox) providing:
  * Access to `https://copilotstudio.microsoft.com/`
  * Microsoft Dataverse database capacity
  * Power Automate cloud flow runtime with premium actions in developer sandboxes
  * Microsoft Teams and Office 365 Outlook connectivity

---

## 📁 Sample Data & Turnkey Lab Assets

All sample datasets, policy handbooks, and JSON payloads required to complete the labs are pre-created in the [`sample_data/`](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Copilot_Studio_Hands_on%20Level%201/sample_data) directory:

| Asset Name | Target Topic | Description | Link |
| :--- | :--- | :--- | :--- |
| **`Contoso_Benefits_Handbook.txt`** | Topic 2 & Topic 10 | Complete 4-section employee benefits handbook covering dental, stipends, and leave. | [View Asset](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Copilot_Studio_Hands_on%20Level%201/sample_data/Contoso_Benefits_Handbook.txt) |
| **`Procurement_Policy.txt`** | Topic 7 | Enterprise purchasing SOP covering competitive RFP thresholds ($5k, $25k). | [View Asset](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Copilot_Studio_Hands_on%20Level%201/sample_data/Procurement_Policy.txt) |
| **`Corporate_Travel_Guidelines.txt`** | Topic 7 | Corporate travel policy with tier-1 city hotel lodging caps ($350/night for NYC/London). | [View Asset](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Copilot_Studio_Hands_on%20Level%201/sample_data/Corporate_Travel_Guidelines.txt) |
| **`leave_request_card.json`** | Topic 5 | Standalone Adaptive Card JSON schema (v1.5) with FactSet variable bindings. | [View Asset](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Copilot_Studio_Hands_on%20Level%201/sample_data/leave_request_card.json) |
| **`sample_leads.csv`** | Topic 9 | Sample BANT sales lead records to validate Dataverse table columns and scoring. | [View Asset](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Copilot_Studio_Hands_on%20Level%201/sample_data/sample_leads.csv) |

---

## 📚 Master Topic Index (Topics 1 to 10)

Each topic folder contains 4 core deliverables:
1. **Concept Guide (`concept_guide.md`):** Core technical concepts, mechanics, architectural Mermaid diagrams, and design best practices.
2. **Requirement Document (`requirement_document.md`):** Business requirements (BRD), product specs (PRD), functional/non-functional requirements (SRS), user stories with acceptance criteria, and traceability matrices.
3. **Implementation Plan (`implementation_plan.md`):** Complete click-by-click instructions, configuration parameters, and formulas.
4. **Test Plan (`test_plan.md`):** Preconditions, detailed test cases, validation steps, and expected results.

| # | Project Name | Requirement Document | Implementation Plan | Concept Guide | Test Plan | Primary Technical Focus |
| :---: | :--- | :---: | :---: | :---: | :---: | :--- |
| **01** | **Build Your First Employee Helpdesk Copilot** | [RD](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Copilot_Studio_Hands_on%20Level%201/Topic_1/requirement_document.md) | [IP](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Copilot_Studio_Hands_on%20Level%201/Topic_1/implementation_plan.md) | [CG](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Copilot_Studio_Hands_on%20Level%201/Topic_1/concept_guide.md) | [TP](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Copilot_Studio_Hands_on%20Level%201/Topic_1/test_plan.md) | Copilot Studio portal, System topics (Greeting, Fallback), Trigger phrases, Web demo publishing |
| **02** | **Knowledge-Based FAQ Copilot (Public Web & Files)** | [RD](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Copilot_Studio_Hands_on%20Level%201/Topic_2/requirement_document.md) | [IP](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Copilot_Studio_Hands_on%20Level%201/Topic_2/implementation_plan.md) | [CG](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Copilot_Studio_Hands_on%20Level%201/Topic_2/concept_guide.md) | [TP](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Copilot_Studio_Hands_on%20Level%201/Topic_2/test_plan.md) | Generative Answers (RAG), Uploaded PDFs, Public website URLs, Content moderation, Citations |
| **03** | **Customer Support Conversation Bot** | [RD](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Copilot_Studio_Hands_on%20Level%201/Topic_3/requirement_document.md) | [IP](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Copilot_Studio_Hands_on%20Level%201/Topic_3/implementation_plan.md) | [CG](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Copilot_Studio_Hands_on%20Level%201/Topic_3/concept_guide.md) | [TP](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Copilot_Studio_Hands_on%20Level%201/Topic_3/test_plan.md) | Multi-turn dialog, Slot-filling, Custom Closed List Entity with synonyms, Global variables, Escalation |
| **04** | **IT Service Desk Copilot with Power Automate** | [RD](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Copilot_Studio_Hands_on%20Level%201/Topic_4/requirement_document.md) | [IP](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Copilot_Studio_Hands_on%20Level%201/Topic_4/implementation_plan.md) | [CG](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Copilot_Studio_Hands_on%20Level%201/Topic_4/concept_guide.md) | [TP](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Copilot_Studio_Hands_on%20Level%201/Topic_4/test_plan.md) | "Call an action" node, Power Automate flow trigger/response, Variable contracts, Automated ticketing & emails |
| **05** | **Leave Request & HR Assistant with Adaptive Cards** | [RD](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Copilot_Studio_Hands_on%20Level%201/Topic_5/requirement_document.md) | [IP](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Copilot_Studio_Hands_on%20Level%201/Topic_5/implementation_plan.md) | [CG](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Copilot_Studio_Hands_on%20Level%201/Topic_5/concept_guide.md) | [TP](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Copilot_Studio_Hands_on%20Level%201/Topic_5/test_plan.md) | Date/time system entities, Power Fx date validation, Adaptive Cards JSON schema 1.5, Teams Approvals workflow |
| **06** | **Meeting Scheduler Copilot with Outlook 365** | [RD](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Copilot_Studio_Hands_on%20Level%201/Topic_6/requirement_document.md) | [IP](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Copilot_Studio_Hands_on%20Level%201/Topic_6/implementation_plan.md) | [CG](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Copilot_Studio_Hands_on%20Level%201/Topic_6/concept_guide.md) | [TP](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Copilot_Studio_Hands_on%20Level%201/Topic_6/test_plan.md) | Temporal entity parsing, Outlook 365 "Create event (V4)", Timezone logic, Auto-provisioned Teams links |
| **07** | **Enterprise SharePoint Document Search Assistant** | [RD](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Copilot_Studio_Hands_on%20Level%201/Topic_7/requirement_document.md) | [IP](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Copilot_Studio_Hands_on%20Level%201/Topic_7/implementation_plan.md) | [CG](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Copilot_Studio_Hands_on%20Level%201/Topic_7/concept_guide.md) | [TP](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Copilot_Studio_Hands_on%20Level%201/Topic_7/test_plan.md) | Authenticated SharePoint site grounding, Entra ID SSO, Document Security Trimming, Deep Word Online citations |
| **08** | **Employee Onboarding & Task Assistant** | [RD](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Copilot_Studio_Hands_on%20Level%201/Topic_8/requirement_document.md) | [IP](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Copilot_Studio_Hands_on%20Level%201/Topic_8/implementation_plan.md) | [CG](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Copilot_Studio_Hands_on%20Level%201/Topic_8/concept_guide.md) | [TP](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Copilot_Studio_Hands_on%20Level%201/Topic_8/test_plan.md) | Modular topic redirection ("Go to another topic"), Departmental branching, Automated milestone task provisioning |
| **09** | **Sales Inquiry & Lead Qualification Copilot** | [RD](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Copilot_Studio_Hands_on%20Level%201/Topic_9/requirement_document.md) | [IP](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Copilot_Studio_Hands_on%20Level%201/Topic_9/implementation_plan.md) | [CG](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Copilot_Studio_Hands_on%20Level%201/Topic_9/concept_guide.md) | [TP](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Copilot_Studio_Hands_on%20Level%201/Topic_9/test_plan.md) | Inbound BANT sales qualification, Algorithmic lead tier scoring (HOT vs Standard), Microsoft Dataverse row insertion |
| **10** | **Enterprise Self-Service AI Assistant (Capstone)** | [RD](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Copilot_Studio_Hands_on%20Level%201/Topic_10/requirement_document.md) | [IP](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Copilot_Studio_Hands_on%20Level%201/Topic_10/implementation_plan.md) | [CG](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Copilot_Studio_Hands_on%20Level%201/Topic_10/concept_guide.md) | [TP](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Copilot_Studio_Hands_on%20Level%201/Topic_10/test_plan.md) | Unified enterprise assistant, Multi-topic orchestration, RAG fallback, Microsoft Teams deployment, Analytics & CSAT |

---

## 💼 Professional Portfolio Showcase Template

A complete, ready-to-use template for presenting these 10 projects on GitHub, LinkedIn, or personal portfolio sites is available in **[`PORTFOLIO_SHOWCASE_TEMPLATE.md`](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Copilot_Studio_Hands_on%20Level%201/PORTFOLIO_SHOWCASE_TEMPLATE.md)**.

### Core Resume Competencies Demonstrated
By completing this curriculum, candidates can credibly claim the following professional competencies:
* **Microsoft Copilot Studio:** Agent provisioning, system & custom topic authoring, trigger phrase optimization, slot-filling, and fallback governance.
* **Retrieval-Augmented Generation (RAG):** Grounding LLMs on unstructured enterprise knowledge (SharePoint, PDFs, Web), citation validation, and content moderation controls.
* **Workflow Automation (Power Automate):** Building solution-aware instant cloud flows, handling strongly typed input/output variable contracts, and automating notifications.
* **Human-in-the-Loop Governance:** Implementing multi-channel manager approvals inside Microsoft Teams using Adaptive Cards.
* **Enterprise Data Integration:** Reading and persisting CRM lead records directly into Microsoft Dataverse relational tables.
* **Application Lifecycle Management (ALM):** Solution packaging, environment decoupling, and multi-channel distribution (Teams and Web).
