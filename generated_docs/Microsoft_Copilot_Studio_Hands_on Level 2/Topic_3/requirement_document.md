# Requirement Document: Microsoft Copilot Studio Hands-On Course (Level 2)
## Topic 3: AI-Powered Customer Support Agent

---

### 1. Document Control
| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 3 - AI-Powered Customer Support Agent |
| **Course** | Microsoft Copilot Studio Hands-on – Level 2 |
| **Target Role** | Business Automation Engineer / AI Solution Architect / Functional Consultant |
| **Version** | 2.0 |
| **Status** | Approved |
| **Last Updated** | September 2026 |

---

### 2. Objectives & Scope

#### 2.1 Module Objective
The objective of this module is to construct an advanced, **AI-Powered Customer Support Agent** that combines intent classification, Generative Answers RAG, cognitive sentiment analysis, dynamic escalation routing, and conversational audit logging in **Microsoft Dataverse**.

#### 2.2 Project Scope
* **In Scope:**
  * Intent classification and categorization using Copilot Studio Generative Orchestration.
  * Sentiment evaluation using AI Builder prebuilt Sentiment Analysis model.
  * Dynamic escalation routing: Frustrated/Angry customers are immediately routed to human agents via Microsoft Teams escalation webhooks with complete conversation summaries.
  * Persisting full conversation transcripts and telemetry in a custom Dataverse `Support_Conversation_Log` table.
  * Automated email confirmation delivery via Office 365 Outlook.
* **Out of Scope:**
  * Telephony PSTN voice IVR routing (focused on digital omnichannel chat).
  * Direct credit card refunds (mocked via support workflow approvals).

---

### 3. Business Requirements Document (BRD)

| ID | Business Requirement | Business Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-301** | **Automated Sentiment-Driven Escalation** | Dissatisfied customers churn when forced to repeat issues to automated bots. Detecting negative sentiment and auto-escalating with context retains at-risk accounts. | Critical |
| **BRD-302** | **Continuous Conversation Auditability** | Enterprise compliance requires full audit trails of AI agent interactions, citations delivered, and user satisfaction ratings. | High |
| **BRD-303** | **Zero-Handoff Context Loss** | When escalating to human agents, the live agent must receive a structured summary so the customer does not have to repeat their issue. | High |

---

### 4. Product Requirements Document (PRD)

| ID | Feature Name | Product Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-301** | **Cognitive Sentiment Gate** | The agent must evaluate user input using AI Builder Sentiment Analysis. If sentiment is `Negative` (<0.3 score), it triggers the escalation path. | High |
| **PRD-302** | **Dataverse Transcript Logger** | The agent must invoke a cloud flow to write the conversation session ID, user email, sentiment, and resolution status to Dataverse. | High |
| **PRD-303** | **Teams Live Agent Escalation Card** | The flow must post an Adaptive Card into the Tier-2 Support Teams channel containing customer details, sentiment score, and issue history. | High |

---

### 5. Software Requirements Specification (SRS)

#### 5.1 Functional Requirements
* **FR-301:** The agent shall analyze incoming message text using `Predict (AI Builder Sentiment Analysis)`.
* **FR-302:** If Sentiment is `Positive` or `Neutral`, the copilot attempts resolution via Generative Answers or transactional topics.
* **FR-303:** If Sentiment is `Negative`, the copilot triggers `Topic: Escalate_To_Human`:
  * Solicits user phone number.
  * Invokes `Log_Customer_Interaction_Flow`.
  * Dispatches Teams Adaptive Card to `#support-escalations`.
* **FR-304:** Flow shall insert a row into `contoso_supportconversationlogs` with columns: `SessionID`, `UserEmail`, `SentimentTag`, `TranscriptSummary`, `EscalatedFlag`.
