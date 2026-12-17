# Requirement Document: n8n Full-Stack Automation Engineering
## Project 04: Intelligent Multi-Tier ITSM Service Desk & Business-Hours SLA Engine
### Cumulative Hands-On Assessment (Level 1 & Level 2)

---

### 🗺️ Document Navigation
[Master Assessment Charter](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_Comprehensive_Hands_On_Level_1_and_Level_2_Assessment/00_Master_Assessment_Charter_and_Evaluation_Guide.md) | [Directory README](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_Comprehensive_Hands_On_Level_1_and_Level_2_Assessment/README.md) | [Project 03: Fraud Quarantine](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_Comprehensive_Hands_On_Level_1_and_Level_2_Assessment/Project_03_Real_Time_Fraud_Quarantine_and_Graph_Risk_Pipeline.md) | **Project 04: ITSM SLA Router** | [Project 05: Catalog Harvester](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_Comprehensive_Hands_On_Level_1_and_Level_2_Assessment/Project_05_High_Throughput_Catalog_Harvester_and_Adaptive_Rate_Limiter.md)

---

### 1. Document Control & Executive Charter

| Field | Value |
| :--- | :--- |
| **Document Title** | Project 04: Intelligent Multi-Tier ITSM Service Desk & Business-Hours SLA Engine |
| **Course** | n8n Full-Stack Automation Engineering (Cumulative Level 1 & Level 2) |
| **Project Code** | **N8N-CUMULATIVE-PRJ-04** |
| **Industry Domain** | Enterprise ITSM, ITIL Incident Management & Support Operations |
| **Lead Evaluator & Reviewer** | **Deepesh Jain** (Course Lead / Lead Evaluator) |
| **Allocated Practical Time** | **2.5 Hours** (Time-Boxed Practical Build & Verification) |
| **Passing Score Threshold** | Minimum **75.0 / 100.0 Points** (100% compliance on Zero-Tolerance Gates required) |
| **External Dependencies** | Zero Paid APIs. Uses local n8n instance, Luxon date engine, and free mock responders. |

---

### 2. Business Problem & Automation Goal

#### 2.1 The Business Problem
Global enterprise IT Service Management (ITSM) desks service mission-critical infrastructure tickets across disparate timezones. Traditional automation workflows produce critical operational errors:
1. **Flawed SLA Deadline Calculations:** Naive automation flows calculate deadlines by simply adding hours to the current timestamp (`now + 4 hours`). However, contractual enterprise SLAs mandate that resolution clocks **only run during official business working hours** (09:00:00 to 17:00:00 EST, Monday to Friday, excluding statutory corporate holidays).
2. **Weekend & Overnight Breaches:** When a P1 ticket arrives on Friday at 16:30 with a 4-hour SLA, naive systems mark it breached at 20:30 Friday night, waking up off-duty engineers and incurring unwarranted financial SLA breach penalties. The correct deadline is Monday at 12:30!
3. **Unweighted Triage Bottlenecks:** Incoming tickets arrive without priority weighting, resulting in VIP enterprise outages waiting in the same queue as routine password resets.

#### 2.2 The Automation Solution
Candidates must build an **Intelligent Multi-Tier ITSM Service Desk & Business-Hours SLA Engine** in n8n synthesizing:
* **Level 1 Foundations:** Inbound Webhook / Email trigger, Set/Edit Fields normalization, multi-branch Switch node priority routing, Google Sheets ticket registry, and customer confirmation email notifications.
* **Level 2 Architecture:** Text sentiment/urgency regex parsing, Luxon timezone conversion, node-level error handling, and Dead Letter Queue (DLQ) exception buffering.
* **Enterprise Business-Hours Calculation Algorithm:** A custom JavaScript **Code Node** implementing precise ITIL business-hours SLA math:
  * Restricts active countdown clock to **09:00:00 to 17:00:00 EST (America/New_York)**.
  * Pauses clock during overnight periods (17:00 to 09:00 next business day).
  * Completely skips weekend days (Saturday and Sunday).
  * Skips statutory company holidays defined in an exclusion array.
  * Calculates the exact ISO 8601 UTC breach timestamp and remaining active business minutes.

---

### 3. Architecture & Data Flow Diagram

```mermaid
flowchart TD
    A[Trigger: Webhook POST /v1/itsm/ticket-intake] -->|Ticket JSON| B[Phase 1: Ticket Sanitization & Sentiment Parser]
    B -->|Sanitized Metadata| C{Phase 2: Multi-Criteria Priority Switch Node}
    
    C -->|P1: Critical Outage / VIP| D1[Allocate SLA: 4 Business Hours]
    C -->|P2: High Impact / Degradation| D2[Allocate SLA: 8 Business Hours]
    C -->|P3: Medium Operational| D3[Allocate SLA: 24 Business Hours]
    C -->|P4: Low Routine / Ingestion Fallback| D4[Allocate SLA: 48 Business Hours]
    
    D1 --> E[Phase 3: Business-Hours Calendar Algorithm Code Node]
    D2 --> E
    D3 --> E
    D4 --> E
    
    E -->|Exact UTC Breach Deadline Calculated| F[Phase 4: Assign On-Call Squad & Escalation Tier]
    F --> G[Phase 5: Persist Incident Record into Google Sheets / DB Master]
    
    G --> H[Phase 6: Dispatch Dynamic HTML SLA Acknowledgment Email]
    G -->|If P1 Critical| I[Phase 7: Trigger Urgent Incident Webhook Call to PagerDuty/Slack]
    
    I -->|Call Succeeded| J[Log Escalation ID in Audit Ledger]
    I -->|Call Failed 500/Timeout| K[Phase 8: Dead Letter Queue DLQ Buffering & Secondary Fallback]
```

---

### 4. Technical Specifications & Phase-by-Phase Requirements

#### Phase 1: Ingestion & Sentiment/Urgency Tokenizer
* **Webhook Trigger:** Listen on `POST /v1/itsm/ticket-intake`. Return immediate HTTP 200 with ticket ID.
* **Text Analysis in Code Node:**
  * Inspect `ticketSubject` and `ticketDescription`.
  * Regex search for urgency keywords: `["outage", "production down", "sev1", "emergency", "system crash"]`.
  * If urgency keywords detected AND `customerTier == "ENTERPRISE_VIP"`, auto-elevate ticket priority to `P1_CRITICAL`.

#### Phase 2: Multi-Branch Priority Switch Routing
* **Switch Node Outputs:**
  * Output 0: `P1_CRITICAL` → Contractual SLA: **4 Business Hours** (240 business minutes).
  * Output 1: `P2_HIGH` → Contractual SLA: **8 Business Hours** (480 business minutes).
  * Output 2: `P3_MEDIUM` → Contractual SLA: **24 Business Hours** (1440 business minutes = 3 full business days).
  * Output 3: `P4_LOW` / Fallback → Contractual SLA: **48 Business Hours** (6 full business days).

#### Phase 3: Exact Business-Hours SLA Engine (Algorithmic Core)
* **Contractual Operating Constraints:**
  * Operational Timezone: `America/New_York` (EST/EDT).
  * Business Start Time: `09:00:00` | Business End Time: `17:00:00` (8 working hours / 480 minutes per working day).
  * Working Days: Monday (1) through Friday (5). Saturday (6) and Sunday (7) are excluded.
  * Corporate Holiday Calendar: Must reject dates in array: `["2026-11-26", "2026-12-25", "2026-01-01"]`.
* **The Algorithm in Code Node:**
  * Convert inbound `submittedAt` to `America/New_York` using Luxon (`DateTime.fromISO(submittedAt).setZone('America/New_York')`).
  * If ticket arrives before 09:00 on a business day, snap start time to 09:00 of that day.
  * If ticket arrives after 17:00 on a business day, snap start time to 09:00 on the next valid business day.
  * If ticket arrives on a weekend or holiday, advance start time to 09:00 on the subsequent valid business day.
  * Iteratively advance the clock minute-by-minute or in block chunks across valid business windows until the required SLA business minutes are exhausted.
  * Convert the final deadline back to UTC ISO 8601 (`finalDeadline.toUTC().toISO()`).

#### Phase 4 & 5: Squad Routing & Google Sheets Registry
* **Assignment Matrix:**
  * `P1_CRITICAL` → Primary Assignee: `SRE_COMMAND_CENTER` | Escalation: `IMMEDIATE_PAGE`.
  * `P2_HIGH` → Primary Assignee: `TIER_2_INFRASTRUCTURE`.
  * `P3_MEDIUM` / `P4_LOW` → Primary Assignee: `TIER_1_SERVICE_DESK`.
* **Persistence:**
  * Write ticket details into Google Sheets: Ticket ID, Customer, Priority, Luxon UTC Created Time, Luxon UTC Calculated SLA Breach Deadline, Business Hours Remaining, Assignee Squad.

#### Phase 6 & 7: Customer Notice & On-Call Webhook Dispatch
* **Customer Communication:**
  * Dispatch customized HTML confirmation showing ticket receipt and officially certified resolution deadline in both UTC and `America/New_York` time.
* **Urgent Webhook Integration:**
  * If `P1_CRITICAL`, dispatch HTTP POST to incident response mock endpoint.
  * Configure `Continue on Fail: true`. If timeout or 5xx occurs, route to Dead Letter Queue (DLQ) with P1 critical priority tag.

---

### 5. Synthetic Mock Payloads & Test Assets

#### Inbound Ticket Intake Payload (`POST /v1/itsm/ticket-intake`)
```json
{
  "ticketId": "INC-2026-90412",
  "customerName": "FinTech Core Holdings",
  "customerTier": "ENTERPRISE_VIP",
  "contactEmail": "ops-lead@fintechcore.com",
  "ticketSubject": "CRITICAL: Production Core Database Outage",
  "ticketDescription": "Production settlement cluster has crashed. Emergency sev1 response required immediately.",
  "submittedAt": "2026-10-30T20:30:00Z"
}
```
*(Note: 2026-10-30 20:30:00 UTC corresponds to Friday 16:30:00 EST. A 4-hour business SLA must resolve to Monday 2026-11-02 at 12:30:00 EST / 17:30:00 UTC).*

---

### 6. Rigorous Test Matrix (5 Scenarios)

| Test ID | Scenario | Input Conditions | Expected Behavior |
| :---: | :--- | :--- | :--- |
| **TC-01** | **Friday Late Afternoon P1 SLA** | Ticket submitted Friday at 16:30:00 EST with 4h SLA. | Clock ticks 30 mins until 17:00 Friday; pauses all weekend; resumes 09:00 Monday; expires Monday at 12:30:00 EST (17:30:00 UTC). |
| **TC-02** | **Saturday Morning Intake** | Ticket submitted Saturday at 11:00:00 EST with 8h SLA. | Clock does not tick Saturday or Sunday; snaps start to Monday 09:00:00 EST; expires Monday at 17:00:00 EST. |
| **TC-03** | **Holiday Rollover Exemption** | Ticket submitted day before Thanksgiving (`2026-11-25`) at 15:00 EST with 4h SLA. | Ticks 2h Wednesday; skips Thursday (holiday in exclusion array); expires Friday at 11:00:00 EST. |
| **TC-04** | **Urgency Regex Elevation** | Standard SMB ticket submitted with subject "Emergency: Complete System Outage". | Regex keyword parser detects urgency; elevates priority to P1; assigns 4h SLA. |
| **TC-05** | **Downstream On-Call Dispatch Failure** | P1 escalation webhook returns HTTP 500 Internal Error. | Continue on Fail catches failure; constructs DLQ alert record in Google Sheets; dispatches secondary backup notification. |

---

### 7. Evaluator's Secret Grilling & Defense Guide (Deepesh Jain)
* **Question 1:** *"In your business hours algorithm, walk me through how you handled the boundary condition where an event arrives at 16:59:59 on Friday. How did you prevent the clock from overflowing into Saturday?"*
  * **Expected Answer:** The algorithm calculates remaining business minutes in the current day (`17:00 - currentTime`). If required SLA minutes exceed the remaining day window, it consumes the remaining day minutes, advances the date to the next business day (skipping weekends/holidays), resets the cursor to 09:00:00, and repeats until remaining SLA minutes reach 0.
* **Question 2:** *"Why is it essential to explicitly define the IANA timezone `America/New_York` in Luxon rather than relying on system local time?"*
  * **Expected Answer:** If running on cloud container instances (Docker/Kubernetes), system time is locked to UTC or host time, and server timezones do not automatically observe North American Daylight Saving Time (EDT/EST) rules. Explicitly declaring `America/New_York` ensures Luxon manages daylight saving shifts seamlessly.

