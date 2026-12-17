# Requirement Document: Microsoft AI Builder Hands-On Course
## Topic 4: AI Email Classification Workflow

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 4 - AI Email Classification Workflow |
| **Course** | Microsoft AI Builder Hands-on for Power Automate - Level 1 |
| **Target Audience** | Business Automation Engineer / Citizen Developer / Functional Consultant |
| **Version** | 1.0 |
| **Status** | Approved |
| **Release Date** | September 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
Build an automated intelligent email triage solution that monitors an incoming shared Outlook mailbox, evaluates customer inquiry text using **AI Builder Category Classification** and **Sentiment Analysis**, and automatically routes tickets to dedicated departmental Teams channels (`Billing`, `Technical Support`, `Sales Inquiries`).

#### 2.2 Learning Scope
* **In Scope:**
  * Comparing Standard Prebuilt Categories versus Custom Trained Category Classification.
  * Preparing a balanced Dataverse training dataset (at least 10–20 samples per category).
  * Training and publishing a custom Category Classification model: `Customer Support Classifier`.
  * Building an automated cloud flow triggered on *When a new email arrives (V3)*.
  * Sanitizing HTML email body using *Html to text*.
  * Invoking AI Builder **Classify text into categories with your custom model**.
  * Combining sentiment analysis to detect high-urgency frustrated customers.
  * Routing to Microsoft Teams channels with an interactive Adaptive Card.
* **Out of Scope:**
  * Outbound AI draft email auto-sending without human oversight.

---

### 3. Prerequisites
* Power Platform Developer sandbox with Dataverse.
* Office 365 Outlook account with a shared mailbox or subfolder.
* Microsoft Teams team with channels: `#Support-Billing`, `#Support-Tech`, `#Support-Sales`.

---

### 4. Business Requirements Document (BRD)

| ID | Business Requirement | Business Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-401** | Automated Email Triage | Support agents spend 30% of their workday manually triaging and forwarding incoming emails. | Critical |
| **BRD-402** | Rapid Escalation of Frustrated Customers | Negative customer inquiries must be identified instantly to meet high-priority customer SLAs. | High |
| **BRD-403** | Auditable Support Logging | Every classified email must be tracked in Dataverse with category, sentiment, and confidence score. | High |

---

### 5. Product Requirements Document (PRD)

| ID | Product Requirement | User Value | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-401** | Multi-Category Routing | Automatically assigns incoming customer emails to `Billing`, `Technical Support`, or `Sales`. | High |
| **PRD-402** | Emotional Urgency Tagging | Identifies negative sentiment and prefixes Teams notifications with high-priority visual alerts. | High |
| **PRD-403** | Human-in-the-Loop Fallback | Low-confidence categorizations ($< 0.75$) route to a general manual triage queue. | Medium |

---

### 6. Software Requirements Specification (SRS)

#### 6.1 Functional Requirements
* **FR-401:** Trigger: Office 365 Outlook *When a new email arrives (V3)* monitoring `Inbox`.
* **FR-402:** Clean email HTML content using *Html to text*.
* **FR-403:** Call AI Builder *Classify text into categories with your custom model* (`Customer Support Classifier`).
* **FR-404:** Call AI Builder *Analyze sentiment of text with the prebuilt model*.
* **FR-405:** Switch on predicted category:
  * Case `Billing` $ightarrow$ Post Adaptive Card to `#Support-Billing`.
  * Case `Technical` $ightarrow$ Post Adaptive Card to `#Support-Tech`.
  * Case `Sales` $ightarrow$ Post Adaptive Card to `#Support-Sales`.
  * Default $ightarrow$ Post to `#Support-General-Triage`.

#### 6.2 Non-Functional Requirements
* **NFR-401 (Accuracy):** Category classification confidence must exceed $0.80$ on common inquiry phrasing.
* **NFR-402 (Latency):** Total triage from email arrival to Teams alert must complete in $< 5$ seconds.