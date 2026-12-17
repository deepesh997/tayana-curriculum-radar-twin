# Requirement Document: Microsoft AI Builder Hands-On Course
## Topic 10: Mini Capstone – Intelligent Business Automation Solution

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 10 - Mini Capstone: Intelligent Business Automation |
| **Course** | Microsoft AI Builder Hands-on for Power Automate - Level 1 |
| **Target Audience** | Business Automation Engineer / Citizen Developer / Functional Consultant |
| **Version** | 1.0 |
| **Status** | Approved |
| **Release Date** | September 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
Design, build, and deploy an end-to-end, multi-model **Enterprise Intelligent Business Process Automation (BPA)** solution. The system acts as an autonomous digital back-office worker that ingests incoming customer and vendor communications via an Outlook mailbox, uses **AI Builder Category Classification** to determine document intent, branches execution dynamically to **Invoice Processing** or **Generative AI GPT Prompts** (`Run a prompt`), enforces mathematical validation within a resilient **Try-Catch Scope**, triggers **Teams Adaptive Card Approvals**, logs transactions into **Microsoft Dataverse**, and dispatches branded email confirmations.

#### 2.2 Learning Scope
* **In Scope:**
  * Multi-model cognitive orchestration: Category Classification + Invoice Processing + GPT Prompts.
  * Enterprise resilient design: `Scope: Try`, `Scope: Catch`, and `Scope: Finally`.
  * Dynamic routing using Switch controls based on predicted category.
  * Generative AI draft response generation using the AI Builder **Run a prompt** action card.
  * Interactive Teams Adaptive Cards for human-in-the-loop exception handling.
  * Structured Dataverse queue logging with run IDs and masked audit fields.
  * Complete solution packaging and export for enterprise ALM.
* **Out of Scope:**
  * Custom SAP ERP RFC connector configuration.

---

### 3. Prerequisites
* Power Platform Developer sandbox with Dataverse database.
* Trained Category Classification model (from Topic 4).
* Prebuilt Invoice Processing model and AI Builder GPT Prompt model enabled.
* Microsoft Teams team with an approvals channel.

---

### 4. Business Requirements Document (BRD)

| ID | Business Requirement | Business Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-1001** | Unified Cognitive Back-Office | Enterprises receive mixed communications (invoices, support tickets, RFQs) into shared mailboxes and need automated triage. | Critical |
| **BRD-1002** | Zero-Crash Fault Tolerance | Any failure in OCR, database, or network calls must be trapped in a Catch scope without flow failure. | Critical |
| **BRD-1003** | End-to-End Audit Compliance | All transactions must write queue status (`Received`, `Validated`, `Approved`, `Failed`) to Dataverse. | High |

---

### 5. Product Requirements Document (PRD)

| ID | Product Requirement | User Value | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-1001** | Intent-Driven Multi-Model Dispatch | Directs invoices to extraction and inquiries to generative AI draft reply flows. | High |
| **PRD-1002** | Resilient Scope Pattern | Captures errors and sends rich diagnostic alert cards to DevOps Teams channels. | High |
| **PRD-1003** | Generative AI Prompt Drafts | Automatically drafts professional email responses for general customer inquiries. | High |

---

### 6. Software Requirements Specification (SRS)

#### 6.1 Functional Requirements
* **FR-1001:** Trigger: *When a new email arrives in a shared mailbox (V3)*.
* **FR-1002:** Container: `Scope: Try` encloses all primary extraction and business logic.
* **FR-1003:** Classify intent using AI Builder *Classify text into categories with your custom model*.
* **FR-1004:** If `Category = 'Invoice'`, invoke *Extract information from invoices*, validate math, and check approval threshold ($> \$5,000$).
* **FR-1005:** If `Category = 'Inquiry'`, invoke AI Builder *Run a prompt* to draft an automated response.
* **FR-1006:** Container: `Scope: Catch` configures Run-After (`has failed`, `has timed out`) to log errors to Dataverse dead-letter table.
* **FR-1007:** Container: `Scope: Finally` configures Run-After (`is successful`, `is skipped`, `has failed`) to dispatch transaction summary.

#### 6.2 Non-Functional Requirements
* **NFR-1001 (Resiliency):** 100% of runtime errors must be caught by `Scope: Catch` without leaving transactions unrecorded.
* **NFR-1002 (Security):** Secure inputs/outputs must be enabled across all AI Builder cards.