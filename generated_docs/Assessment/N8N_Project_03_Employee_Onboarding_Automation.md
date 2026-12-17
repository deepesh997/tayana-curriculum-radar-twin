# n8n Automation Engineering — Assessment Project 3
## Employee Onboarding Automation & Department Welcome Dispatcher

## 💡 Project Understanding: What Needs to be Built Using the System

### 1. The Business Problem & Automation Goal
When a company hires new personnel, Human Resources logs candidate records into a centralized spreadsheet. Different departments—such as **Engineering**, **Sales**, and **HR/Operations**—require distinctly different onboarding materials, system credentials, security policies, and manager welcome messages. Manually sending personalized welcome packages to each new hire is time-consuming, prone to human oversight (such as sending sales playbooks to software developers), and creates poor initial impressions for new joiners.

The goal of this project is to build an automated **Employee Onboarding & Department Dispatcher Pipeline** in n8n. The workflow reads pending employee rows from Google Sheets (`Status = "Pending"`), loops through candidates using the `Split in Batches` node, evaluates the employee's department using a multi-way `Switch Node`, dynamically compiles tailored onboarding instructions and links, dispatches a personalized HTML welcome email via Gmail, and updates the employee's record status to `"Onboarded"` in Google Sheets with a completion timestamp.

### 2. System Components & Architecture
* **Trigger Layer (Schedule / Manual Trigger):** Periodic schedule trigger (e.g. daily at 09:00 AM) or Manual Trigger for on-demand execution.
* **Intake Query (Google Sheets Node):** Reads rows from `Employee_Onboarding_Register` where `Status` equals `Pending`.
* **Batch Processing (Split in Batches Node):** Iterates through pending employees one-by-one to ensure dedicated tracking, per-record exception containment, and rate limit protection.
* **Department Routing (Switch Node):** Inspects `{{ $json.Department }}` and routes execution down one of three distinct branches:
  * **Branch 1 (Engineering):** Injects GitHub organization setup, DevOps tooling guides, and senior tech mentor contact.
  * **Branch 2 (Sales):** Injects CRM login instructions, territory playbooks, and quota documentation.
  * **Branch 3 (Operations / HR - Default):** Injects corporate HR handbook, benefits enrollment portal, and time-tracking instructions.
* **Communication Layer (Gmail Node):** Formats and sends a rich HTML email personalized with the employee's name, role title, and department-specific package.
* **State Update (Google Sheets Node):** Updates the matching row in Google Sheets, marking `Status = "Onboarded"` and stamping `Onboarded_At = Now()`.

### 3. Architecture & Data Flow Diagram
```
[ Schedule / Manual Trigger ]
         │
         ▼
[ Google Sheets: Read Pending Hires ] ──> Query where (Status == "Pending")
         │
         ▼
[ Split in Batches: Batch Size 1 ] <──────────────────────────────────┐
         │                                                            │
         ▼                                                            │
[ Switch Node: Route by Department ]                                  │
   ├── Case 1: "Engineering" ──> [ Set: Engineering Materials & Repo ] │
   ├── Case 2: "Sales"       ──> [ Set: CRM Guide & Sales Playbook ]  │
   └── Default: "HR/Ops"     ──> [ Set: Standard Benefits & Handbook ]│
         │                                                            │
         ▼                                                            │
[ Gmail Node: Send Department Welcome Email ]                         │
         │                                                            │
         ▼                                                            │
[ Google Sheets: Update Row ]                                         │
   (Match Employee_ID -> Set Status = "Onboarded", Stamped Time)      │
         │                                                            │
         └─── (Loop Back Next Candidate) ─────────────────────────────┘
         │
         ▼ (Loop Complete: Done Output)
[ Gmail: HR Admin Notification ] ──> Sends summary count of onboarded personnel
```

---

## Assessment Governance & Execution Charter

### 📌 Key Assessment Parameters

| Parameter | Specification |
| :--- | :--- |
| **Project Code** | **N8N-PRJ-03** |
| **Allocated Timeframe** | **2.0 Hours** (Time-boxed practical assessment) |
| **Lead Assessor & Reviewer** | **Deepesh Jain** (Course Lead / Lead Evaluator) |
| **Passing Score Threshold** | Minimum **70 / 100 points** (100% compliance on Zero-Tolerance Gates) |
| **Submission Format** | Exported workflow `.json`, Google Sheets link, test execution matrix, and walkthrough video |

### 1. What Gets Assessed
* Reading and filtering specific rows from Google Sheets based on criteria.
* Batch processing of tabular data with Split in Batches.
* Multi-branch routing using the Switch node (String equals comparison).
* Dynamic string interpolation in Edit Fields and Gmail message bodies.
* In-place row updates in Google Sheets matching by a unique key (`Employee_ID`).
* Loop termination and handling of empty result sets.

### 📦 Mandatory Submission Package Specifications
1. **n8n Workflow JSON File (`.json`):** Exported workflow file with cleanly aligned and documented nodes.
2. **Supporting Documentation & Test Execution Matrix:** Google Sheet with test employee rows before and after execution, plus documented test results.
3. **Recorded Walkthrough Video (5–7 minutes):** Screen recording showing:
   * Google Sheet initial state with `Pending` records.
   * Live workflow run showing department routing in action.
   * Verification of delivered emails across Engineering, Sales, and HR joiners.
   * Verification that Google Sheet rows transitioned from `Pending` to `Onboarded`.

### 2. Official 100-Point Scoring Rubric

| Evaluation Dimension | Points | Scoring Criteria |
| :--- | :---: | :--- |
| **Functional Delivery** | **35** | Accurately polls pending hires, routes through Switch node, delivers department emails, and updates status to `Onboarded`. |
| **Switch Routing & Logic** | **20** | Multi-path Switch logic accurately differentiates departments and handles unexpected values with a clean default fallback. |
| **Batch Looping & State Sync** | **15** | Split in Batches operates reliably; Google Sheets row updates correctly match by `Employee_ID` without overwriting neighboring rows. |
| **Google Sheets & Gmail Integration** | **15** | Clean column mapping; professional, responsive HTML email layouts with dynamic variables. |
| **Testing Evidence & Traceability** | **10** | Documented test runs (TC-001 to TC-003) for all three department routes with matching n8n execution IDs. |
| **Code Hygiene & Oral Defense** | **5** | Clear naming convention, visual sticky notes, and thorough oral explanation of workflow mechanics. |
| **Total** | **100** | **Passing Score: 70.0 / 100.0** |

### 🛑 Zero-Tolerance Quality Gates (Immediate Auto-Fail)
* **Gate 1: Accidental Bulk Overwrites:** Updating the entire Google Sheet table with identical data instead of updating records by unique `Employee_ID`.
* **Gate 2: Email Spamming Loop:** Forgetting to update row status or loop condition, causing repeated emails to the same candidate.
* **Gate 3: Exposed Personal Secrets:** Storing plaintext email passwords in workflow bodies rather than using n8n OAuth credentials.

---

## Project Requirements Specification

### 1. Document Control
| Field | Value |
| :--- | :--- |
| Document Title | Requirement Document: Employee Onboarding Automation & Department Welcome Dispatcher |
| Course | n8n Hands-On Automation Course (Topics 1–15) |
| Author / Reviewer | **Deepesh Jain** (Course Lead / Lead Evaluator) |
| Timeframe | **2.0 Hours** |
| Status | Approved for Learner Assessment |

### 2. Business Requirements Document (BRD)
* **BRD-001 (Automated Intake):** System must scan HR records and detect newly registered employees needing onboarding.
* **BRD-002 (Department Customization):** Onboarding packages must be customized specifically for Engineering, Sales, and General Operations.
* **BRD-003 (Status Tracking):** Every processed candidate must be marked as `Onboarded` with an audit timestamp to prevent duplicate sends.
* **BRD-004 (Graceful Handling):** When no pending candidates exist, the workflow must exit cleanly without throwing errors.

### 3. Product Requirements Document (PRD)
* **PRD-001:** Google Sheets node configured with `Get Many Rows` filtered by `Status = Pending`.
* **PRD-002:** Split in Batches node configured with batch size `1`.
* **PRD-003:** Switch node configured with 3 output routes based on `Department`.
* **PRD-004:** Edit Fields nodes dynamically populating department-specific links.
* **PRD-005:** Gmail node sending customized HTML emails.
* **PRD-006:** Google Sheets node updating row where `Employee_ID = $json.Employee_ID`.

### 4. Software Requirements Specification (SRS)

#### 4.1 Functional Requirements
* **FR-001 (Read Pending Records):** Read `Employee_Onboarding_Register` where `Status` equals `Pending`.
* **FR-002 (Batch Iteration):** Pass candidate records into Split in Batches (Batch Size: 1).
* **FR-003 (Department Switching):**
  * Output 0 (Engineering): `{{ $json.Department.toLowerCase() == 'engineering' }}`
  * Output 1 (Sales): `{{ $json.Department.toLowerCase() == 'sales' }}`
  * Output 2 (Default): All other departments.
* **FR-004 (Personalized Content Injection):** Dynamically set `Handbook_Link`, `Department_Mentor`, and `Setup_Instructions`.
* **FR-005 (Email Dispatch):** Send HTML email to `{{ $json.Personal_Email }}` with subject `Welcome to the Team, {{ $json.Full_Name }}!`.
* **FR-006 (Status Update):** In Google Sheets, update `Status = Onboarded` and `Processed_At = $now`.
* **FR-007 (Loop Cycle):** Connect update output back to Split in Batches until all items are completed.

#### 4.2 Non-Functional Requirements
* **NFR-001 (Data Integrity):** Status update must occur only AFTER email delivery is verified.
* **NFR-002 (Resilience):** Unrecognized department strings must safely fall back to the General HR welcome package.

---

## Technical Specifications & Integration Details

### 1. Google Sheets Data Schema (`Employee_Onboarding_Register`)
| Column Name | Data Type | Required | Sample Value | Description |
| :--- | :--- | :---: | :--- | :--- |
| `Employee_ID` | String | Yes | `EMP-1082` | Unique employee identifier |
| `Full_Name` | String | Yes | `David Miller` | Employee full name |
| `Personal_Email`| String | Yes | `david.miller.test@gmail.com` | Destination inbox |
| `Department` | String | Yes | `Engineering` | Routing criteria |
| `Role_Title` | String | Yes | `Frontend Developer` | Injected into email body |
| `Status` | String | Yes | `Pending` ➔ `Onboarded` | Workflow lifecycle state |
| `Processed_At` | DateTime | No | `2026-10-16 14:30:00` | Timestamp stamped on completion |

### 2. Department Materials Lookup Matrix
| Department | Kit Title | Included Documentation |
| :--- | :--- | :--- |
| **Engineering** | Engineering Tech Stack & Setup | GitHub org invite, AWS sandbox link, IDE styling guide |
| **Sales** | Sales Acceleration & CRM Kit | HubSpot CRM login guide, Q4 territory matrix, pitch deck |
| **Operations / HR** | General Employee Welcome Kit | HR benefits portal, holiday calendar, payroll direct deposit form |

### 3. Node Expression Formulas
* **Department Condition in Switch Node:**
  ```javascript
  ={{ $json.Department.trim().toLowerCase() }}
  ```
* **Status Timestamp Formula:**
  ```javascript
  ={{ $now.toFormat('yyyy-MM-dd HH:mm:ss') }}
  ```

---

## Test Execution Matrix

| Test ID | Test Scenario | Input Data | Expected Outcome | Execution Evidence Required |
| :--- | :--- | :--- | :--- | :--- |
| **TC-001** | **Engineering New Hire** | Dept: `Engineering`, Status: `Pending` | Receives GitHub/DevOps welcome email; row status updated to `Onboarded`. | Screenshot of email content + updated Google Sheet row |
| **TC-002** | **Sales New Hire** | Dept: `Sales`, Status: `Pending` | Receives CRM/Sales playbook email; row status updated to `Onboarded`. | Screenshot of email content + updated Google Sheet row |
| **TC-003** | **Zero Pending Records** | Sheet contains 0 `Pending` rows | Workflow executes, detects empty array, and terminates without crashing. | n8n execution log showing clean zero-item completion |

---

## 📌 Candidate Pre-Submission Checklist
- [ ] Workflow is exported as `N8N_PRJ_03_Employee_Onboarding.json`.
- [ ] Google Sheet contains at least 3 test rows covering Engineering, Sales, and Operations.
- [ ] Row update node matches specifically by `Employee_ID`.
- [ ] Verification that status changes from `Pending` to `Onboarded`.
- [ ] 5-minute video walkthrough demonstrates multi-department routing and live email receipt.
