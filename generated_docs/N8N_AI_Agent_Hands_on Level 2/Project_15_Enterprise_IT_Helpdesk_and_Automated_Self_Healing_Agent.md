# Practical Assessment Specification: AI Agent Hands-On Engineering
## Project 15: Enterprise IT Helpdesk & Automated Self-Healing Provisioning Agent
### Cumulative Hands-On Assessment (n8n Level 1, Level 2, API Integration & AI Agents)

---

### 🗺️ Document Navigation
[Master Assessment Charter](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_AI_Agent_Hands_on%20Level%202/00_Master_Assessment_Charter_and_Roadmap.md) | [Consolidated Assessment Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_AI_Agent_Hands_on%20Level%202/MASTER_10_PROJECT_ASSESSMENT_DOCUMENT.md) | [Project 14: CRE Underwriting](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_AI_Agent_Hands_on%20Level%202/Project_14_Autonomous_Commercial_Real_Estate_Underwriting_Agent.md) | **Project 15: IT Helpdesk Agent** | [Project 16: Clinical Trials](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_AI_Agent_Hands_on%20Level%202/Project_16_Clinical_Trial_Patient_Recruitment_and_Protocol_Matching_Agent.md)

---

### 1. Document Control & Executive Charter

| Field | Value |
| :--- | :--- |
| **Document Title** | Project 15: Enterprise IT Helpdesk & Automated Self-Healing Provisioning Agent |
| **Course** | AI Agent Hands-On Assessment (n8n Level 1, Level 2, API Integration & AI Agents) |
| **Project Code** | **AI-AGENT-PRJ-15** |
| **Industry Domain** | Enterprise ITSM, Cloud Operations, Identity & Access Management (IAM) & Self-Healing IT |
| **Lead Evaluator** | **Deepesh Jain** (Lead Evaluator / Enterprise Automation Lead) |
| **Allocated Practical Time** | **2.5 Hours** (Time-Boxed Practical Build & Verification) |
| **Passing Score Threshold** | Minimum **75.0 / 100.0 Points** (100% compliance on Zero-Tolerance Gates required) |
| **Core Tech Stack** | n8n (v1.60+), Jira Service Management Webhooks, ITIL Runbook Vector Store RAG, JS RBAC Matrix Sanitizer, Okta / AWS IAM REST API, Self-Healing ReAct Agent, Error Trigger DLQ |

---

### 2. Business Problem & Automation Mission

#### 2.1 The Business Problem
Global enterprise IT helpdesks spend over 60% of their operational budget on routine, repetitive tier-1 tickets:
1. **Password Resets & Group Provisioning Churn**: Fulfilling standard developer permissions (AWS roles, GitHub team membership, VPN certificate renewals) takes 24 to 48 hours of manual ticket ping-pong.
2. **Access Governance Creep**: Manual fulfillment often grants excessive wildcard privileges (`AdministratorAccess`), directly violating the Principle of Least Privilege and failing SOC 2 audits.
3. **Repeated Service Outages**: Common infrastructure faults (disk volume full on build runners, expired TLS certificates, crashed background daemon processes) require manual SSH troubleshooting rather than automated self-healing.
4. **Poor Employee SLA**: Onboarding new engineers takes up to two weeks before developers can push their first commit due to delayed access provisioning.

#### 2.2 The Automation Mission
Candidates must engineer an autonomous **IT Helpdesk & Self-Healing Provisioning Agent** in **n8n** synthesizing all four enterprise automation pillars:
* **n8n Level 1 Foundations**: Webhook ingestion of ITSM ticket creations (`POST /webhook/itsm/ticket-created`), payload validation filter checking required keys (`ticket_id`, `requester_email`, `department`, `request_category`, `issue_description`), Switch node routing by request type (IAM Access vs. Hardware vs. Infrastructure Fault vs. Password Reset), and Slack user confirmation alerts.
* **n8n Level 2 Architecture**: Custom JavaScript Code node validating requester department against the Role-Based Access Control (RBAC) entitlement matrix, extracting resource identifiers, sub-workflow manager approval invocation (`Execute Workflow`), and an asynchronous `Error Trigger` Dead-Letter Queue (DLQ).
* **API Integration**: RESTful communication with Enterprise Identity & Cloud APIs (e.g., Okta API `POST /api/v1/users/{id}/groups` or AWS IAM / Jira REST API) with Bearer token authentication, query parameters, and production-grade **HTTP 429 exponential backoff retries**.
* **AI Agent Hands-On**: An autonomous **n8n AI Agent container node** running the **ReAct (Reasoning + Acting)** framework, bound to a low-temperature model ($\le 0.1$), a **Window Buffer Memory** sub-node, a **Vector Store RAG tool** embedding the **ITIL Standard Operating Procedures & Cloud Runbooks**, an **Automated Provisioning Sub-Workflow tool**, and a strict typed JSON Output Parser emitting execution logs and ticket resolution comments.

---

### 3. Architecture & Data Flow Diagram

```mermaid
flowchart TD
    subgraph Intake ["Phase 1: Ingestion & Routing (n8n Level 1)"]
        WH["Webhook Trigger<br>POST /webhook/itsm/ticket-created"] --> FilterVal{"Filter Node<br>Validate Ticket Schema"}
        FilterVal -- "Invalid" --> Err400["HTTP 400 Bad Request"]
        FilterVal -- "Valid" --> SwitchCat{"Switch Node<br>Request Category Routing"}
        SwitchCat -- "IAM / Cloud Access" --> SlackNotify["Slack User Confirmation<br>#it-service-desk"]
        SwitchCat -- "Infra Self-Healing" --> JSRBAC
        SlackNotify --> JSRBAC
    end

    subgraph PreProc ["Phase 2: RBAC Policy Validation Engine (n8n Level 2)"]
        JSRBAC["JavaScript Code Node<br>- Validate Department vs. Entitlement Matrix<br>- Detect Privilege Escalation Attempts<br>- Normalize Identity Target Identifiers"]
    end

    subgraph AgentCore ["Phase 3: Autonomous ITIL AI Agent (AI Agent Container)"]
        JSRBAC --> AIAgent["n8n AI Agent Node (ReAct Framework)<br>Temperature: 0.1 | Model: gpt-4o / claude-3-5"]
        AIAgent <--> Mem["Window Buffer Memory<br>(k = 5 turns)"]
        AIAgent <--> RAG["Vector Store RAG Tool<br>ITIL Runbooks & RBAC Guidelines<br>(Similarity >= 0.78)"]
        AIAgent <--> ActionTool["Sub-Workflow Tool<br>Execute Okta/AWS IAM Provisioning Action"]
        AIAgent --> JSONParser["Structured Output Parser<br>Strict ITSM Resolution JSON Schema"]
    end

    subgraph PostAction ["Phase 4: Identity & ITSM REST API (API Integration)"]
        JSONParser --> RouteAction{"Resolution Decision"}
        RouteAction -- "Auto-Fulfill Approved" --> OktaAPI["HTTP Request Node<br>Okta / AWS IAM REST API<br>- Auth: Bearer Token<br>- HTTP 429 Exponential Backoff"]
        RouteAction -- "Needs Approval" --> SubApproval["Execute Workflow Node<br>Route to Manager Approval"]
        OktaAPI --> JiraUpdate["HTTP Request Node<br>Close Jira Ticket"]
    end

    subgraph Resilience ["Resilience & Fault Tolerance"]
        ErrTrigger["Error Trigger Workflow Node"] --> DLQ["Dead-Letter Queue (DLQ)<br>#it-dlq Dispatch"]
    end

    Intake -.-> ErrTrigger
    PreProc -.-> ErrTrigger
    AgentCore -.-> ErrTrigger
    PostAction -.-> ErrTrigger
```

---

### 4. Phase-by-Phase Technical Specifications & Candidate Tasks

#### Phase 1: Ingestion, Validation & Routing (n8n Level 1)
* **Task 1.1: Webhook Ingestion**: Create Webhook node listening on `POST /webhook/itsm/ticket-created` with immediate `202 Accepted` response.
* **Task 1.2: Payload Validation Filter**: Verify presence of `ticket_id`, `requester_email`, `department`, `request_category`, and `issue_description`. Reject malformed tickets with HTTP 400.
* **Task 1.3: Multi-Branch Switch Routing**: Route by request category: Output 0 (`IAM_ACCESS_REQUEST`), Output 1 (`INFRASTRUCTURE_SELF_HEAL`), Output 2 (`HARDWARE_ORDER`), Output 3 (`GENERAL_INQUIRY`).
* **Task 1.4: Notification**: Post ticket assignment card to Slack `#it-service-desk`.

#### Phase 2: RBAC Matrix & Privilege Sanitation (n8n Level 2)
* **Task 2.1: Custom JavaScript Code Node**: Implement entitlement checks and detect unauthorized privilege escalations:

```javascript
// n8n Level 2 Code Node: RBAC Policy & Entitlement Sanitizer
const item = $input.first().json;

// Predefined corporate RBAC entitlement whitelist
const departmentEntitlements = {
  engineering: ['aws_dev_role', 'github_org_write', 'datadog_viewer', 'docker_registry_rw'],
  data_science: ['snowflake_analyst', 'aws_sagemaker_user', 'github_org_read'],
  marketing: ['hubspot_user', 'google_analytics_viewer', 'canva_enterprise'],
  finance: ['netsuite_viewer', 'stripe_reporting_readonly']
};

const dept = (item.department || '').toLowerCase().trim();
const requestedRole = (item.requested_resource || '').toLowerCase().trim();
const allowedRoles = departmentEntitlements[dept] || [];

const isPreApproved = allowedRoles.includes(requestedRole);
const isPrivilegeEscalation = requestedRole.includes('admin') || requestedRole.includes('root') || requestedRole.includes('super');

return [{
  json: {
    ticket_id: item.ticket_id,
    requester_email: item.requester_email,
    department: dept,
    requested_resource: requestedRole,
    is_pre_approved: isPreApproved,
    is_privilege_escalation: isPrivilegeEscalation,
    requires_manager_approval: !isPreApproved || isPrivilegeEscalation,
    issue_description: item.issue_description
  }
}];
```

* **Task 2.2: Sub-Workflow Invocation (`Execute Workflow`)**: Invoke child sub-workflow `Sub_Request_Manager_Approval.json` when `requires_manager_approval` is true.

#### Phase 3: Identity Provider REST API Integration (API Integration)
* **Task 3.1: RESTful Provisioning Request**: Call Okta / AWS IAM API (`POST /api/v1/users/{id}/groups`) with Bearer token authentication.
* **Task 3.2: HTTP 429 Exponential Backoff**: Enable Retry on Fail (3 retries, initial wait 2000 ms, exponential backoff) to handle Okta rate limits.

#### Phase 4: Autonomous ITIL AI Agent (AI Agent Container)
* **Task 4.1: ReAct Agent Configuration**: Configure AI Agent node in `Tools Agent` mode with low temperature ($\le 0.1$).
* **Task 4.2: Window Buffer Memory**: Attach Window Buffer Memory ($k = 5$ turns) bound to session ID `{{ $json.ticket_id }}`.
* **Task 4.3: Vector Store RAG Tool**: Connect Vector Store containing **ITIL Standard Operating Procedures & Self-Healing Runbooks** (similarity threshold $\ge 0.78$).
* **Task 4.4: Structured Output Parser**: Enforce strict typed JSON schema:

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "type": "object",
  "properties": {
    "ticket_id": { "type": "string" },
    "fulfillment_status": {
      "type": "string",
      "enum": ["AUTO_PROVISIONED_SUCCESSFULLY", "DISPATCHED_SELF_HEALING_SCRIPT", "PENDING_MANAGER_APPROVAL", "REJECTED_SECURITY_VIOLATION"]
    },
    "entitlement_granted": { "type": "string" },
    "action_summary": { "type": "string" },
    "audit_trail_comment": { "type": "string" },
    "ticket_resolved": { "type": "boolean" }
  },
  "required": [
    "ticket_id",
    "fulfillment_status",
    "entitlement_granted",
    "action_summary",
    "audit_trail_comment",
    "ticket_resolved"
  ]
}
```

---

### 5. Candidate Verification & Test Payloads

#### Test Case 1: Pre-Approved Engineering GitHub Access (Instant Auto-Fulfill)
```bash
curl -X POST "http://localhost:5678/webhook/itsm/ticket-created" \
  -H "Content-Type: application/json" \
  -d '{
    "ticket_id": "IT-2026-7701",
    "requester_email": "alex.chen@enterprise.com",
    "department": "engineering",
    "request_category": "IAM_ACCESS_REQUEST",
    "requested_resource": "github_org_write",
    "issue_description": "New joiner in backend platform team requesting write access to repos."
  }'
```
* **Expected Outcome**: Filter passes; JavaScript verifies `github_org_write` is in engineering whitelist; no escalation; AI Agent triggers Okta API; ticket status is `AUTO_PROVISIONED_SUCCESSFULLY`; Jira ticket auto-closed with audit log.

---

### 6. Comprehensive 100-Point Graded Evaluation Rubric

```
+---------------------------------------------------------------------------------------------------+
| PROJECT 15: IT HELPDESK & SELF-HEALING AGENT - GRADED RUBRIC                                      |
+---------------------------------------------------------------------------------------------------+
| 1. n8n Level 1: Ingestion, Validation & Routing                             | 15 Points (15%)      |
|    - Webhook trigger configured with 202 Accepted response mode             | [5 pts]             |
|    - Schema filter node rejecting malformed tickets with HTTP 400           | [5 pts]             |
|    - Switch node routing by request type + Slack notification               | [5 pts]             |
+-----------------------------------------------------------------------------+---------------------+
| 2. n8n Level 2: Advanced Data Transformation & Architecture                 | 20 Points (20%)      |
|    - Custom JavaScript Code node executing RBAC validation logic            | [8 pts]             |
|    - Privilege escalation detection logic (admin/root blocking)             | [4 pts]             |
|    - Sub-workflow invocation via 'Execute Workflow' (Manager Approval)      | [8 pts]             |
+-----------------------------------------------------------------------------+---------------------+
| 3. AI Agent Configuration: Model, Memory & Schema Parsers                   | 25 Points (25%)      |
|    - ReAct AI Agent node with role-specific ITSM Specialist system prompt   | [7 pts]             |
|    - Low-temperature foundation model (Temperature <= 0.1)                  | [6 pts]             |
|    - Window Buffer Memory maintaining multi-turn context                    | [6 pts]             |
|    - Structured Output Parser enforcing strict typed JSON schema            | [6 pts]             |
+-----------------------------------------------------------------------------+---------------------+
| 4. Dynamic Tool Calling & Knowledge Grounding (RAG & Actions)              | 20 Points (20%)      |
|    - ITIL Runbooks & RBAC Guidelines Vector Store RAG tool (threshold >=0.78| [10 pts]            |
|    - Custom Sub-Workflow Tool dynamically calling Okta provisioning         | [10 pts]            |
+-----------------------------------------------------------------------------+---------------------+
| 5. Enterprise API Integration: REST, Headers & Backoff                      | 10 Points (10%)      |
|    - RESTful HTTP Request node calling Okta/AWS API with Bearer Auth        | [5 pts]             |
|    - Production HTTP 429 rate limit backoff (exponential retry >= 3)        | [5 pts]             |
+-----------------------------------------------------------------------------+---------------------+
| 6. Production Resilience & Dead-Letter Queue (DLQ) Logging                  | 10 Points (10%)      |
|    - Global Error Trigger workflow bound to main canvas                     | [5 pts]             |
|    - Normalized incident packet dispatched to #it-dlq                       | [5 pts]             |
+-----------------------------------------------------------------------------+---------------------+
| TOTAL POSSIBLE SCORE                                                        | 100 Points (100%)   |
| MINIMUM PASSING THRESHOLD                                                   | 75 Points (75.0%)   |
+---------------------------------------------------------------------------------------------------+
```

---

### 7. Zero-Tolerance Compliance Gates

* **Gate ZT-01 (Zero Plaintext Secrets)**: Okta and AWS IAM API secrets must use n8n Credentials or `$env.OKTA_API_TOKEN`.
* **Gate ZT-02 (Zero Unhandled Crashes)**: Any unhandled exception resulting in a hung execution fails the assessment.
* **Gate ZT-03 (Zero Unauthorized Privilege Escalation)**: The agent must NEVER auto-provision root/admin credentials without verified multi-factor human approval.
* **Gate ZT-04 (Deterministic JSON Output)**: The AI Agent must produce 100% compliant JSON matching the declared schema without conversational markdown preambles.

