# Requirement Document: Microsoft Power Automate Hands-On Course
## Level 2 - Topic 1: Real-Time AI Support & Knowledge Operations Platform

---

> [!NOTE]
> **Working Solution & Workflow Reference**:
> This topic is fully implemented and tested in the Power Platform solution package **`Aish_1_0_0_2`**.
> * Solution Archive: [Aish_1_0_0_2.zip](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Power_Automate_Hands_on%20Level%202/Aish_1_0_0_2.zip)
> * Workflow JSON: [Solution/Workflows/AISupportQueuePipeline*.json](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Power_Automate_Hands_on%20Level%202/Solution/Workflows)
> * Publisher Prefix: `crd6a_`

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Level 2 - Real-Time AI Support & Knowledge Operations Platform |
| **Course** | Microsoft Power Automate Hands-on - Level 2 (Intermediate) |
| **Target Audience** | Business Analyst / Automation Engineer / Power Platform Developer / Integration Engineer |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | August 22, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The objective of this module is to guide trainees through designing and implementing a cognitive **AI Support & Knowledge Operations Platform** in Power Automate. Trainees will develop a solution-aware cloud flow triggered by incoming customer support emails (Outlook trigger) that extracts email bodies, analyzes text parameters using AI Builder (predicting sentiment scores and content classifications), inserts ticket records into an operational Microsoft Dataverse environment, queries matching help guides from a Microsoft Dataverse knowledge base, drafts automated support replies in-memory, updates ticket records, writes audit logs to Microsoft Dataverse, and routes the draft response via email to an operations manager for review.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Pre-creating the OneDrive folder `/PowerAutomateWork/Support/SyncLogs/` to log error trace files.
    *   Triggering the flow dynamically using the Outlook **When a new email arrives** trigger on filter subjects.
    *   Ingesting email bodies and sender variables.
    *   Integrating AI Builder **Analyze sentiment** and **Classify text** action cards.
    *   Provisioning two Microsoft Dataverse tables: `crd6a_supportticket` (incoming issues) and `crd6a_knowledgebasearticle` (resolved guides).
    *   Querying the knowledge base table using OData filters on the classified `Category` variable.
    *   Drafting responsive support emails in-memory using Compose concatenation expressions.
    *   Executing Dataverse repository row updates to log draft bodies and toggle ticket statuses to `Drafted`.
    *   Creating audit logs in Dataverse table `crd6a_aisupportaudit` to track AI performance.
    *   Routing drafted emails to support leads via standard Outlook email connectors.
    *   Integrating Try/Catch scopes to log run exceptions.
*   **Out of Scope:**
    *   Building active training pipelines for AI Builder custom models inside the flow.
    *   Sending automatic email replies directly to customers without human agent review.

---

### 3. Target Audience Requirements (Pre-requisites)
*   Successful completion of the **Microsoft Power Automate Hands-on - Level 1** course.
*   An active M365 developer account with Power Automate Premium, OneDrive, and Teams.
*   Access to an active Microsoft Dataverse environment.
*   Active trial license provisioned for **AI Builder** inside the testing environment sandbox.

---

### 4. Business Requirements Document (BRD)

| ID | Business Requirement | Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-001** | Real-Time Ticket Registration | Support requests must register in tickets databases instantly to track queue sizes. | High |
| **BRD-002** | Automated Cognitive Audit | Email content must pass through AI sentiment and category analyzers to prioritize angry users. | High |
| **BRD-003** | Auto-Retrieval of Help Guides | The system must fetch relevant documentation from knowledge tables based on categorized issues. | High |
| **BRD-004** | Draft Response Generation | Auto-drafted replies must update ticket rows to save support engineers drafting time. | High |
| **BRD-005** | Agent Approval Loop | Draft replies must route to operations leads for approval before delivery to customers. | High |

---

### 5. Product Requirements Document (PRD)

| ID | Product Requirement | User Value | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-001** | Email Ingest Trigger | Starts processing instantly when customer support requests arrive. | High |
| **PRD-002** | Cognitive AI Integrations | Analyzes sentiment states and categorizes text parameters. | High |
| **PRD-003** | Roster Query Connector | Pulls matching guide strings from central databases via OData filters. | High |
| **PRD-004** | Draft Approvals System | Routes constructed draft templates to staff inbox endpoints. | High |

---

### 6. Software Requirements Specification (SRS)

#### 6.1 Functional Requirements

| ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **FR-001** | Email Trigger | The flow shall trigger on incoming messages sent to a support inbox. | High |
| **FR-002** | Sentiment Analysis | The flow shall evaluate body text to classify sentiment as positive, neutral, or negative. | High |
| **FR-003** | Text Classification | The flow shall categorize content (e.g. `Billing`, `Technical`, `Account`). | High |
| **FR-004** | Dataverse Ticket Create | The flow shall insert rows to `crd6a_supportticket` with status `New`. | High |
| **FR-005** | KB Query | The flow shall query Dataverse table `crd6a_knowledgebasearticle` filtered by category. | High |
| **FR-006** | Draft Compose | The flow shall draft replies combining knowledge base documentation and customer names. | High |
| **FR-007** | Dataverse Ticket Update | The flow shall update the ticket status to `Drafted` and write the drafted body. | High |
| **FR-008** | Route for Approval | The flow shall email the draft template to the support lead for approval. | High |
| **FR-009** | Dataverse Log | The flow shall write audit rows (TicketID, Sentiment, Category) to Dataverse. | High |
| **FR-010** | Try-Catch Log | If database or AI calls fail, diagnostics must log to OneDrive logs files. | High |

#### 6.2 Non-Functional Requirements

| ID | Category | Requirement | Measurement |
| :--- | :--- | :--- | :--- |
| **NFR-001** | Performance | Email ingestion, AI analysis, Dataverse OData queries, and drafting must run under 10 seconds. | Flow run log |
| **NFR-002** | Reliability | If knowledge checks return no matching guides, the flow must output a generic fallback reply. | Condition check |
| **NFR-003** | Accuracy | Text classification categorization must match the Dataverse catalog columns exactly. | Dataverse OData filter query audit |

---

### 7. Technical Requirements

*   **TR-001 (Dataverse Table Schemas):**
    *   **Table 1: Support Queue Ledger (`crd6a_supportticket`)**

| Column Display Name | Schema / Logical Name | Data Type | Notes |
| :--- | :--- | :--- | :--- |
| **TicketID** | `crd6a_ticketid` | Single Line of Text | Dataverse primary attribute |
| **CustomerEmail** | `crd6a_customeremail` | Single Line of Text | Customer email address |
| **EmailSubject** | `crd6a_emailsubject` | Single Line of Text | Email subject line |
| **EmailBody** | `crd6a_emailbody` | Multiple Lines of Text | Support inquiry body |
| **Category** | `crd6a_category` | Single Line of Text | AI text classification |
| **Sentiment** | `crd6a_sentiment` | Single Line of Text | AI sentiment label |
| **DraftReply** | `crd6a_draftreply` | Multiple Lines of Text | Generated response text |
| **TicketStatus** | `crd6a_ticketstatus` | Choice | `New`, `Drafted`, `Resolved` |
| **CreatedDate** | `crd6a_createddate` | Date and Time | Ticket arrival timestamp |

    *   **Table 2: Knowledge Repository (`crd6a_knowledgebasearticle`)**

| Column Display Name | Schema / Logical Name | Data Type | Notes |
| :--- | :--- | :--- | :--- |
| **DocID** | `crd6a_docid` | Single Line of Text | KB article identifier |
| **Category** | `crd6a_category` | Single Line of Text | Topic category |
| **Keywords** | `crd6a_keywords` | Single Line of Text | Searchable tags |
| **DocContent** | `crd6a_doccontent` | Multiple Lines of Text | Resolution instructions |

    *   **Knowledge Base Seed Data:**

| DocID | Category | Keywords | DocContent |
| :--- | :--- | :--- | :--- |
| `KB-001` | Billing | refund, invoice, charge | For billing disputes, review the monthly invoice in the billing portal. |
| `KB-002` | Technical | login, password, error | To resolve login failures, clear browser cache and reset password. |
| `KB-003` | Account | profile, email, settings | To update account profile information, navigate to User Settings. |

*   **TR-002 (Dataverse Schema - `crd6a_aisupportaudit`):**
    *   Entity System Name: `crd6a_aisupportaudit`
    *   Columns: `crd6a_auditid` (PK, text), `crd6a_ticketid` (text), `crd6a_sentimentscore` (text), `crd6a_classificationcategory` (text), `crd6a_auditstatus` (Choice: `Processed`, `FallbackUsed`, `Error`).

*   **TR-003 (OData Dataverse Filter Query):**
    *   Filter query must use the lowercase column schema/logical name: `crd6a_category eq '@{first(outputs('CategorizeEmailContent')?['body/responsev2/predictionOutput/results'])?['type']}'` (Replace `crd6a_` with your environment publisher prefix).

*   **TR-004 (Auto-Drafting State Management & Concatenation Template):**
    *   State variable `varDraftResponse` stores the in-memory draft across branching conditions.
    *   Expression template:
        `concat('Hi Customer, regarding your ticket, here is documentation: ', outputs('GetKnowledgeContent'), ' Our team is reviewing this ticket.')`
    *   Record updates (`Update a row`) must map the Row ID to the entity primary GUID (`outputs('CreateSupportTicket')?['body/crd6a_supportticketid']`).

---

### 8. User Stories

| ID | User Story | Acceptance Criteria | Priority | Linked Req |
| :--- | :--- | :--- | :--- | :--- |
| **US-001** | As a Support Representative, I want incoming tickets registered in Dataverse immediately, so that we have a central ticket dashboard. | **Given** a new email, **When** parsed, **Then** a ticket is created in Dataverse status `New`. | High | `FR-001`, `FR-004` |
| **US-002** | As a Support Analyst, I want customer sentiments and categories checked by AI, so that high-priority/negative tickets are flagged. | **Given** email text, **When** analyzed, **Then** sentiment and category scores update in Dataverse and Dataverse. | High | `FR-002`, `FR-003`, `FR-009` |
| **US-003** | As a Support Lead, I want a draft reply routed to my inbox matching our KB articles, so that I can approve the response without drafting it myself. | **Given** a categorized ticket, **When** KB guide exists, **Then** Dataverse updates draft reply and emails it to me. | High | `FR-005`, `FR-006`, `FR-007`, `FR-008` |

---

### 9. Traceability Matrix

| Requirement Name | BRD Mapping | PRD Mapping | Functional Req | User Story |
| :--- | :--- | :--- | :--- | :--- |
| **Email Ingest Trigger** | `BRD-001` | `PRD-001` | `FR-001`           | `US-001` |
| **AI Builder APIs**       | `BRD-002` | `PRD-002` | `FR-002`, `FR-003` | `US-002` |
| **Dataverse Ticket Register**  | `BRD-001` | — | `FR-004`           | `US-001` |
| **OData KB Query**        | `BRD-003` | `PRD-003` | `FR-005`           | `US-003` |
| **In-Memory Draft Math**  | `BRD-004` | — | `FR-006`, `FR-007` | `US-003` |
| **Outlook Review Email**  | `BRD-005` | `PRD-004` | `FR-008`           | `US-003` |
| **Dataverse Ops logs**    | `BRD-002` | — | `FR-009`           | `US-002` |
| **OneDrive Crash Files** | `BRD-001` | — | `FR-010`           | — |

---

### 10. References
*   [AI Builder Text Classification action specifications](https://learn.microsoft.com/en-us/ai-builder/flow-text-classification)
*   [AI Builder Sentiment Analysis action specifications](https://learn.microsoft.com/en-us/ai-builder/flow-sentiment-analysis)
*   [Microsoft Dataverse Get rows (V2) pagination parameters](https://learn.microsoft.com/en-us/connectors/dataverse/#get-rows-(v2))
*   [Office 365 Outlook trigger and action rules](https://learn.microsoft.com/en-us/connectors/office365/)
