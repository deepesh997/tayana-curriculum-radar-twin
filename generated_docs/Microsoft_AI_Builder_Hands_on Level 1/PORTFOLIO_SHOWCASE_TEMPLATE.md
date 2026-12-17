# 💼 Microsoft AI Builder & Power Automate Portfolio Showcase

> **Professional Project Showcase & Certification Evidence Template**  
> *Use this document to summarize and present the 10 hands-on enterprise automation solutions built throughout the Microsoft AI Builder Level 1 Course.*

---

## 👤 Candidate Profile

| Field | Candidate Information |
| :--- | :--- |
| **Full Name** | [Enter Candidate Full Name] |
| **Professional Role** | Business Automation Engineer / Citizen Developer / Functional Consultant |
| **Organization / Institution** | [Enter Organization or Training Academy] |
| **Power Platform Environment** | Microsoft Developer / Sandbox Tenant |
| **Completion Date** | [Enter Date of Completion] |
| **Verification Status** | All 10 Hands-On Modules Verified & Tested |

---

## 🚀 Executive Portfolio Summary

This portfolio documents 10 production-grade AI-powered business automations developed using **Microsoft AI Builder** and **Microsoft Power Automate Cloud Flows**. Solutions incorporate prebuilt and custom machine learning models, structured Dataverse database schemas, Human-in-the-Loop approval cards, and fault-tolerant Try-Catch exception architectures.

---

## 📋 Comprehensive Project Matrix

| Project | Solution Name | AI Builder Model Used | Trigger & Data Connectors | Business Impact & Metrics |
| :---: | :--- | :--- | :--- | :--- |
| **01** | First AI Builder Cloud Flow | Prebuilt Sentiment Analysis / OCR | Manual / Instant Button $\rightarrow$ AI Builder $\rightarrow$ Email notification | Automated rapid cognitive text evaluation in under 2 seconds. |
| **02** | Accounts Payable Invoice Extractor | Prebuilt Invoice Processing | OneDrive / Email Attachment $\rightarrow$ AI Builder $\rightarrow$ SharePoint / Excel | 85% reduction in manual data entry time for vendor bill intake. |
| **03** | Custom PO Document Processor | Custom Form Processing (Trained on 5+ samples) | SharePoint Library $\rightarrow$ Custom Model $\rightarrow$ Dataverse PO Table | Automated structured table and field extraction from non-standard vendor forms. |
| **04** | Email Support Ticket Classifier | Custom Category Classification | Outlook Shared Mailbox $\rightarrow$ Custom Classifier $\rightarrow$ Teams / CRM | Instant automated routing of customer emails to specialized support queues. |
| **05** | Legal Contract Entity Extractor | Prebuilt & Custom Entity Extraction | OneDrive Contract Upload $\rightarrow$ Entity Model $\rightarrow$ Dataverse Contract Table | Automated extraction of key execution dates, liability terms, and governing laws. |
| **06** | Customer Churn Risk Predictor | Binary Prediction Model | Dataverse Scheduled / Instant $\rightarrow$ Predict Model $\rightarrow$ Teams Account Alert | Proactive retention alerts dispatched when churn probability exceeds 75%. |
| **07** | Inventory Stock Object Detector | Custom Object Detection (15+ tagged images) | Mobile / SharePoint Upload $\rightarrow$ Vision Model $\rightarrow$ Dataverse Stock Log | Automated visual inventory count and missing PPE safety compliance auditing. |
| **08** | High-Value Invoice Approval Flow | Invoice Processing + Approvals | Email Attachment $\rightarrow$ Invoice Model $\rightarrow$ Teams Adaptive Card $\rightarrow$ ERP | Financial compliance guardrail routing invoices $> \$5,000$ to managers. |
| **09** | Intelligent Document Management | Invoice / Receipt + Text Recognition | SharePoint Folder Monitor $\rightarrow$ AI Processing $\rightarrow$ Dynamic Rename $\rightarrow$ Archive | Automated file naming, OCR metadata tagging, and Dataverse auditing. |
| **10** | Enterprise Cognitive Capstone | Category Classification + Invoice Model + GPT Prompt | Ingestion Mailbox $\rightarrow$ Classifier $\rightarrow$ Switch Routing $\rightarrow$ Try-Catch $\rightarrow$ ERP | Full end-to-end multi-model cognitive enterprise orchestrator. |

---

## 🔍 Detailed Capstone Project Evidence (Hands-On 10)

### 1. Architectural Diagram
```
[ Incoming Multi-Format Inbound Email ]
                │
                ▼
[ AI Builder Category Classification ]
                │
    ┌───────────┴───────────┐
    ▼                       ▼
[ INVOICE ]             [ GENERAL INQUIRY ]
    │                       │
    ▼                       ▼
[ Process Invoices ]    [ Run a Prompt (GPT) ]
    │                       │
    ▼                       ▼
[ Validate Math ]       [ Draft Response ]
    │                       │
    ▼                       ▼
[ Teams Approval ]      [ Update Dataverse ]
```

### 2. Key Verification Metrics
* **Straight-Through Processing (STP) Rate:** 82% of standard invoices processed with zero human touch.
* **Exception Routing SLA:** 100% of invoices with confidence scores $< 0.85$ or totals $> \$5,000$ successfully intercepted by Teams Adaptive Cards.
* **Audit Compliance:** 100% of transactions logged with execution timestamps, run IDs, and masked PII data in Microsoft Dataverse.