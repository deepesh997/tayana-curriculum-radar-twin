# Requirement Document: n8n Full-Stack Enterprise Automation Engineering
## Project 02: Autonomous Sales Intelligence & Lead Conversion System
### Final Enterprise Assessment Specification (Allocated Time: 4 Hours 30 Minutes)

---

### 🗺️ Document Navigation
[Master Assessment Charter](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/n8n%20final%20assessment/00_Master_Final_Assessment_Charter_and_Evaluation_Guide.md) | [Directory README](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/n8n%20final%20assessment/README.md) | [Project 01: AI Recruitment](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/n8n%20final%20assessment/Project_01_AI_Recruitment_and_Talent_Operations_Platform.md) | **Project 02: Autonomous Sales Intelligence** | [Project 03: Customer Support](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/n8n%20final%20assessment/Project_03_AI_Customer_Support_and_Ticket_Resolution.md)

---

### 1. Document Control & Executive Charter

| Field | Value |
| :--- | :--- |
| **Document Title** | Project 02: Autonomous Sales Intelligence & Lead Conversion System |
| **Course** | n8n Full-Stack Enterprise Automation Engineering |
| **Project Code** | **N8N-FIN-PRJ-02** |
| **Difficulty Level** | Very Hard (Enterprise Sales Operations Architecture) |
| **Lead Evaluator & Reviewer** | **Deepesh Jain** (Course Lead / Lead Evaluator) |
| **Allocated Practical Time** | **4 Hours 30 Minutes (4.5 Hours)** (Strict Practical Build Timebox) |
| **Passing Score Threshold** | Minimum **75.0 / 100.0 Points** (100% compliance on Zero-Tolerance Gates required) |
| **Business Revenue Model** | Monthly Retainer (₹1,00,000–₹2,50,000/month) for B2B Agencies & SaaS |

---

### 🛠️ Upfront Mandatory Toolchain Requirements

```
====================================================================================================
                              MANDATORY PROJECT TOOLCHAIN
====================================================================================================
 [1] WORKFLOW PLATFORM : n8n (v1.40+) — Webhooks, Code nodes, AI Agent & PostgreSQL nodes
 [2] RELATIONAL DB     : PostgreSQL (Supabase, Neon, Railway, or Docker)
 [3] AI / LLM ENGINE   : OpenAI API (gpt-4o / gpt-4o-mini) or Anthropic Claude 3.5 Sonnet
 [4] DATA ENRICHMENT   : Company Enrichment REST API (Mocked Apollo / Clearbit / Hunter API)
 [5] EMAIL DELIVERY    : SendGrid API / Gmail SMTP (HTML Email Campaign Generation)
 [6] TEAM COLLABORATION: Slack Webhook / Microsoft Teams (Lead alerts & approval cards)
 [7] HUMAN APPROVAL    : n8n Form Trigger / Interactive Webhook Callback Node
====================================================================================================
```

---

### 2. Business Problem & Automation Goal

#### 2.1 The Business Problem
B2B sales development representative (SDR) teams burn hundreds of hours every month manually researching inbound web form leads, cross-referencing LinkedIn profiles, guessing email addresses, writing generic cold outreach templates, and tracking follow-ups. Key operational breakdowns:
1. **Generic Cold Outreach:** Prospects ignore bland, template-based emails that fail to reference genuine company pain points or recent business milestones.
2. **Spam Violations & Opt-Out Breaches:** Sales teams accidentally email unsubscribed contacts, existing clients, or competitors, triggering domain reputation damage.
3. **Delayed Lead Response Times:** Inbound leads take 24–48 hours to receive a response, reducing conversion probability by over 390%.
4. **Unregulated AI Email Blasts:** Unleashing autonomous AI email dispatchers without human review leads to fabricated case studies and pricing hallucinations.

#### 2.2 The Automation Solution
Candidates must build an **Autonomous Sales Intelligence & Lead Conversion System** in n8n that:
* Ingests inbound leads from web forms or CRM webhooks in real time.
* Checks a PostgreSQL suppression list (Opt-outs, Competitors, and Active Clients) before any processing.
* Enriches company domain metadata (employee count, industry, funding, tech stack) using a mock enrichment API.
* Executes a deterministic lead scoring algorithm (ICP Fit: 0–100) combining company size, industry match, and senior title keywords.
* Prompts an LLM with enriched context to draft a hyper-personalized, 3-touch sales outreach sequence.
* Enforces an interactive **Sales Rep Approval Gate** (Slack/Form) before dispatching outreach.
* Ingests prospect email replies via webhook, classifies intent (Interested, Objection, Not Interested, Out of Office), and updates CRM stages accordingly.

---

### 3. Architecture & Data Flow Diagram

```mermaid
flowchart TD
    A[Trigger: Inbound Lead Webhook POST /v1/sales/lead-intake] -->|Lead JSON| B[Phase 1: Opt-Out & Suppression List Filter]
    B -->|Suppressed / Opted Out| X1[Drop Flow & Log Suppression Event]
    B -->|Eligible Lead| C[Phase 2: Company Domain Enrichment REST API]
    
    C -->|Enriched Company Metadata| D[Phase 3: Algorithmic Lead Scoring Code Node ICP Fit]
    D -->|Score Calculated 0-100| E{ICP Score Threshold}
    
    E -->|Score >= 70: Tier-1 Target| F[Phase 4: LLM Hyper-Personalized Cold Outreach Drafter]
    E -->|40 <= Score < 70: Nurture| G[Route to Marketing Nurture Sequence]
    E -->|Score < 40: Unqualified| H[Log as Low Priority & Skip Direct Outreach]
    
    F -->|Drafted Email Subject & Body| I[Phase 5: Interactive Human Approval Gate Slack/Form]
    I -->|Sales Rep Approves| J[Phase 6: Dispatch Outreach via SendGrid/Gmail]
    I -->|Sales Rep Edits Draft| J
    I -->|Sales Rep Rejects| K[Discard Draft & Mark Application Ineligible]
    
    J --> L[Phase 7: Store Campaign State & Timestamps in PostgreSQL]
    
    M[Trigger: Inbound Email Reply Webhook POST /v1/sales/email-reply] --> N[Phase 8: AI Intent Classifier Code/LLM Node]
    N -->|Interested| O[Alert SDR on Slack & Transition CRM Stage to QUALIFIED]
    N -->|Objection / More Info| P[Draft AI Clarification & Alert SDR]
    N -->|Opt-Out Request| Q[Add Domain/Email to PostgreSQL Suppression List]
```

---

### 4. Database Schema Specification (`schema.sql`)

```sql
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- 1. Suppression & Opt-Out Table
CREATE TABLE lead_suppression_list (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    email VARCHAR(255) UNIQUE,
    domain VARCHAR(255),
    reason VARCHAR(100) NOT NULL, -- UNSUBSCRIBED, EXISTING_CLIENT, COMPETITOR, HARD_BOUNCE
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- 2. Master Leads Table
CREATE TABLE sales_leads (
    lead_id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    first_name VARCHAR(100) NOT NULL,
    last_name VARCHAR(100) NOT NULL,
    email VARCHAR(255) UNIQUE NOT NULL,
    job_title VARCHAR(255),
    company_name VARCHAR(255),
    company_domain VARCHAR(255),
    company_size_tier VARCHAR(50), -- 1-10, 11-50, 51-200, 201-1000, 1000+
    industry VARCHAR(100),
    icp_score INT NOT NULL,
    status VARCHAR(50) DEFAULT 'NEW', -- NEW, APPROVED, OUTREACH_SENT, REPLIED, CONVERTED, OPTED_OUT
    assigned_sdr VARCHAR(100),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- 3. Generated Outreach Campaigns Table
CREATE TABLE outreach_campaigns (
    campaign_id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    lead_id UUID REFERENCES sales_leads(lead_id),
    email_subject VARCHAR(500) NOT NULL,
    email_body_html TEXT NOT NULL,
    personalized_hook TEXT NOT NULL,
    approval_status VARCHAR(50) DEFAULT 'PENDING_APPROVAL', -- PENDING, APPROVED, REJECTED
    sent_at TIMESTAMP WITH TIME ZONE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- 4. Inbound Responses & Intent Classification
CREATE TABLE lead_interactions (
    interaction_id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    lead_id UUID REFERENCES sales_leads(lead_id),
    raw_reply_text TEXT NOT NULL,
    classified_intent VARCHAR(50) NOT NULL, -- INTERESTED, OBJECTION, NOT_INTERESTED, OUT_OF_OFFICE
    confidence_score NUMERIC(3, 2),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);
```

---

### 5. Technical Specifications & Phase-by-Phase Requirements

#### Phase 1: Ingestion & Suppression Firewall
* **Trigger:** Webhook `POST /v1/sales/lead-intake`.
* **Suppression Query:** Check PostgreSQL `lead_suppression_list` matching on email address or company domain.
* If a match exists, stop flow immediately and increment suppression audit counter.

#### Phase 2 & 3: Company Enrichment & Deterministic ICP Scoring
* **Enrichment API Node:** Query mock company intelligence endpoint (`GET /v1/enrich?domain={{ $json.companyDomain }}`).
* **Scoring Algorithm in Code Node:**
  * Base Score: 0 points.
  * Seniority: If `job_title` contains `["VP", "Director", "Chief", "Head", "Founder"]` $\rightarrow +35$ pts.
  * Company Size: If employees $\ge 50$ and $\le 1000 \rightarrow +30$ pts.
  * Industry Match: If industry in `["SaaS", "FinTech", "Healthcare IT", "E-Commerce"]` $\rightarrow +25$ pts.
  * Business Email Check: If email domain is NOT public (Gmail/Yahoo/Hotmail) $\rightarrow +10$ pts.
  * Maximum Score: 100 points.

#### Phase 4: LLM Personalized Outreach Drafter
* **AI Generation Prompt:**
  * Supply enriched company context, recipient title, and value proposition.
  * Enforce strict formatting:
    * Hook: 1 sentence citing specific company telemetry.
    * Value Prop: 2 sentences explaining how similar companies saved 40% operating costs.
    * Call to Action (CTA): Low-friction ask (e.g., *"Open to a 10-minute coffee chat this Thursday?"*).
    * Zero fabricated customer logos or false pricing claims.

#### Phase 5 & 6: Interactive Human Approval Gate & Dispatch
* **Approval Card:**
  * Send interactive approval card to Slack or via n8n Form trigger showing Lead Name, Company, ICP Score, and Drafted Subject/Body.
  * If SDR clicks `[APPROVE]`: Dispatch via SendGrid API or Gmail SMTP node.
  * Update `outreach_campaigns.approval_status = 'APPROVED'` and timestamp.

#### Phase 7 & 8: Inbound Reply Webhook & AI Intent Classifier
* **Webhook Receiver:** Listen for prospect email replies at `POST /v1/sales/email-reply`.
* **Classification in LLM Node:**
  * Classify reply text into one of 4 strict enums: `INTERESTED`, `OBJECTION`, `NOT_INTERESTED`, `OUT_OF_OFFICE`.
  * If `INTERESTED`: Fire urgent Slack alert to assigned SDR with prospect phone number and update lead status to `QUALIFIED`.
  * If `NOT_INTERESTED` or opt-out requested: Insert email into `lead_suppression_list` immediately to enforce anti-spam laws.

---

### 6. Synthetic Mock Payloads & Test Assets

#### Inbound Lead Intake Payload (`POST /v1/sales/lead-intake`)
```json
{
  "firstName": "Ananya",
  "lastName": "Deshmukh",
  "email": "ananya.d@cloudscale-analytics.io",
  "jobTitle": "VP of Revenue Operations",
  "companyName": "CloudScale Analytics",
  "companyDomain": "cloudscale-analytics.io",
  "inboundSource": "Webinar Demo Request"
}
```

#### Mock Enrichment Response (`GET /v1/enrich?domain=cloudscale-analytics.io`)
```json
{
  "domain": "cloudscale-analytics.io",
  "employeeCount": 240,
  "industry": "SaaS",
  "estimatedAnnualRevenue": "$25M",
  "headquarters": "Bengaluru, India",
  "technologiesUsed": ["Salesforce", "PostgreSQL", "AWS", "Snowflake"]
}
```

---

### 7. Rigorous Test Matrix (5 Scenarios)

| Test ID | Scenario | Input Conditions | Expected Behavior |
| :---: | :--- | :--- | :--- |
| **TC-01** | **High-Fit Tier-1 Inbound Lead** | VP title, SaaS company, 240 employees. | ICP score = 100; LLM generates personalized draft; Slack approval card triggered; SDR approves; SendGrid delivers; DB recorded. |
| **TC-02** | **Suppressed Domain Rejection** | Email domain matches competitor in suppression list. | Workflow halts at Phase 1; logs `SUPPRESSED_COMPETITOR`; zero emails sent. |
| **TC-03** | **Low-Fit Nurture Routing** | Student email `user@gmail.com`, 0 employees, Score = 10. | Bypasses SDR outreach; routed to marketing nurture tag; logged as `UNQUALIFIED`. |
| **TC-04** | **Reply Intent: Meeting Request** | Prospect replies: *"Looks interesting! Are you free Wednesday 3pm?"* | LLM classifies as `INTERESTED` (conf > 0.95); fires urgent Slack alert to SDR; CRM updated to `QUALIFIED`. |
| **TC-05** | **Reply Intent: Opt-Out Request** | Prospect replies: *"Unsubscribe me from your mailing list."* | LLM classifies `NOT_INTERESTED`; email added to `lead_suppression_list`; future webhooks for this email auto-dropped. |

---

### 8. Evaluator's Secret Grilling & Defense Guide (Deepesh Jain)
* **Question 1:** *"Why must lead suppression checks happen before company enrichment API calls?"*
  * **Expected Answer:** Third-party data enrichment APIs (Clearbit/Apollo) charge per request or enforce strict rate limits. Querying internal PostgreSQL suppression tables first eliminates wasted API spend and prevents legal non-compliance.
* **Question 2:** *"How does your prompt prevent the LLM from making up false metrics or client case studies in sales cold emails?"*
  * **Expected Answer:** The prompt uses strict few-shot boundaries, instructions prohibiting ungrounded claims, and limits inputs strictly to verified JSON fields passed from the enrichment node. Furthermore, the mandatory human-in-the-loop approval gate acts as a fail-safe review.

