# Requirement Document: Microsoft Copilot Studio Hands-On Course (Level 2)
## Topic 10: Enterprise Agentic AI Capstone Solution

---

### 1. Document Control
| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 10 - Enterprise Agentic AI Capstone Solution |
| **Course** | Microsoft Copilot Studio Hands-on – Level 2 |
| **Target Role** | Business Automation Engineer / AI Solution Architect / Functional Consultant |
| **Version** | 2.0 |
| **Status** | Approved |
| **Last Updated** | September 2026 |

---

### 2. Objectives & Scope

#### 2.1 Module Objective
The objective of this capstone module is to architect, build, package, and deploy a production-ready **Enterprise Agentic AI Solution** that unifies the capabilities mastered across Topics 1 through 9. The capstone demonstrates a **Hierarchical Multi-Agent Architecture**: an autonomous **Master Concierge Agent** orchestrates intent routing across specialized **Child Agents** (ITSM Agent, HR Lifecycle Agent, Sales Assistant, Procurement Agent), backed by **Power Automate**, **AI Builder**, **Microsoft Dataverse**, **SharePoint RAG**, **Microsoft Teams**, and **Graph APIs**, encapsulated within an enterprise Application Lifecycle Management (ALM) solution.

#### 2.2 Project Scope
* **In Scope:**
  * Engineering a Master Dispatcher Agent with Generative Orchestration and Child Agent delegation.
  * Integrating all 4 core business micro-services (ITSM ticketing, HR PTO/Offboarding, Sales Quoting, Procurement Budgets).
  * Enforcing enterprise governance: Entra ID SSO, document security trimming, and DLP policy compliance.
  * Solution packaging in Power Apps (`Copilot_Studio_HandsOn_L2`) with managed environment variables and connection references.
  * Deploying to Microsoft Teams with Application Insights telemetry tracking.
* **Out of Scope:**
  * Production tenant-to-tenant migration (demonstrated via solution export/import verification).

---

### 3. Business Requirements Document (BRD)

| ID | Business Requirement | Business Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-1001** | **Single Enterprise Digital Front Door** | Maintaining multiple disparate chatbots confuses employees. A unified digital front door delivers 100% operational service discoverability. | Critical |
| **BRD-1002** | **Autonomous Context Switching** | Users frequently shift context (e.g. checking PTO, then ordering a laptop, then checking procurement budget). The agent must maintain memory without crashing. | Critical |
| **BRD-1003** | **Production ALM & Environment Decoupling** | Hardcoding URLs and connection IDs prevents promoting solutions across Dev, Test, and Prod. Environment variables ensure pipeline portability. | High |

---

### 4. Product Requirements Document (PRD)

| ID | Feature Name | Product Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-1001** | **Master Multi-Agent Orchestrator** | Master Copilot uses generative tool selection to delegate tasks to child topics or flows based on semantic intent. | Critical |
| **PRD-1002** | **Unified Solution Packaging** | All tables, flows, connectors, and agent assets are packaged in `Copilot_Studio_HandsOn_L2`. | High |
| **PRD-1003** | **Enterprise Telemetry Dashboard** | Real-time session analytics track resolution rate, CSAT, and escalation volume. | High |

---

### 5. Software Requirements Specification (SRS)

#### 5.1 Functional Requirements
* **FR-1001:** Master Agent evaluates user intent:
  * Hardware/Software/Password -> Routes to Topic 1 ITSM Logic.
  * PTO/Benefits/Onboarding -> Routes to Topic 2 HR Logic.
  * Pricing/Quotes/Demos -> Routes to Topic 4 Sales Logic.
  * Invoices/Receipts -> Routes to Topic 5 IDP Logic.
  * Requisitions/Budgets -> Routes to Topic 8 Procurement Logic.
* **FR-1002:** Unmatched enterprise queries automatically fall back to Topic 6 Grounded RAG over corporate SharePoint.
