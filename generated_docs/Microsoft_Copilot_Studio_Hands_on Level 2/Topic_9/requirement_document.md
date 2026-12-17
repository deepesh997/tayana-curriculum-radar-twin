# Requirement Document: Microsoft Copilot Studio Hands-On Course (Level 2)
## Topic 9: Enterprise AI Agent with Plugins & External APIs

---

### 1. Document Control
| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 9 - Enterprise AI Agent with Plugins & External APIs |
| **Course** | Microsoft Copilot Studio Hands-on – Level 2 |
| **Target Role** | Business Automation Engineer / AI Solution Architect / Functional Consultant |
| **Version** | 2.0 |
| **Status** | Approved |
| **Last Updated** | September 2026 |

---

### 2. Objectives & Scope

#### 2.1 Module Objective
The objective of this module is to extend a Microsoft Copilot Studio agent into an autonomous transactional system by integrating **Plugins**, **Custom OpenAPI Connectors**, **Microsoft Graph REST APIs**, and **Model Context Protocol (MCP)** tool calling. Learners configure **Generative Orchestration**, author OpenAPI 3.0 tool manifests, execute delegated Graph API calls (`/v1.0/me/directReports`, `/v1.0/me/manager`), and enforce OAuth 2.0 security boundaries.

#### 2.2 Project Scope
* **In Scope:**
  * Authoring a Custom Connector using an OpenAPI 3.0 JSON specification.
  * Connecting to Microsoft Graph API endpoints using delegated Entra ID authentication.
  * Enabling Generative Orchestration (ReAct reasoning loop) for autonomous tool selection without hardcoded trigger phrases.
  * Authoring semantic parameter descriptions to guide the orchestrator's function-calling logic.
  * Handling REST API pagination, rate limiting (HTTP 429), and schema validation.
* **Out of Scope:**
  * Building custom on-premises C# Bot Framework SDK middleware.

---

### 3. Business Requirements Document (BRD)

| ID | Business Requirement | Business Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-901** | **Dynamic Tool Execution (Zero Hardcoding)** | Static trigger phrases cannot anticipate complex enterprise user queries. Autonomous tool selection allows the agent to decide which API to call dynamically. | Critical |
| **BRD-902** | **Secure Microsoft Graph Directory Access** | Employees need to query organizational hierarchy, manager chains, and coworker availability directly without leaving chat. | High |
| **BRD-903** | **Interoperable Custom API Extensions** | Enterprise SaaS systems without prebuilt Power Platform connectors must be securely accessible via OpenAPI standards. | High |

---

### 4. Product Requirements Document (PRD)

| ID | Feature Name | Product Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-901** | **OpenAPI Custom Tool Manifest** | Import an OpenAPI definition providing operations: `GetLiveFlightStatus`, `GetWeatherForecast`, and `QuerySaaSRecord`. | High |
| **PRD-902** | **Microsoft Graph Plugin Action** | Agent calls Microsoft Graph to retrieve current user manager and direct reports using delegated tokens. | High |
| **PRD-903** | **ReAct Loop Execution** | Orchestrator breaks multi-step user prompts into discrete API tool calls (e.g., Query Manager -> Query Manager's Calendar -> Schedule 1:1). | Critical |

---

### 5. Software Requirements Specification (SRS)

#### 5.1 Functional Requirements
* **FR-901:** The agent shall register an OpenAPI connector action `contoso_getorgdirectory`.
* **FR-902:** The orchestrator shall parse user natural language prompts and automatically map slots to API query parameters: `{ userPrincipalName: string }`.
* **FR-903:** Authentication shall utilize OAuth 2.0 Authorization Code flow with Entra ID resource `https://graph.microsoft.com`.
