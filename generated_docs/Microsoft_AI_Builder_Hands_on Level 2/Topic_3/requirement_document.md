# Requirement Document: Microsoft AI Builder Level 2
## Topic 3: Customer Support Ticket Automation

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 3 - Customer Support Ticket Automation |
| **Course** | Microsoft AI Builder Hands-on for Power Automate - Level 2 |
| **Target Audience** | Business Automation Engineer / Citizen Developer / Functional Consultant |
| **Version** | 2.0 |
| **Status** | Approved |
| **Release Date** | September 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
Build an intermediate **Omnichannel Support Triage Orchestrator** that intercepts customer emails from an Outlook shared mailbox, sanitizes text, chains three distinct AI models (**Custom Category Classification**, **Sentiment Analysis**, and **Entity Extraction**), calculates a composite dynamic ticket priority (`Urgent`, `High`, `Standard`), creates a relational support ticket in Microsoft Dataverse, and routes the ticket payload to the appropriate departmental Microsoft Teams channel with SLA tracking.

#### 2.2 Learning Scope
* **In Scope:**
  * Ingesting emails via Office 365 Outlook *When a new email arrives (V3)*.
  * Sanitizing HTML email content with *Html to text*.
  * Chaining Model 1: **Custom Category Classification** (`Billing`, `Technical`, `Sales`).
  * Chaining Model 2: **Sentiment Analysis** (Detecting emotional distress and urgency).
  * Chaining Model 3: **Entity Extraction** (Extracting customer names, dates, and account numbers).
  * Computing composite ticket priority using Power Automate WDL expressions:
    * If `Sentiment == 'Negative'`, Priority $\leftarrow$ `Urgent` (1-hour response SLA).
    * If `Category == 'Technical'` and `Sentiment == 'Neutral'`, Priority $\leftarrow$ `High`.
    * Otherwise, Priority $\leftarrow$ `Standard`.
  * Creating ticket records in Dataverse table `cr001_SupportTickets`.
  * Dispatching dynamic Teams notifications to `#Support-Billing`, `#Support-Tech`, or `#Support-Sales`.
* **Out of Scope:**
  * Voice call telephony transcription.

---

### 3. Prerequisites
* Power Platform Developer sandbox with Microsoft Dataverse.
* Pre-trained Category Classification model (`Customer Support Classifier`).
* Office 365 Outlook shared mailbox.
* Microsoft Teams team with support channels.

---

### 4. Business Requirements Document (BRD)

| ID | Business Requirement | Business Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-301** | Zero-Touch Ticket Creation | Eliminate manual triage delays by converting customer emails into structured tickets within 5 seconds of arrival. | Critical |
| **BRD-302** | Emotional Distress Fast-Tracking | Frustrated customers must be flagged as `Urgent` to meet rigorous customer retention SLAs. | Critical |
| **BRD-303** | Specialized Departmental Routing | Technical bugs must go straight to engineering support; invoice disputes must route to billing. | High |

---

### 5. Product Requirements Document (PRD)

| ID | Product Requirement | User Value | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-301** | Multi-Model Cognitive Extraction | Combines intent, emotion, and entity recognition into a single cohesive payload. | High |
| **PRD-302** | Dynamic Priority Matrix | Automatically calculates ticket SLA severity based on sentiment probability scores. | High |
| **PRD-303** | Channel-Specific Alert Cards | Delivers actionable Teams cards enabling agents to claim tickets with a single click. | High |

---

### 6. Software Requirements Specification (SRS)

#### 6.1 Functional Requirements
* **FR-301:** Trigger on new email arrival in `support@contoso.com`.
* **FR-302:** Execute *Html to text* to clean email markup.
* **FR-303:** Execute AI Builder *Classify text into categories with your custom model*.
* **FR-304:** Execute AI Builder *Analyze sentiment of text with the prebuilt model*.
* **FR-305:** Execute AI Builder *Extract entities from text with the prebuilt model*.
* **FR-306:** Insert row into Dataverse table `cr001_SupportTickets`:
  * `Title` $\leftarrow$ Email Subject
  * `CustomerEmail` $\leftarrow$ Sender
  * `Category` $\leftarrow$ Classification
  * `Sentiment` $\leftarrow$ Sentiment
  * `Priority` $\leftarrow$ Calculated SLA Priority
* **FR-307:** Switch on `Category` $ightarrow$ Post formatted card to matching Teams channel.

#### 6.2 Non-Functional Requirements
* **NFR-301 (Latency):** Total multi-model execution and ticket dispatch must complete in $< 6$ seconds.
* **NFR-302 (Privacy):** Customer emails and extracted entities must be masked in flow run histories.