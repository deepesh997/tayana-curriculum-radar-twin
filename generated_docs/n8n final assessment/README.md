# n8n Full-Stack Enterprise Automation Engineering — Final Assessment
## Official 10-Project Enterprise Assessment Framework
### *Practical Certification Suite • Allocated Time: 4 Hours 30 Minutes (4.5 Hours) per Project*

---

### 🗺️ Master Assessment Directory & Project Index

| # | Project Code | Project Title | Difficulty | Required Upfront Toolchain | Specification Document |
| :-: | :--- | :--- | :---: | :--- | :--- |
| 📋 | `N8N-FIN-CHARTER` | **Master Assessment Charter & Evaluation Guide** | — | n8n, PostgreSQL, All Toolsets | [Open Master Charter](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/n8n%20final%20assessment/00_Master_Final_Assessment_Charter_and_Evaluation_Guide.md) |
| **01** | `N8N-FIN-PRJ-01` | **AI Recruitment & Talent Operations Platform** | Very Hard | n8n, PostgreSQL, OpenAI (Structured Outputs), Google Calendar API, Gmail/WhatsApp | [Open Project 01 Spec](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/n8n%20final%20assessment/Project_01_AI_Recruitment_and_Talent_Operations_Platform.md) |
| **02** | `N8N-FIN-PRJ-02` | **Autonomous Sales Intelligence & Lead Conversion** | Very Hard | n8n, PostgreSQL, Company Enrichment API, OpenAI / Claude, SendGrid, Slack | [Open Project 02 Spec](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/n8n%20final%20assessment/Project_02_Autonomous_Sales_Intelligence_and_Lead_Conversion.md) |
| **03** | `N8N-FIN-PRJ-03` | **AI Customer Support & Ticket Resolution Platform** | Very Hard | n8n, pgvector / Pinecone, OpenAI Embeddings + LLM, PostgreSQL, Zendesk Mock | [Open Project 03 Spec](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/n8n%20final%20assessment/Project_03_AI_Customer_Support_and_Ticket_Resolution.md) |
| **04** | `N8N-FIN-PRJ-04` | **Intelligent Invoice Processing & Finance Operations** | Very Hard | n8n, Extract from File (PDF), PostgreSQL, Fuzzy SKU Matcher, HITL Webhook | [Open Project 04 Spec](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/n8n%20final%20assessment/Project_04_Intelligent_Invoice_Processing_and_Finance_Operations.md) |
| **05** | `N8N-FIN-PRJ-05` | **Logistics Control Tower & Exception Management** | Very Hard | n8n, PostgreSQL, Transporter REST APIs, Luxon ETA Math, WhatsApp/Email | [Open Project 05 Spec](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/n8n%20final%20assessment/Project_05_Logistics_Control_Tower_and_Exception_Management.md) |
| **06** | `N8N-FIN-PRJ-06` | **Multi-Channel E-Commerce Operations Engine** | Hard | n8n, PostgreSQL (Inventory Mutex), Shopify/WooCommerce Webhook, Stripe, Slack | [Open Project 06 Spec](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/n8n%20final%20assessment/Project_06_Multi_Channel_Ecommerce_Operations_Engine.md) |
| **07** | `N8N-FIN-PRJ-07` | **Enterprise RFP & Proposal Intelligence System** | Very Hard | n8n, pgvector RAG, OpenAI / Claude, Document Parsers, Compliance Matrix Code Node | [Open Project 07 Spec](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/n8n%20final%20assessment/Project_07_Enterprise_RFP_and_Proposal_Intelligence_System.md) |
| **08** | `N8N-FIN-PRJ-08` | **AI Data Quality & Fraud Quarantine Gateway** | Very Hard | n8n, PostgreSQL (`pg_trgm`), Shannon Entropy Math, CIDR Subnet Parser, Slack/Form | [Open Project 08 Spec](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/n8n%20final%20assessment/Project_08_AI_Data_Quality_and_Fraud_Quarantine_Gateway.md) |
| **09** | `N8N-FIN-PRJ-09` | **Voice AI Appointment & Follow-Up Platform** | Very Hard | n8n, Retell AI / Vapi / Twilio Voice, Google Calendar API, PostgreSQL, SMS/WhatsApp | [Open Project 09 Spec](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/n8n%20final%20assessment/Project_09_Voice_AI_Appointment_and_Followup_Platform.md) |
| **10** | `N8N-FIN-PRJ-10` | **Enterprise Knowledge & Workflow Agent Platform** | Very Hard | n8n AI Agent Node, Vector Store Tool, PostgreSQL Tool, RBAC Filter, Slack/Teams Bot | [Open Project 10 Spec](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/n8n%20final%20assessment/Project_10_Enterprise_Knowledge_and_Workflow_Agent_Platform.md) |

---

### ⏱️ Key Parameters & Delivery Schedule

| Parameter | Specification |
| :--- | :--- |
| **Lead Evaluator & Director** | **Deepesh Jain** (Course Lead / Lead Evaluator) |
| **Target Candidate** | Associates completing n8n Hands-On Level 1 & Level 2 |
| **Allocated Practical Time** | **4 Hours 30 Minutes (4.5 Hours)** per assigned project (Strict Timebox) |
| **Oral Architecture Defense** | **15 Minutes** (Mandatory Live Code Walkthrough & Evaluator Grilling with Deepesh Jain) |
| **Passing Score Threshold** | Minimum **75.0 / 100.0 Points** (with 100% compliance across all 5 Zero-Tolerance Gates) |

---

### 🛠️ Upfront Mandatory Toolchain Summary

Candidates must ensure that all relevant tools from this list are configured and connected before initiating their build:
1. **n8n Workflow Engine (v1.40+):** Self-hosted Docker or n8n Cloud instance.
2. **PostgreSQL Relational Database:** Supabase, Neon, Railway, or local Docker container with extensions (`uuid-ossp`, `vector`, `pg_trgm`).
3. **AI / LLM APIs:** OpenAI API (`gpt-4o`, `gpt-4o-mini`, `text-embedding-3-small`) or Anthropic Claude API.
4. **Vector Store:** `pgvector` inside PostgreSQL, Pinecone, or Qdrant.
5. **Calendaring & Booking:** Google Calendar API (OAuth2) with live free/busy availability queries.
6. **Voice Telephony:** Retell AI, Vapi, or Twilio Voice API / Webhooks.
7. **Messaging & Notifications:** Gmail SMTP / SendGrid for HTML emails, WhatsApp Business API / Twilio SMS, and Slack Webhooks.
8. **Human-in-the-Loop (HITL) Interface:** n8n Form Trigger or Webhook Approval Callback nodes.

---

### 📦 Mandatory Candidate Submission Bundle

Each candidate must submit a standardized archive containing four core deliverables:
1. `workflow.json` — Production-ready, exportable n8n workflow.
2. `schema.sql` — Complete PostgreSQL database DDL script with tables, indexes, and constraints.
3. `test_evidence.pdf` (or `.md`) — Live execution proof for all 5 test scenarios, containing verifiable n8n Execution IDs and PostgreSQL record snapshots.
4. `defense_walkthrough.mp4` — 8–12 minute screen recording demonstrating live workflow execution, error recovery, and JavaScript Code node logic.

