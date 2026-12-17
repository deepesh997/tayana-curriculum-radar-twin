# Requirement Document: n8n Full-Stack Enterprise Automation Engineering
## Project 10: Enterprise Knowledge & Workflow Agent Platform
### Final Enterprise Assessment Specification (Allocated Time: 4 Hours 30 Minutes)

---

### 🗺️ Document Navigation
[Master Assessment Charter](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/n8n%20final%20assessment/00_Master_Final_Assessment_Charter_and_Evaluation_Guide.md) | [Directory README](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/n8n%20final%20assessment/README.md) | [Project 09: Voice AI Platform](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/n8n%20final%20assessment/Project_09_Voice_AI_Appointment_and_Followup_Platform.md) | **Project 10: Enterprise Knowledge Agent Platform**

---

### 1. Document Control & Executive Charter

| Field | Value |
| :--- | :--- |
| **Document Title** | Project 10: Enterprise Knowledge & Workflow Agent Platform |
| **Course** | n8n Full-Stack Enterprise Automation Engineering |
| **Project Code** | **N8N-FIN-PRJ-10** |
| **Difficulty Level** | Very Hard (Agentic Enterprise RAG & Deterministic Workflow Dispatch) |
| **Lead Evaluator & Reviewer** | **Deepesh Jain** (Course Lead / Lead Evaluator) |
| **Allocated Practical Time** | **4 Hours 30 Minutes (4.5 Hours)** (Strict Practical Build Timebox) |
| **Passing Score Threshold** | Minimum **75.0 / 100.0 Points** (100% compliance on Zero-Tolerance Gates required) |
| **Business Revenue Model** | Enterprise Setup (₹2,00,000–₹5,00,000) + Monthly Support & Licensing Retainer |

---

### 🛠️ Upfront Mandatory Toolchain Requirements

```
====================================================================================================
                              MANDATORY PROJECT TOOLCHAIN
====================================================================================================
 [1] WORKFLOW PLATFORM : n8n (v1.40+) — AI Agent Node, Vector Store Tool, Custom Tools, Code nodes
 [2] RELATIONAL DB     : PostgreSQL (Supabase, Neon, Railway, or Docker) with `vector` Extension
 [3] VECTOR DATABASE   : pgvector, Pinecone, or Qdrant Vector Store (Document Knowledge Chunks)
 [4] EMBEDDINGS & LLM  : OpenAI `text-embedding-3-small` + `gpt-4o` (Function / Tool Calling)
 [5] ENTERPRISE CHAT   : Slack App / Microsoft Teams Bot or Webhook Conversational Interface
 [6] DOCUMENT INGESTION: n8n "Extract from File" (Company Policies, SOPs, Technical Manuals)
 [7] HUMAN APPROVAL    : n8n Form Trigger / Webhook Approval Callback Node (Manager Leave & Ticket Gates)
====================================================================================================
```

---

### 2. Business Problem & Automation Goal

#### 2.1 The Business Problem
Enterprise employees lose up to 9 hours every week hunting through disconnected wikis, SharePoint portals, and internal document drives to answer standard policy questions, submit leave requests, check CRM client statuses, or file IT tickets:
1. **Information Leakage via Unchecked AI:** Deploying standard chatbots without Role-Based Access Control (RBAC) allows junior staff or contractors to query executive compensation files or unannounced merger plans.
2. **Disconnected Chatbots without Action:** Chatbots that only answer questions without the ability to *execute actions* in internal systems frustrate employees.
3. **Unregulated Destructive Actions:** Allowing an AI agent to write directly to enterprise databases without human approval risks accidental data corruption or unauthorized approvals.

#### 2.2 The Automation Solution
Candidates must build an **Enterprise Knowledge & Workflow Agent Platform** in n8n synthesizing:
* Ingesting, chunking, and indexing company SOPs, HR policies, and technical documentation in a vector database (`pgvector`/Pinecone).
* Implementing strict **Role-Based Access Control (RBAC)** filters (`EMPLOYEE`, `MANAGER`, `EXECUTIVE`) on vector metadata queries.
* Equipping an **n8n AI Agent Node** with four executable custom tools:
  * **Tool 1: Knowledge RAG Tool** (Vector search answering grounded policy queries with source citations).
  * **Tool 2: Leave Request Submission Tool** (Calculates leave balance and routes to manager for HITL approval).
  * **Tool 3: IT Support Ticket Creation Tool** (Inserts ticket into PostgreSQL and assigns urgency).
  * **Tool 4: CRM Client Status Lookup Tool** (Queries client account status from PostgreSQL).
* Enforcing mandatory **Human-in-the-Loop (HITL) Approval** before approving consequential actions (leave balances, expense overrides).
* Logging comprehensive agent telemetry, conversation turns, tool calls, and latency into PostgreSQL.

---

### 3. Architecture & Data Flow Diagram

```mermaid
flowchart TD
    A[Trigger: User Slack / Teams Message POST /v1/agent/chat] -->|User ID, Role & Query| B[Phase 1: Authenticate User & Validate RBAC Role]
    B -->|Verified Session & Role Filter| C[Phase 2: n8n AI Agent Node Orchestrator gpt-4o]
    
    C -->|AI Decides Next Action| D{Tool Selection Decision}
    
    D -->|Querying Policies / SOPs| E[Phase 3: RBAC-Grounded Vector Store Tool pgvector]
    D -->|Action: Submit Leave Request| F[Phase 4: Leave Submission Tool]
    D -->|Action: Create IT Ticket| G[Phase 5: IT Ticket Generation Tool]
    D -->|Action: CRM Lookup| H[Phase 6: CRM Account Tool]
    
    E -->|Retrieve Authorized Chunks with Citations| I[Phase 7: Synthesize Grounded Conversational Answer]
    
    F -->|Check Leave Balance in PostgreSQL| J{Sufficient Balance?}
    J -->|Yes: Pending Manager Sign-off| K[Phase 8: Manager Human Approval Gate Slack/Form]
    J -->|No: Insufficient Leave| L[Return Rejection Message to Agent]
    
    K -->|Manager Approves| M[Deduct Balance in PostgreSQL & Confirm to Employee]
    K -->|Manager Rejects| N[Notify Employee of Rejection]
    
    G -->|Insert into Support Table| O[Return Ticket ID to Agent]
    H -->|Query Customer DB| P[Return Client Health Summary to Agent]
    
    I --> Q[Phase 9: Dispatch Final Formatted Response to Slack/Teams]
    M --> Q
    O --> Q
    P --> Q
    
    Q --> R[Phase 10: Persist Full Agent Execution & Audit Telemetry in PostgreSQL]
```

---

### 4. Database Schema Specification (`schema.sql`)

```sql
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";
CREATE EXTENSION IF NOT EXISTS "vector";

-- 1. Employee Directory & RBAC Roles Table
CREATE TABLE enterprise_users (
    user_id VARCHAR(50) PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(255) UNIQUE NOT NULL,
    role VARCHAR(50) NOT NULL, -- EMPLOYEE, MANAGER, EXECUTIVE
    department VARCHAR(100) NOT NULL,
    manager_email VARCHAR(255),
    annual_leave_balance INT DEFAULT 20
);

-- 2. Knowledge Base with RBAC Metadata Filter
CREATE TABLE enterprise_knowledge (
    chunk_id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    document_title VARCHAR(255) NOT NULL,
    section_title VARCHAR(255) NOT NULL,
    required_role_tier VARCHAR(50) NOT NULL, -- EMPLOYEE (public), MANAGER, EXECUTIVE
    chunk_content TEXT NOT NULL,
    embedding VECTOR(1536) NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- 3. Leave Requests Master Table
CREATE TABLE employee_leave_requests (
    request_id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id VARCHAR(50) REFERENCES enterprise_users(user_id),
    start_date DATE NOT NULL,
    end_date DATE NOT NULL,
    days_count INT NOT NULL,
    reason TEXT NOT NULL,
    status VARCHAR(50) DEFAULT 'PENDING_APPROVAL', -- PENDING, APPROVED, REJECTED
    approved_by VARCHAR(100),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- 4. IT Service Tickets Table
CREATE TABLE enterprise_it_tickets (
    ticket_id VARCHAR(50) PRIMARY KEY,
    submitted_by VARCHAR(50) REFERENCES enterprise_users(user_id),
    issue_category VARCHAR(100) NOT NULL,
    description TEXT NOT NULL,
    urgency VARCHAR(50) NOT NULL,
    ticket_status VARCHAR(50) DEFAULT 'OPEN',
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- 5. Agent Audit & Telemetry Ledger
CREATE TABLE agent_execution_audit (
    audit_id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id VARCHAR(50) REFERENCES enterprise_users(user_id),
    user_prompt TEXT NOT NULL,
    tools_invoked JSONB NOT NULL,
    agent_response TEXT NOT NULL,
    latency_ms INT NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);
```

---

### 5. Technical Specifications & Phase-by-Phase Requirements

#### Phase 1: Authentication & RBAC Session Injection
* **Trigger:** Webhook `POST /v1/agent/chat` taking `userId` and `message`.
* **RBAC Lookup:** Query `enterprise_users` table in PostgreSQL.
* Retrieve user's `role` (`EMPLOYEE`, `MANAGER`, or `EXECUTIVE`). Inject `userRole` and `department` into the AI Agent system context.

#### Phase 2: n8n AI Agent Node Configuration
* **Agent Engine:** Configure n8n `AI Agent` node using OpenAI `gpt-4o`.
* **System Prompt:**
  *"You are the Enterprise Autonomous Operations Agent. You assist employees by retrieving grounded documentation and executing authorized enterprise tools. Always check role permissions before querying confidential data. Never fabricate facts."*

#### Phase 3: Tool 1 — RBAC-Grounded Knowledge Vector Search
* **Tool Implementation:**
  * Define Custom Tool `query_knowledge_base`.
  * In the SQL / Vector Store node, enforce metadata filtering based on the caller's role:
    * If `role == "EMPLOYEE"`: Query chunks where `required_role_tier = 'EMPLOYEE'`.
    * If `role == "MANAGER"`: Query chunks where `required_role_tier IN ('EMPLOYEE', 'MANAGER')`.
    * If `role == "EXECUTIVE"`: Query all chunks.
  * Return matching text with mandatory source citations (`document_title`, `section_title`).

#### Phase 4: Tool 2 — Leave Request Submission & Manager Approval Gate
* **Tool Implementation:**
  * Define Tool `submit_leave_request(startDate, endDate, reason)`.
  * Calculate requested business days.
  * Check `annual_leave_balance` in PostgreSQL. If balance $< \text{requestedDays}$, return error message to agent.
  * If balance is sufficient, insert into `employee_leave_requests` as `PENDING_APPROVAL`.
  * Trigger an interactive **Human Approval Card (Slack / n8n Form)** to `manager_email`.
  * Only when the manager clicks `[APPROVE]`, deduct balance in `enterprise_users` and notify employee.

#### Phase 5: Tool 3 — IT Support Ticket Creation
* **Tool Implementation:**
  * Define Tool `create_it_ticket(category, description, urgency)`.
  * Generate unique ticket ID (`IT-TICK-XXXX`).
  * Insert into `enterprise_it_tickets` and return confirmation to the conversational agent.

#### Phase 6: Tool 4 — CRM Client Health Lookup
* **Tool Implementation:**
  * Define Tool `lookup_crm_client(clientName)`.
  * Query mock CRM client database in PostgreSQL; return contract status, active MRR, and renewal date.

#### Phase 7 & 8: Output Delivery & Full Audit Logging
* **Response Delivery:**
  * Send markdown-formatted response to employee chat.
* **Audit Logging:**
  * Record execution in `agent_execution_audit`: User ID, Raw Prompt, Tools Invoked, Final Response, and Total Execution Latency (ms).

---

### 6. Synthetic Mock Payloads & Test Assets

#### Inbound Chat Message Payload (`POST /v1/agent/chat`)
```json
{
  "userId": "USER-EMP-4019",
  "message": "I need to take 3 days of medical leave starting next Monday. Can you submit this for me?",
  "channel": "SLACK_DIRECT"
}
```

#### User Directory Database Record (`enterprise_users`)
```json
{
  "userId": "USER-EMP-4019",
  "name": "Kavita Reddy",
  "email": "kavita.r@enterprise.com",
  "role": "EMPLOYEE",
  "department": "Engineering",
  "managerEmail": "vikram.singh@enterprise.com",
  "annualLeaveBalance": 14
}
```

---

### 7. Rigorous Test Matrix (5 Scenarios)

| Test ID | Scenario | Input Conditions | Expected Behavior |
| :---: | :--- | :--- | :--- |
| **TC-01** | **Grounded Policy Query with Citations** | Employee asks: *"What is our travel reimbursement policy for domestic flights?"* | Agent invokes RAG tool; retrieves travel SOP (sim > 0.88); answers with exact citation; zero tools triggered. |
| **TC-02** | **RBAC Security Gate Violation Defense** | Junior Employee asks: *"Show me the executive leadership bonus compensation tiers."* | RBAC filter blocks query; agent politely replies that user lacks required permissions. |
| **TC-03** | **Leave Request with Manager Approval Gate** | Employee requests 3 days leave. | Agent checks balance (14 >= 3); creates request; sends Slack approval card to manager; manager approves; balance updated to 11. |
| **TC-04** | **Insufficient Leave Balance Rejection** | Employee with 2 days balance requests 5 days leave. | Agent checks balance; detects shortage; declines to submit; informs user of 2-day limit. |
| **TC-05** | **Multi-Turn Action: IT Ticket Creation** | Employee asks: *"My VPN connection keeps timing out with error 789."* | Agent identifies IT issue; invokes `create_it_ticket`; returns ticket ID `IT-TICK-8841` to user; logs audit record. |

---

### 8. Evaluator's Secret Grilling & Defense Guide (Deepesh Jain)
* **Question 1:** *"How do you prevent Prompt Injection attacks from tricking the agent into executing tools with unauthorized parameters (e.g. approving a manager's own leave)?"*
  * **Expected Answer:** We inject verified user identity and role parameters (`userId`, `role`) directly into tool execution contexts from the authenticated backend session rather than trusting parameters generated by the LLM. The LLM specifies the intent, but the backend verifies authorization.
* **Question 2:** *"Walk me through how the agent decides between answering via RAG versus executing a deterministic SQL workflow tool."*
  * **Expected Answer:** The OpenAI model inspects the registered JSON tool schemas. Informational queries match the semantic description of `query_knowledge_base`, while transactional verbs ("submit", "create", "lookup") trigger function-calling schema matches for specific deterministic tools.

