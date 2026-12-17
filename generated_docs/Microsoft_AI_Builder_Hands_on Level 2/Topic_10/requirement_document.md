# Requirement Document: Microsoft AI Builder Level 2
## Topic 10: AI-Powered Enterprise Service Request Portal

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 10 - AI Enterprise Service Request Portal |
| **Course** | Microsoft AI Builder Hands-on for Power Automate - Level 2 |
| **Target Audience** | Business Automation Engineer / Citizen Developer / Functional Consultant |
| **Version** | 2.0 |
| **Status** | Approved |
| **Release Date** | September 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
Design, construct, and operationalize a comprehensive **Enterprise Service Request Orchestrator** that acts as an autonomous digital service desk. The solution ingests employee and customer service requests via **Microsoft Forms** or shared email mailboxes, classifies requests using **AI Builder Custom Category Classification**, extracts business assets and urgency indicators using **Entity Extraction**, invokes **Generative AI GPT Prompts** (`Run a prompt`) to draft contextual troubleshooting resolutions and policy responses, enforces resilient fault tolerance via a 3-tier **Try-Catch Scope architecture**, triggers **Microsoft Teams Adaptive Card Approvals**, maintains full lifecycle state in **Microsoft Dataverse**, and dispatches branded email updates across the request lifecycle.

#### 2.2 Learning Scope
* **In Scope:**
  * Ingesting multi-channel service requests from Microsoft Forms and Office 365 Outlook.
  * Enterprise resilient container architecture: `Scope: Try`, `Scope: Catch`, and `Scope: Finally`.
  * Chaining Model 1: **Classify text into categories with your custom model** (`Hardware IT`, `HR Benefits`, `Facilities`).
  * Chaining Model 2: **Extract entities from text with the prebuilt model** (Extracting asset tags, dates, and locations).
  * Chaining Model 3: **Run a prompt** (Azure OpenAI GPT prompt template generating immediate self-service troubleshooting steps).
  * Multi-stage approvals: Dispatching Teams Adaptive Cards for requests requiring hardware purchase ($> \$500$) or leave authorization.
  * State management: Relational lifecycle logging in Dataverse table `cr001_EnterpriseServiceRequests` (`Submitted`, `Classified`, `Pending Approval`, `Approved`, `Resolved`, `Failed`).
  * Exception handling: Capturing runtime errors in `Scope: Catch` and posting diagnostic alerts to `#Automation-DevOps`.
* **Out of Scope:**
  * Third-party ServiceNow bidirectional REST API sync.

---

### 3. Prerequisites
* Power Platform Developer sandbox with Microsoft Dataverse.
* Custom Category Classification model (`Customer Support Classifier`).
* Prebuilt Entity Extraction model and AI Builder GPT Prompt model enabled.
* Microsoft Forms survey titled `Enterprise Employee Service Portal`.
* Microsoft Teams team with support and DevOps channels.

---

### 4. Business Requirements Document (BRD)

| ID | Business Requirement | Business Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-1001** | Unified Service Intake | Employees submit requests across multiple channels; an autonomous orchestrator must centralize and triage all tickets. | Critical |
| **BRD-1002** | Instant AI Self-Service | Routine policy questions and common troubleshooting inquiries must receive instant AI-drafted guidance. | Critical |
| **BRD-1003** | Zero-Crash Fault Tolerance | Any failure in cognitive services or database connections must be trapped in a Catch scope without silent flow crashes. | Critical |
| **BRD-1004** | Complete Lifecycle Auditability | Request state, approver identity, execution timestamps, and failure diagnostics must be permanently logged in Dataverse. | High |

---

### 5. Product Requirements Document (PRD)

| ID | Product Requirement | User Value | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-1001** | Multi-Model Cognitive Suite | Seamlessly chains Classification, Entity Extraction, and Generative GPT Prompts. | High |
| **PRD-1002** | Interactive Teams Approval Card | Department managers can approve asset procurements directly within their Teams chat. | High |
| **PRD-1003** | Automated Status Notifications | Keeps employees informed at every stage from submission to resolution. | High |

---

### 6. Software Requirements Specification (SRS)

#### 6.1 Functional Requirements
* **FR-1001:** Trigger: Microsoft Forms *When a new response is submitted*.
* **FR-1002:** Container: `Scope: Try` encloses all primary classification and business logic.
* **FR-1003:** AI Builder *Classify text into categories with your custom model* predicts category.
* **FR-1004:** AI Builder *Extract entities from text with the prebuilt model* extracts entities.
* **FR-1005:** AI Builder *Run a prompt* generates instant resolution draft.
* **FR-1006:** If request involves hardware purchase $> 500$, trigger Teams Adaptive Card approval.
* **FR-1007:** Container: `Scope: Catch` (Run-After: `has failed`, `has timed out`) logs error in Dataverse and alerts DevOps in Teams.
* **FR-1008:** Container: `Scope: Finally` closes transaction log and timestamps completion.

#### 6.2 Non-Functional Requirements
* **NFR-1001 (Resiliency):** 100% of runtime exceptions must be caught by `Scope: Catch` with zero unhandled flow failures.
* **NFR-1002 (Security):** Secure Inputs and Secure Outputs enabled across all cognitive actions.