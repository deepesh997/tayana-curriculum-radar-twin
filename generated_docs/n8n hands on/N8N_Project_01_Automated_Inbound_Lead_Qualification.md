# n8n Automation Engineering — Assessment Project 1
## Automated Inbound Lead Qualification & CRM Sync System

## 💡 Project Understanding: What Needs to be Built Using the System

### 1. The Business Problem & Automation Goal
Inbound marketing leads generated from marketing campaigns and web forms arrive in high volumes and variable quality. Sales Development Representatives (SDRs) waste hours manually cleaning contact information, verifying email domains, and evaluating budget sizes before reaching out. High-value enterprise prospects often wait hours for a reply, resulting in lost sales opportunities.

The goal of this project is to build an automated, real-time **Inbound Lead Qualification and CRM Sync Pipeline** using n8n. The system captures lead form submissions via webhooks, normalizes and validates prospect data, evaluates lead tiers based on company budget thresholds, logs the prospect into a central Google Sheets CRM ledger, and delivers tailored communications: an immediate branded welcome email with collateral to the prospect, and an urgent high-priority alert to the sales team for high-value leads.

### 2. System Components & Architecture
* **Intake Layer (n8n Webhook Node):** An automated HTTP `POST` webhook endpoint that receives JSON submissions from external landing pages.
* **Data Cleansing & Normalization (Edit Fields / Set Node):** Trims leading/trailing whitespace, standardizes email addresses to lowercase, formats phone numbers, and generates an auditable unique `Lead_ID`.
* **Qualification & Business Logic (IF Node):** Evaluates the normalized budget:
  * **Tier 1 (Enterprise / High Value):** Budget $\ge \$5,000$.
  * **Tier 2 (Standard / SMB):** Budget $< \$5,000$.
* **Enterprise Storage (Google Sheets Node):** Appends every valid lead submission into the `Lead_Master_Tracker` spreadsheet with submission timestamp, tier classification, and lifecycle status (`New`).
* **Automated Communication Layer (Gmail Node):**
  * **To Lead:** Branded welcome confirmation with corporate resources.
  * **To Sales Team:** Real-time lead dispatch for Tier 1 prospects with full company profile and budget figures.
* **Error Resilience:** Catch mechanics to log malformed payloads and prevent workflow crashes.

### 3. Architecture & Data Flow Diagram
```
[ Inbound Landing Page ]
         │ (HTTP POST JSON)
         ▼
[ Webhook Node: /v1/lead-intake ]
         │
         ▼
[ Edit Fields: Data Sanitization ] ──> Clean email, generate Lead_ID, timestamp
         │
         ▼
[ IF Node: Budget >= $5,000 ]
         ├── TRUE  ──> [ Set: Tier 1 - High Value ] ──┐
         └── FALSE ──> [ Set: Tier 2 - Standard ]   ──┤
                                                      ▼
[ Google Sheets: Append Row ] <───────────────────────┘
  (Sheet: Lead_Master_Tracker)
         │
         ▼
[ Branching Notification Router ]
         ├──> [ Gmail: Lead Welcome Email ] (All Leads)
         └──> [ Gmail: SDR Hot Lead Alert ] (Tier 1 Leads Only)
         │
         ▼
[ Respond to Webhook Node ] ──> HTTP 200 {"status": "success", "lead_id": "LEAD-..."}
```

---

## Assessment Governance & Execution Charter

### 📌 Key Assessment Parameters

| Parameter | Specification |
| :--- | :--- |
| **Project Code** | **N8N-PRJ-01** |
| **Allocated Timeframe** | **1.5 Hours** (Time-boxed practical assessment) |
| **Lead Assessor & Reviewer** | **Deepesh Jain** (Course Lead / Lead Evaluator) |
| **Passing Score Threshold** | Minimum **70 / 100 points** (100% compliance on Zero-Tolerance Gates) |
| **Submission Format** | Exported workflow `.json`, Google Sheets link, test execution matrix, and walkthrough video |

### 1. What Gets Assessed
* Webhook configuration (POST method, JSON response).
* Data sanitization and dynamic expressions in Edit Fields.
* Conditional qualification routing using the IF node.
* Accurate Google Sheets column mapping and status logging.
* Rich HTML Gmail generation and dual notification logic.
* Input validation and failure handling.

### 📦 Mandatory Submission Package Specifications
1. **n8n Workflow JSON File (`.json`):** Clean export of the workflow with properly labeled nodes and sticky-note annotations.
2. **Supporting Documentation & Test Execution Matrix:** Link to the live Google Sheet, schema definition, and execution evidence for Tier 1, Tier 2, and invalid input scenarios.
3. **Recorded Walkthrough Video (5–7 minutes):** Screen recording with voiceover demonstrating:
   * Architecture and expression formulas.
   * Live trigger via Postman / curl showing instant Google Sheets insert and Gmail delivery.
   * Live demonstration of Tier 1 vs Tier 2 routing.

### 2. Official 100-Point Scoring Rubric

| Evaluation Dimension | Points | Scoring Criteria |
| :--- | :---: | :--- |
| **Functional Delivery** | **35** | Webhook intake, qualification logic, Google Sheets append, and dual Gmail dispatch work end-to-end without flaws. |
| **Data Mapping & Expressions** | **20** | Clean expressions for `Lead_ID` generation, email lowercasing, and budget parsing without hardcoded values. |
| **Reliability & Validation** | **15** | Validates required fields; returns proper HTTP status codes; handles invalid budgets gracefully. |
| **Google Sheets & Gmail Integration** | **15** | Correct column alignment in sheets; well-designed responsive HTML email templates. |
| **Testing Evidence & Traceability** | **10** | Documented test runs (TC-001 to TC-003) with verifiable n8n execution IDs and timestamps. |
| **Code Hygiene & Oral Defense** | **5** | Descriptive node names, clean layout, and clear explanation during technical review. |
| **Total** | **100** | **Passing Score: 70.0 / 100.0** |

### 🛑 Zero-Tolerance Quality Gates (Immediate Auto-Fail)
* **Gate 1: Exposed Credentials:** Hardcoding raw Google OAuth tokens, API keys, or personal passwords in workflow nodes.
* **Gate 2: Silent Flow Crashes:** Workflow terminating unexpectedly on malformed payloads without returning an HTTP response or logging errors.
* **Gate 3: Fabricated Execution Proof:** Submitting static mockups without verifiable live n8n execution IDs and live Google Sheet rows.

---

## Project Requirements Specification

### 1. Document Control
| Field | Value |
| :--- | :--- |
| Document Title | Requirement Document: Automated Inbound Lead Qualification & CRM Sync System |
| Course | n8n Hands-On Automation Course (Topics 1–15) |
| Author / Reviewer | **Deepesh Jain** (Course Lead / Lead Evaluator) |
| Timeframe | **1.5 Hours** |
| Status | Approved for Learner Assessment |

### 2. Business Requirements Document (BRD)
* **BRD-001 (Immediate Intake):** System must capture inbound web leads in real-time with response times under 2 seconds.
* **BRD-002 (Automated Qualification):** System must categorize prospects into Tier 1 ($\ge \$5,000$) or Tier 2 ($< \$5,000$) to prioritize sales outreach.
* **BRD-003 (CRM Auditability):** All leads must be stored in a centralized Google Sheet with unique tracking IDs.
* **BRD-004 (Dual Engagement):** Prospects must receive immediate confirmation; sales teams must be notified instantly for high-value leads.

### 3. Product Requirements Document (PRD)
* **PRD-001:** An HTTP POST webhook endpoint accessible for webform integration.
* **PRD-002:** Robust data normalizer converting emails to lowercase and generating `LEAD-YYYYMMDD-XXXX` IDs.
* **PRD-003:** Conditional branching node routing by budget.
* **PRD-004:** Integration with Google Sheets API for appending new lead records.
* **PRD-005:** Integration with Gmail API for automated email dispatch.

### 4. Software Requirements Specification (SRS)

#### 4.1 Functional Requirements
* **FR-001 (Intake Webhook):** n8n Webhook node listens on `/v1/lead-intake` for `POST` requests.
* **FR-002 (Data Normalization):** Generate unique `Lead_ID` using `='LEAD-' + $now.toFormat('yyyyMMdd') + '-' + Math.floor(1000 + Math.random() * 9000)`. Trim full name and convert email to lowercase.
* **FR-003 (Tier Evaluation):** IF node checks `{{ Number($json.budget) >= 5000 }}`. Assign `Tier 1 - High Value` on True, `Tier 2 - Standard` on False.
* **FR-004 (Google Sheets Write):** Append row to `Lead_Master_Tracker` with all sanitized columns and status `New`.
* **FR-005 (Lead Welcome Email):** Send HTML email to `{{ $json.email }}` confirming inquiry receipt.
* **FR-006 (SDR High-Priority Alert):** If Tier 1, dispatch internal alert email to `sales-team@company.com` with prospect details and budget.
* **FR-007 (Immediate Response):** Return HTTP 200 with JSON payload `{"status": "success", "lead_id": "{{ $json.Lead_ID }}"}`.

#### 4.2 Non-Functional Requirements
* **NFR-001 (Performance):** Webhook execution and response must complete within 2,000 ms.
* **NFR-002 (Security):** Zero plain credentials stored in node definitions.
* **NFR-003 (Maintainability):** All nodes must have intuitive names (e.g., `Normalize_Lead_Data`, `Evaluate_Budget_Tier`).

---

## Technical Specifications & Integration Details

### 1. Google Sheets Data Schema (`Lead_Master_Tracker`)
| Column Name | Data Type | Required | Sample Value | Description |
| :--- | :--- | :---: | :--- | :--- |
| `Lead_ID` | String | Yes | `LEAD-20261016-4821` | Autogenerated unique ID |
| `Submission_Date` | DateTime | Yes | `2026-10-16 14:35:10` | Timestamp of webhook receipt |
| `Full_Name` | String | Yes | `Sarah Jenkins` | Trimmed and title-cased name |
| `Work_Email` | String | Yes | `s.jenkins@acmecorp.com` | Lowercased work email |
| `Company_Name` | String | Yes | `Acme Corporation` | Lead company |
| `Budget_USD` | Number | Yes | `12500` | Normalized integer budget |
| `Lead_Tier` | String | Yes | `Tier 1 - High Value` | Resolved qualification tier |
| `Status` | String | Yes | `New` | Operational CRM lifecycle state |

### 2. Sample Inbound Webhook Payload (JSON)
```json
{
  "full_name": "  Sarah Jenkins  ",
  "email": "S.JENKINS@AcmeCorp.COM",
  "company_name": "Acme Corporation",
  "budget": 12500,
  "inquiry_details": "Interested in enterprise automation deployment for 200 users."
}
```

### 3. Node Expression Formulas
* **Lead ID Expression:**
  ```javascript
  ='LEAD-' + $now.toFormat('yyyyMMdd') + '-' + Math.floor(1000 + Math.random() * 9000)
  ```
* **Email Sanitization Expression:**
  ```javascript
  ={{ $json.body.email.toLowerCase().trim() }}
  ```
* **Name Sanitization Expression:**
  ```javascript
  ={{ $json.body.full_name.trim() }}
  ```

---

## Test Execution Matrix

| Test ID | Test Scenario | Input Data | Expected Outcome | Execution Evidence Required |
| :--- | :--- | :--- | :--- | :--- |
| **TC-001** | **Tier 1 Lead (Happy Path)** | Budget: `$12,500`, valid email and name | Row created with `Tier 1`; Lead receives welcome email; SDR receives hot lead email. | Screenshot of Google Sheet row + 2 Gmail messages + Execution ID |
| **TC-002** | **Tier 2 Lead (Standard)** | Budget: `$2,500`, valid email and name | Row created with `Tier 2`; Lead receives welcome email; SDR email is skipped. | Screenshot of Google Sheet row + 1 Gmail message + Execution ID |
| **TC-003** | **Malformed Email / Missing Budget** | Budget: `null`, email: `"invalid-email"` | Webhook catches error or defaults to `Tier 2 - Review`; logs to sheet. | n8n Error Trigger log or validation branch execution screenshot |

---

## 📌 Candidate Pre-Submission Checklist
- [ ] Workflow is exported as `N8N_PRJ_01_Lead_Qualification.json`.
- [ ] Google Sheet has identical column headers as specified in the schema.
- [ ] All credentials use n8n credential managers (zero hardcoded passwords/tokens).
- [ ] Both TC-001 and TC-002 have been executed and verified live.
- [ ] 5-minute video walkthrough recorded and link prepared.
