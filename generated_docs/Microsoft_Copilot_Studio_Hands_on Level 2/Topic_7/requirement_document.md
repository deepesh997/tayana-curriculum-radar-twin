# Requirement Document: Microsoft Copilot Studio Hands-On Course (Level 2)
## Topic 7: Multi-Channel Customer Engagement Copilot

---

### 1. Document Control
| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 7 - Multi-Channel Customer Engagement Copilot |
| **Course** | Microsoft Copilot Studio Hands-on – Level 2 |
| **Target Role** | Business Automation Engineer / AI Solution Architect / Functional Consultant |
| **Version** | 2.0 |
| **Status** | Approved |
| **Last Updated** | September 2026 |

---

### 2. Objectives & Scope

#### 2.1 Module Objective
The objective of this module is to architect, configure, and deploy a **Multi-Channel Customer Engagement Copilot** that seamlessly services users across **Microsoft Teams**, **Web Chat (Custom Canvas / Direct Line)**, and **Mobile Portals**. Learners configure channel-specific response behavior, inspect runtime channel variables (`System.User.Channel`), maintain persistent conversation session context across channels using **Microsoft Dataverse**, and synchronize customer profile data.

#### 2.2 Project Scope
* **In Scope:**
  * Channel publishing to Microsoft Teams and custom Web Chat.
  * Conditional conversational branching based on client channel identity (`System.User.Channel`).
  * Persisting user conversational context and active state across sessions into Dataverse `User_Channel_Session` table.
  * Responsive UI rendering (Full Adaptive Card v1.5 on Teams vs lightweight cards / quick-replies on Web Chat).
  * Custom web canvas CSS and security token exchange via Direct Line.
* **Out of Scope:**
  * SMS telephony gateways (Twilio / Azure Communication Services SMS).
  * Apple Messages for Business direct channel approval.

---

### 3. Business Requirements Document (BRD)

| ID | Business Requirement | Business Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-701** | **Omni-Channel Continuity** | Customers start conversations on public web chat and later continue inside Microsoft Teams. Session persistence prevents customers from restarting inquiries. | High |
| **BRD-702** | **Channel-Adaptive UI Presentation** | Rich interactive Adaptive Cards render beautifully in Teams but can break on constrained mobile web views. Adapting UI per channel guarantees optimal UX. | High |
| **BRD-703** | **Secure Channel Token Exchange** | Direct Line web chat must not expose secret keys in client-side HTML. Implementing secure token exchange prevents unauthorized bot impersonation. | Critical |

---

### 4. Product Requirements Document (PRD)

| ID | Feature Name | Product Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-701** | **Channel Context Inspector** | The agent must evaluate `System.User.Channel` and personalize greetings (e.g. *"Welcome to Contoso Teams Hub"* vs *"Welcome to Contoso Web Chat"*). | High |
| **PRD-702** | **Session State Persistence** | Flow records conversation state (UserEmail, LastActiveTopic, PendingStep) in Dataverse so returning users can resume where they left off. | High |
| **PRD-703** | **Teams Channel Deployment** | Agent is published and packaged for organization-wide deployment in the Microsoft Teams App Catalog. | High |

---

### 5. Software Requirements Specification (SRS)

#### 5.1 Functional Requirements
* **FR-701:** The agent inspects `System.User.Channel`:
  * If value contains `msteams`: Render rich Adaptive Card with multi-input fields.
  * If value contains `directline` or `web`: Render concise text prompt with suggested choice buttons.
* **FR-702:** Flow `Sync_Channel_Session_Flow` creates/updates Dataverse row `contoso_channel_session` with `ChannelType`, `LastInteraction`, and `SessionMemoryJSON`.
