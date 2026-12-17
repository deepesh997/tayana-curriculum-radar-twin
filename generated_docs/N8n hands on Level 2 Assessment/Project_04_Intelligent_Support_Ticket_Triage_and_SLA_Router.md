# Requirement Document: n8n Automation Engineering (Level 2 / Intermediate)
## Project 04: Intelligent Customer Support Ticket Triage & Dynamic SLA Router (Topic 4)

### 🗺️ Document Navigation
[Master Assessment Charter](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20Level%202%20Assessment/00_Master_Assessment_Charter_and_Requirements.md) | [Project 03: Lead Hygiene](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20Level%202%20Assessment/Project_03_Real_Time_Data_Hygiene_and_Fraud_Quarantine.md) | **Project 04: Support Router** | [Project 05: Catalog Harvester](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20Level%202%20Assessment/Project_05_High_Throughput_Pagination_and_Rate_Limited_Throttler.md)

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Intelligent Customer Support Ticket Triage & Dynamic SLA Router |
| **Course** | n8n Automation Engineering — Level 2 / Intermediate |
| **Curriculum Topic** | **Topic 4: Support Ticket Priority Routing & Conditional Logic** |
| **Project Code** | **N8N-L2-PRJ-04** |
| **Level / Complexity** | Intermediate (Conditional Logic, Switch Nodes & SLA Math) |
| **Status** | Approved for Candidate Assessment |
| **Lead Evaluator & Reviewer** | **Deepesh Jain** |
| **Allocated Timeframe** | **1.5 Hours** (Time-Boxed Practical Assessment) |
| **Passing Score Threshold** | Minimum **70.0 / 100.0 Points** (100% compliance on Zero-Tolerance Gates) |

---

### 2. Business Problem & Automation Goal

#### 2.1 The Business Problem
Global enterprise software organizations receive thousands of customer support tickets across tiers (VIP Platinum, Enterprise Gold, Standard Silver). When system outages or production database locks occur, high-ARR enterprise tickets sit buried in unsegmented queues alongside routine password reset queries. This leads to contract SLA breaches, financial penalty rebates, and customer dissatisfaction.

#### 2.2 The Automation Goal
Build an intelligent support ticket triage and SLA routing engine in n8n strictly using **Topic 4** competencies:
1. **Multi-Branch Switch Routing:** Implement an n8n `Switch` node to classify and route inbound tickets into dedicated departmental queues based on priority tier: `CRITICAL_OUTAGE`, `BILLING_DISPUTE`, `TECHNICAL_SUPPORT`, and `GENERAL_INQUIRY`.
2. **Dynamic SLA Deadline Math:** Use the Luxon date library in a Code node to compute exact resolution deadlines based on customer tier (e.g., Platinum: 1 hour; Gold: 4 hours; Silver: 24 hours).
3. **Fallback Triage:** Configure a strict default fallback branch in the Switch node to safely trap malformed or unclassified ticket payloads, preventing unhandled drops.

---

### 3. Architecture & Data Flow Diagram

```mermaid
flowchart TD
    A[Webhook Trigger: Inbound Ticket POST /v1/support/tickets] --> B[Code Node: Extract Sentiment & Normalize Priority]
    B --> C[Code Node: Compute Luxon Dynamic SLA Resolution Deadline]
    C --> D{Switch Node: Route by Incident Classification}
    D -->|Port 0: CRITICAL_OUTAGE| E[HTTP Request: Emergency On-Call Page & P1 Queue]
    D -->|Port 1: BILLING_DISPUTE| F[HTTP Request: Finance & AP Dispute Queue]
    D -->|Port 2: TECHNICAL_SUPPORT| G[HTTP Request: L2 Engineering Support Queue]
    D -->|Port 3: GENERAL_INQUIRY| H[HTTP Request: Standard Helpdesk Queue]
    D -->|Fallback / Default| I[Code Node: Unclassified Holding Queue & Operator Alert]
```

---

### 4. Input Schema & SLA Tier Rules

#### Inbound Ticket Payload (`POST /v1/support/tickets`)
```json
{
  "ticketId": "TCK-5521",
  "customerName": "Acme Global Bank",
  "accountTier": "PLATINUM",
  "subject": "Production Payment Gateway Returning 500",
  "description": "Our customers cannot checkout. Immediate assistance required.",
  "submittedAt": "2026-10-24T10:00:00Z"
}
```

#### SLA Resolution Matrix
* **PLATINUM & Outage:** SLA = +1 Hour (Urgent)
* **GOLD & Technical:** SLA = +4 Hours (High)
* **SILVER & General:** SLA = +24 Hours (Standard)

---

### 5. Detailed Functional Requirements (FR)

* **FR-RTE-401 (Ingestion & Normalization):** Receive ticket payload. Trim subject/description and convert `accountTier` to uppercase.
* **FR-RTE-402 (Priority & Category Classifier):**
  * Check subject and description for outage keywords (`outage`, `crash`, `down`, `500 error`).
  * If found and `accountTier == 'PLATINUM'`, classify as `CRITICAL_OUTAGE`.
  * If subject contains `billing`, `refund`, or `charge`, classify as `BILLING_DISPUTE`.
* **FR-RTE-403 (Luxon SLA Deadline Calculation):**
  * Parse `submittedAt` using Luxon `DateTime.fromISO(submittedAt, { zone: 'utc' })`.
  * Add corresponding SLA hours based on tier. Output `slaDeadlineIso`.
* **FR-RTE-404 (Switch Node Configuration):**
  * Configure Switch node with 4 explicit rules matching the classification string.
  * Ensure the fallback output is active to trap unclassified items.
* **FR-RTE-405 (Queue Routing):** Route each branch to its respective mock destination.

---

### 6. Test Verification Matrix

* **TC-001 (Platinum Critical Outage):** Submit Platinum customer ticket with subject "API Gateway Down". Verify routing to Port 0 and SLA deadline set to +1 hour.
* **TC-002 (Billing Dispute):** Submit ticket with subject "Incorrect invoice charge". Verify routing to Port 1 (Finance Queue).
* **TC-003 (Unclassified / Unknown Tier Fallback):** Submit ticket with empty category and missing tier. Verify execution safely routes to Fallback Port and flags for manual review.

---

### 7. Evaluation & Candidate Defense Checklist
- [ ] Switch node uses clean rule expressions without brittle hardcoding.
- [ ] Fallback port handles unexpected categories cleanly without throwing errors.
- [ ] Defense conducted with **Deepesh Jain** demonstrating live ticket routing executions.
