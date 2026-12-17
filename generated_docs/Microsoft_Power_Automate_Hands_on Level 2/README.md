# 🎓 Microsoft Power Automate Hands-on – Level 2 (Advanced Enterprise Workflows)

> **Intermediate & Advanced Cloud Automation Course & Enterprise Solutions Portfolio**  
> *Master enterprise-grade workflow orchestration, Microsoft Dataverse relational database modeling, AI Builder cognitive services, resilient error handling (Scope Try/Catch/Finally), and automated event-driven architectures across 10 production-grade business scenarios.*

---

## 🧭 Executive Curriculum Overview

Welcome to the **Microsoft Power Automate Hands-on Course (Level 2)**. While Level 1 focused on fundamental single-trigger flows and simple linear actions, **Level 2 elevates learners to the tier of Business Automation Engineer and Power Platform Functional Consultant**.

In this advanced course, you will engineer 10 robust, event-driven enterprise workflow systems. Every scenario integrates **Microsoft Dataverse** for high-throughput relational data persistence, implements **Scope Try/Catch/Finally** blocks with idempotent retry mechanics, interfaces with external APIs and webhooks, and incorporates **AI Builder cognitive intelligence**.

All 10 workflows and 25 Dataverse database entities have been authored, tested, and packaged into the standard Power Platform solution package **`Aish_1_0_0_2`** (Publisher prefix: `crd6a_`), available for direct import into any Microsoft Power Platform sandbox environment.

### 📦 Solution Package & Quick Links
* **Importable Solution Archive:** [Aish_1_0_0_2.zip](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Power_Automate_Hands_on%20Level%202/Aish_1_0_0_2.zip) *(or [Microsoft_Power_Automate_Hands_on_Level_2_Solution.zip](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Power_Automate_Hands_on%20Level%202/Microsoft_Power_Automate_Hands_on_Level_2_Solution.zip))*
* **Unzipped Solution Source:** [Solution/](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Power_Automate_Hands_on%20Level%202/Solution) *(includes `customizations.xml`, `solution.xml`, and `Workflows/*.json`)*
* **Course Curriculum Tracker:** [Level 2 Tracker (Excel)](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Power_Automate_Hands_on%20Level%202/Microsoft_Power_Automate_Hands_on_Level_2_Tracker.xlsx) | [CSV](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Power_Automate_Hands_on%20Level%202/Microsoft_Power_Automate_Hands_on_Tracker.csv) | [TSV](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Power_Automate_Hands_on%20Level%202/Microsoft_Power_Automate_Hands_on_Tracker.tsv)
* **Portfolio Showcase Template:** [PORTFOLIO_SHOWCASE_TEMPLATE.md](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Power_Automate_Hands_on%20Level%202/PORTFOLIO_SHOWCASE_TEMPLATE.md)

---

## 🎯 Target Audience & Prerequisites

### Target Audience
* **Business Automation Engineers:** Building fault-tolerant, high-volume automated business operations across Microsoft 365, Azure, and Dataverse.
* **Power Platform Developers & Consultants:** Architecting solution-aware flows with custom publishers, relational schemas, and ALM compliance.
* **Citizen Developers & Power Users:** Upgrading from basic desktop/cloud scripts to enterprise-grade parent-child architectures and API orchestrations.
* **DevOps, FinOps & SecOps Analysts:** Automating real-time alerts, incident escalations, cost threshold monitoring, and GitHub CI/CD webhooks.

### Prerequisites
* Completion of **Microsoft Power Automate Hands-on Level 1** (or verified equivalent experience).
* Active Microsoft 365 tenant with Power Automate Premium user/flow license.
* Access to a dedicated Microsoft Power Platform Developer or Sandbox Environment with Microsoft Dataverse database provisioned.
* Active trial license for **AI Builder** (for Topic 1 AI support classification and sentiment analysis).
* Standard connectors configured: Microsoft Dataverse, Office 365 Outlook, Microsoft Teams, OneDrive for Business, and HTTP with Microsoft Entra ID.

---

## 🗺️ Hands-On Project Catalog & Cognitive Architecture

The curriculum consists of 10 comprehensive hands-on modules designed around realistic enterprise challenges:

| # | Topic Title | Core Power Automate Flow | Primary Dataverse Entities (`crd6a_...`) | Core Integrations & Architectural Mechanics |
| :---: | :--- | :--- | :--- | :--- |
| **Topic 1** | [Real-Time AI Support & Knowledge Operations](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Power_Automate_Hands_on%20Level%202/Topic_1) | `AISupportQueuePipeline` | `crd6a_supportticket`<br>`crd6a_knowledgebasearticle`<br>`crd6a_aisupportaudit` | Outlook V3 trigger, AI Builder Sentiment Analysis & Pretrained Text Classification, Dataverse OData filters, in-memory draft reply composition, manager approval emails. |
| **Topic 2** | [Real-Time Cloud Cost & Resource Monitoring](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Power_Automate_Hands_on%20Level%202/Topic_2) | `CloudCostMonitoringPipeline` | `crd6a_dailycloudcosts`<br>`crd6a_finopsalertlog` | Recurrence daily schedule (13:30 UTC), HTTP cloud metrics ingestion, rolling average calculations, cost anomaly evaluation ($> $500 or $> $150 deviation), Teams Adaptive Cards. |
| **Topic 3** | [E-Commerce Order & Fulfillment Platform](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Power_Automate_Hands_on%20Level%202/Topic_3) | `ECommerceOrderProcessor` | `crd6a_productinventory`<br>`crd6a_orderaudit`<br>`crd6a_fulfillments` | HTTP Request Webhook, JSON schema validation, Dataverse inventory deduction (`StockQuantity >= Quantity`), automated tracking ID generation, customer confirmation emails. |
| **Topic 4** | [Real-Time Fraud & Transaction Monitoring](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Power_Automate_Hands_on%20Level%202/Topic_4) | `FraudMonitoringPipeline` | `crd6a_fraudriskprofile`<br>`crd6a_transactionledger`<br>`crd6a_fraudalertlog` | Real-time transaction webhook, multi-factor risk scoring (geo-mismatch, velocity limit breach), automated card transaction blocking, SecOps Teams security incident alerts. |
| **Topic 5** | [Real-Time GitHub Engineering Operations](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Power_Automate_Hands_on%20Level%202/Topic_5) | `GitHubOpsPipeline` | `crd6a_devopsroster`<br>`crd6a_githubauditlogs`<br>`crd6a_githubopsaudit` | GitHub webhook ingestion, `x-github-event` header extraction, Switch branching (`pull_request`, `release`, `issues`), engineer workload ledger tracking, DevSecOps compliance logs. |
| **Topic 6** | [Real-Time Production Incident Management](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Power_Automate_Hands_on%20Level%202/Topic_6) | `ProductionIncidentPipeline` | `crd6a_productionincident`<br>`crd6a_incidentescalationaudit` | SRE monitoring webhook, severity classification (P1 Critical vs P2-P4), primary on-call engineer assignment, Teams war-room broadcast, automated SLA timeout countdown. |
| **Topic 7** | [Real-Time Logistics Shipment Tracking](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Power_Automate_Hands_on%20Level%202/Topic_7) | `LogisticsTrackingPipeline` | `crd6a_logisticsshipment`<br>`crd6a_shipmentexceptionaudit` | Carrier status webhook, OData shipment lookup, timestamp delay calculation (`ticks()` difference), shipment status updates (`Delayed` vs `On Time`), customer delay notifications. |
| **Topic 8** | [Real-Time Payment Failure & Recovery System](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Power_Automate_Hands_on%20Level%202/Topic_8) | `PaymentRecoveryPipeline` | `crd6a_failedtransaction`<br>`crd6a_paymentrecoveryaudit` | Gateway failure webhook, initial failure logging, Until loop retry engine (max 3 retries with exponential backoff), payment recovery auditing, Teams account manager escalation. |
| **Topic 9** | [Real-Time Price & Competitor Intelligence](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Power_Automate_Hands_on%20Level%202/Topic_9) | `PriceIntelligencePipeline` | `crd6a_productcatalog`<br>`crd6a_competitorpricehistory`<br>`crd6a_priceintelligencealert` | Recurrence hourly schedule, product catalog batch scan, external competitor REST API querying, deviation percentage calculation, margin protection alerts when competitor undercuts. |
| **Topic 10** | [Real-Time SaaS Subscription & Usage Monitoring](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Power_Automate_Hands_on%20Level%202/Topic_10) | `SaaSUsageMonitoringPipeline` | `crd6a_saassubscription`<br>`crd6a_usageoverageaudit` | Recurrence daily schedule, active subscription querying, metered usage API extraction, tier quota limit evaluation, automated overage warning dispatches and account suspension. |

---

## 🗄️ Microsoft Dataverse Schema Architecture

The solution uses 25 custom Dataverse tables under the publisher prefix `crd6a_`. All choice columns utilize standardized integer OptionSets:

```mermaid
erDiagram
    SUPPORT_TICKET ||--o{ SUPPORT_AUDIT : "logs AI triage"
    KNOWLEDGE_BASE ||--o{ SUPPORT_TICKET : "provides answers"
    DAILY_CLOUD_COSTS ||--o{ FINOPS_ALERT : "triggers alerts"
    PRODUCT_INVENTORY ||--o{ ORDER_AUDIT : "reserves stock"
    ORDER_AUDIT ||--o{ FULFILLMENT : "tracks dispatch"
    FRAUD_RISK_PROFILE ||--o{ TRANSACTION_LEDGER : "evaluates risk"
    TRANSACTION_LEDGER ||--o{ FRAUD_ALERT : "records alerts"
    DEVOPS_ROSTER ||--o{ GITHUB_OPS_AUDIT : "tracks workload"
    GITHUB_AUDIT_LOGS ||--o{ GITHUB_OPS_AUDIT : "records events"
    PRODUCTION_INCIDENT ||--o{ INCIDENT_AUDIT : "escalates P1"
    LOGISTICS_SHIPMENT ||--o{ SHIPMENT_AUDIT : "logs delays"
    FAILED_TRANSACTION ||--o{ RECOVERY_AUDIT : "retries charge"
    PRODUCT_CATALOG ||--o{ COMPETITOR_HISTORY : "compares prices"
    COMPETITOR_HISTORY ||--o{ PRICE_ALERT : "flags undercutting"
    SAAS_SUBSCRIPTION ||--o{ USAGE_AUDIT : "monitors quota"
```

### Key Dataverse Choice Codes Reference
* **Ticket Status (`crd6a_supportticket_crd6a_ticketstatus`):** `New` (878550000), `Drafted` (878550001), `Resolved` (878550002)
* **Incident Severity (`crd6a_productionincident_crd6a_severity`):** `P1` (878550000), `P2` (878550001), `P3` (878550002), `P4` (878550003)
* **Transaction Status (`crd6a_transactionledger_crd6a_transactionstatus`):** `Approved` (878550000), `Flagged` (878550001), `Blocked` (878550002)
* **Shipment Status (`crd6a_logisticsshipment_crd6a_currentstatus`):** `In Transit` (878550000), `Delayed` (878550001), `Out for Delivery` (878550002), `Delivered` (878550003), `Escalated` (878550004)
* **Order Fulfillment Status (`crd6a_orderaudit_crd6a_fulfillmentstatus`):** `Success` (878550000), `Out of Stock` (878550001), `Payment Failed` (878550002), `System Error` (878550003)
* **Payment Recovery Status (`crd6a_failedtransaction_crd6a_transactionstatus`):** `Failed` (878550000), `Retrying` (878550001), `Recovered` (878550002), `Abandoned` (878550003)

---

## 🚀 How to Import & Run the Working Solution

### Step 1: Download or Locate the Solution Archive
* Use the included zip package: `generated_docs/Microsoft_Power_Automate_Hands_on Level 2/Aish_1_0_0_2.zip`.

### Step 2: Import into Power Apps Maker Portal
1. Navigate to [make.powerautomate.com](https://make.powerautomate.com) or [make.powerapps.com](https://make.powerapps.com).
2. Select your designated **Developer or Sandbox Environment**.
3. In the left navigation bar, click on **Solutions** ➔ click **Import solution** in the command bar.
4. Click **Browse**, select `Aish_1_0_0_2.zip`, and click **Next**.
5. Review the Solution Details (Solution Name: `Aish`, Version: `1.0.0.2`, Publisher: `Aishwarya / crd6a`).
6. Click **Next** to proceed to Connection References:
   * **Microsoft Dataverse:** Select your active Dataverse connection.
   * **Office 365 Outlook:** Select your user mailbox connection.
   * **Microsoft Teams:** Select your Teams connection.
   * **OneDrive for Business:** Select your personal/work OneDrive connection.
7. Click **Import** and wait for the green notification banner: *"Solution 'Aish' imported successfully."*

### Step 3: Verify Flows & Database Tables
1. Open the **Aish** solution.
2. Verify all **25 Dataverse Tables** are populated under the `crd6a_` prefix.
3. Open the **Cloud flows** tab to view the 10 imported pipelines.
4. Turn on each flow and verify trigger endpoints or recurrence timers.

---

## 📊 Course Completion & Assessment Scoring Rubric

Each candidate must execute all 10 hands-on modules and submit their test evidence using the [PORTFOLIO_SHOWCASE_TEMPLATE.md](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Power_Automate_Hands_on%20Level%202/PORTFOLIO_SHOWCASE_TEMPLATE.md).

| Evaluation Criteria | Weight | Description |
| :--- | :---: | :--- |
| **Workflow Architecture & Logic** | 30% | Correct use of triggers, JSON parsing, OData filters, branching, loops, and in-memory expressions. |
| **Dataverse Modeling & Integrity** | 25% | Proper schema definitions, publisher prefixes (`crd6a_`), relationships, OptionSet codes, and audit logs. |
| **Exception Handling & Resilience** | 20% | Proper configuration of Scope Try/Catch blocks, `runAfter` error routing, and OneDrive error log creation. |
| **Test Verification & Edge Cases** | 15% | Comprehensive test execution covering standard, failure, and edge cases with documented run histories. |
| **Portfolio Showcase & Presentation**| 10% | Fully completed portfolio document showcasing architecture diagrams, screenshots, and business outcomes. |

---

*Curriculum maintained under the direction of **Deepesh Jain** • Microsoft Power Platform Enterprise Solutions Group.*
