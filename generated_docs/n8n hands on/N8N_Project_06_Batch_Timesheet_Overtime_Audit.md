# n8n Automation Engineering — Assessment Project 6
## Batch Timesheet & Overtime Discrepancy Auditing System

## 💡 Project Understanding: What Needs to be Built Using the System

### 1. The Business Problem & Automation Goal
In corporate payroll and human resource operations, contractor and employee timesheets must be audited at the close of every weekly pay cycle. Payroll administrators must manually calculate cumulative daily hours across Monday through Friday, identify employees exceeding the 40-hour regular threshold to calculate overtime compensation, and flag contractors logging fewer than 30 hours for non-compliance investigations. Doing this manually across hundreds of spreadsheet rows causes significant payroll delays, human calculation errors, and compliance discrepancies.

The goal of this project is to build an automated **Batch Timesheet and Overtime Auditing Pipeline** in n8n. The workflow triggers on a scheduled recurrence (or on-demand during testing), reads submitted timesheets from a Google Sheet, iterates sequentially through employee records using the `Split in Batches` node, executes JavaScript mathematical expressions to calculate total weekly hours and overtime, determines compliance audit status (`OVERTIME`, `UNDER_HOURS`, or `NORMAL`), writes audit flags directly back to the spreadsheet, and compiles an executive payroll digest email delivered via Gmail to the payroll department.

### 2. System Components & Architecture
* **Trigger Layer (Schedule Trigger & Manual Trigger):** Weekly recurrence trigger configured for Friday at 18:00 (`0 18 * * 5`), with a parallel Manual Trigger for practical evaluation.
* **Intake Query (Google Sheets Node):** Reads all rows from `Timesheet_Audit_Master` for the active pay cycle.
* **Batch Processing (Split in Batches Node):** Iterates through timesheets one by one (batch size: 1) to ensure safe formula execution and individual row updating without cell collision.
* **Arithmetic & Logic Engine (Edit Fields / Code Node):**
  * Evaluates total weekly hours: $Mon + Tue + Wed + Thu + Fri$.
  * Calculates overtime hours: $(TotalHours > 40) ? (TotalHours - 40) : 0$.
  * Resolves compliance tag: `OVERTIME` if $>40$, `UNDER_HOURS` if $<30$, otherwise `NORMAL`.
* **State Persistence (Google Sheets Node):** Updates the specific employee row in `Timesheet_Audit_Master` by matching on `Emp_ID`, recording `Total_Hours`, `Overtime_Hours`, and `Audit_Status`.
* **Loop Controller:** Continues the cycle until all employee records are audited.
* **Automated Digest Dispatch (Gmail Node):** Connected to the `Done` port of the batch loop; sends a formatted HTML summary table to `payroll@company.com` detailing all flagged employees.

### 3. Architecture & Data Flow Diagram
```
[ Schedule Trigger: Friday 18:00 ] ──┐
                                     ├──> [ Google Sheets: Read All Timesheet Rows ]
[ Manual Trigger: On-Demand Test ] ──┘          │ (Sheet: Timesheet_Audit_Master)
                                                ▼
                                     [ Split in Batches: Batch Size 1 ] <──────┐
                                                │                              │
                                                ▼                              │
                                     [ Edit Fields: Formula Calculator ]       │
                                       * TotalHours = Mon+Tue+Wed+Thu+Fri      │
                                       * OvertimeHours = Max(0, Total - 40)    │
                                       * AuditStatus = OVERTIME / UNDER / NORMAL
                                                │                              │
                                                ▼                              │
                                     [ Google Sheets: Update Row by Emp_ID ]   │
                                       (Write TotalHours, Overtime, Status)    │
                                                │                              │
                                                └──── (Loop Back Next Record) ─┘
                                                │
                                                ▼ (Batch Complete: Done Output)
                                     [ Gmail: Send Payroll Audit Digest HTML ]
```

---

## Assessment Governance & Execution Charter

### 📌 Key Assessment Parameters

| Parameter | Specification |
| :--- | :--- |
| **Project Code** | **N8N-PRJ-06** |
| **Allocated Timeframe** | **2.0 Hours** (Time-boxed practical assessment) |
| **Lead Assessor & Reviewer** | **Deepesh Jain** (Course Lead / Lead Evaluator) |
| **Passing Score Threshold** | Minimum **70 / 100 points** (100% compliance on Zero-Tolerance Gates) |
| **Submission Format** | Exported workflow `.json`, Google Sheets link, test execution matrix, and walkthrough video |

### 1. What Gets Assessed
* Configuration of weekly schedule triggers and manual test triggers.
* Bulk reading of spreadsheet rows via Google Sheets API.
* Batch processing of tabular data with Split in Batches.
* Correct mathematical expressions calculating total and overtime hours.
* In-place row updates in Google Sheets matching by a unique key (`Emp_ID`).
* Loop completion handling and generation of an aggregated HTML email report.

### 📦 Mandatory Submission Package Specifications
1. **n8n Workflow JSON File (`.json`):** Exported workflow file with descriptive node names and visual annotations.
2. **Supporting Documentation & Test Execution Matrix:** Google Sheet with raw input hours and updated calculated values, plus test payload logs.
3. **Recorded Walkthrough Video (5–7 minutes):** Screen recording showing:
   * Google Sheet initial state with blank `Total_Hours` and `Audit_Status`.
   * Live workflow run calculating hours across multiple rows.
   * Google Sheet updating with calculated overtime and audit flags.
   * Receipt of the completed payroll digest email in Gmail.

### 2. Official 100-Point Scoring Rubric

| Evaluation Dimension | Points | Scoring Criteria |
| :--- | :---: | :--- |
| **Functional Delivery** | **35** | Accurately reads timesheets, calculates hours, updates Google Sheets rows, and dispatches the payroll summary email. |
| **Mathematical Expressions & Logic** | **25** | Correct formulas for total hours and overtime; robust conditional expressions assigning audit statuses. |
| **Batch Looping & Row Updates** | **15** | Split in Batches iterates smoothly; Google Sheets updates match strictly by `Emp_ID` without overwriting unrelated data. |
| **Google Sheets & Gmail Integration** | **15** | Accurate column mapping in spreadsheet; well-formatted HTML email summary table. |
| **Testing Evidence & Traceability** | **10** | Documented test execution runs (TC-001 to TC-003) for overtime, normal, and under-hour candidates. |
| **Code Hygiene & Oral Defense** | **5** | Clean visual arrangement, sticky notes, and thorough oral explanation of mathematical logic during review. |
| **Total** | **100** | **Passing Score: 70.0 / 100.0** |

### 🛑 Zero-Tolerance Quality Gates (Immediate Auto-Fail)
* **Gate 1: Inverted Overtime Calculations:** Calculating negative overtime values or subtracting regular hours incorrectly.
* **Gate 2: Bulk Cell Overwrite Collision:** Updating the wrong row due to missing or mismatched `Emp_ID` matching criteria.
* **Gate 3: Unbounded Looping:** Forgetting loop back hook or exit connection, causing infinite execution.

---

## Project Requirements Specification

### 1. Document Control
| Field | Value |
| :--- | :--- |
| Document Title | Requirement Document: Batch Timesheet & Overtime Discrepancy Auditing System |
| Course | n8n Hands-On Automation Course (Topics 1–15) |
| Author / Reviewer | **Deepesh Jain** (Course Lead / Lead Evaluator) |
| Timeframe | **2.0 Hours** |
| Status | Approved for Learner Assessment |

### 2. Business Requirements Document (BRD)
* **BRD-001 (Automated Weekly Execution):** System must run at the end of each work week (Friday evening).
* **BRD-002 (Accurate Overtime Computation):** Hours worked over 40 must be isolated as overtime for premium pay computation.
* **BRD-003 (Compliance Flagging):** Under-hour records ($< 30$ hours) must be highlighted for attendance review.
* **BRD-004 (Payroll Transparency):** A compiled summary must be delivered to the payroll team.

### 3. Product Requirements Document (PRD)
* **PRD-001:** Schedule Trigger configured with Cron `0 18 * * 5`.
* **PRD-002:** Google Sheets node fetching all rows from `Timesheet_Audit_Master`.
* **PRD-003:** Split in Batches node configured with batch size `1`.
* **PRD-004:** Edit Fields node executing arithmetic operations.
* **PRD-005:** Google Sheets node updating row where `Emp_ID = $json.Emp_ID`.
* **PRD-006:** Gmail node sending digest email upon loop completion.

### 4. Software Requirements Specification (SRS)

#### 4.1 Functional Requirements
* **FR-001 (Ingest Raw Timesheets):** Read columns `Emp_ID`, `Emp_Name`, `Mon_Hours`, `Tue_Hours`, `Wed_Hours`, `Thu_Hours`, `Fri_Hours`.
* **FR-002 (Batch Iteration):** Pass candidate records into Split in Batches (Batch Size: 1).
* **FR-003 (Mathematical Computation):**
  * `total_hours`: `={{ Number($json.Mon_Hours) + Number($json.Tue_Hours) + Number($json.Wed_Hours) + Number($json.Thu_Hours) + Number($json.Fri_Hours) }}`
  * `overtime_hours`: `={{ $json.total_hours > 40 ? $json.total_hours - 40 : 0 }}`
  * `audit_status`: `={{ $json.total_hours > 40 ? 'OVERTIME' : ($json.total_hours < 30 ? 'UNDER_HOURS' : 'NORMAL') }}`
* **FR-004 (Google Sheets Update):** Update row by matching `Emp_ID`, setting `Total_Hours`, `Overtime_Hours`, `Audit_Status`, and `Audited_At = $now`.
* **FR-005 (Loop Cycle):** Connect update output back to Split in Batches until all items are completed.
* **FR-006 (Digest Email):** On `Done` port, send summary email to `payroll-team@company.com`.

#### 4.2 Non-Functional Requirements
* **NFR-001 (Precision):** Calculations must handle fractional decimal hours (e.g. 7.5 hours) accurately without rounding errors.
* **NFR-002 (Data Safety):** Existing input columns (`Mon_Hours` through `Fri_Hours`) must remain untouched during updates.

---

## Technical Specifications & Integration Details

### 1. Google Sheets Data Schema (`Timesheet_Audit_Master`)
| Column Name | Data Type | Required | Sample Value | Description |
| :--- | :--- | :---: | :--- | :--- |
| `Emp_ID` | String | Yes | `EMP-304` | Unique employee identifier |
| `Emp_Name` | String | Yes | `Michael Chang` | Employee full name |
| `Mon_Hours` | Number | Yes | `9.0` | Monday logged hours |
| `Tue_Hours` | Number | Yes | `9.0` | Tuesday logged hours |
| `Wed_Hours` | Number | Yes | `9.0` | Wednesday logged hours |
| `Thu_Hours` | Number | Yes | `9.0` | Thursday logged hours |
| `Fri_Hours` | Number | Yes | `8.0` | Friday logged hours |
| `Total_Hours` | Number | Yes | `44.0` | Computed cumulative hours |
| `Overtime_Hours`| Number | Yes | `4.0` | Computed overtime |
| `Audit_Status` | String | Yes | `OVERTIME` | `OVERTIME` / `UNDER_HOURS` / `NORMAL` |
| `Audited_At` | DateTime | Yes | `2026-10-16 18:00:15` | Timestamp stamped on completion |

### 2. Node Expression Formulas
* **Total Hours Formula:**
  ```javascript
  ={{ Number($json.Mon_Hours) + Number($json.Tue_Hours) + Number($json.Wed_Hours) + Number($json.Thu_Hours) + Number($json.Fri_Hours) }}
  ```
* **Overtime Calculation:**
  ```javascript
  ={{ Number($json.total_hours) > 40 ? Number($json.total_hours) - 40 : 0 }}
  ```
* **Audit Status Tagging:**
  ```javascript
  ={{ Number($json.total_hours) > 40 ? 'OVERTIME' : (Number($json.total_hours) < 30 ? 'UNDER_HOURS' : 'NORMAL') }}
  ```

---

## Test Execution Matrix

| Test ID | Test Scenario | Input Data | Expected Outcome | Execution Evidence Required |
| :--- | :--- | :--- | :--- | :--- |
| **TC-001** | **Overtime Employee (44 Hours)** | Daily hours: `9, 9, 9, 9, 8` | Total: `44.0`, Overtime: `4.0`, Status: `OVERTIME`. Sheet updated correctly. | Screenshot of updated row in Google Sheets |
| **TC-002** | **Under-Hours Employee (25 Hours)**| Daily hours: `5, 5, 5, 5, 5` | Total: `25.0`, Overtime: `0.0`, Status: `UNDER_HOURS`. Sheet updated correctly. | Screenshot of updated row in Google Sheets |
| **TC-003** | **Normal Full-Time (40 Hours)** | Daily hours: `8, 8, 8, 8, 8` | Total: `40.0`, Overtime: `0.0`, Status: `NORMAL`. Sheet updated correctly. | Screenshot of updated row in Google Sheets |

---

## 📌 Candidate Pre-Submission Checklist
- [ ] Workflow is exported as `N8N_PRJ_06_Timesheet_Audit.json`.
- [ ] Google Sheet contains test rows representing Overtime, Under-Hours, and Normal cases.
- [ ] Mathematical formulas in Edit Fields handle decimal numbers accurately.
- [ ] Row update correctly targets rows using `Emp_ID`.
- [ ] 5-minute video walkthrough demonstrates batch iteration and Gmail summary delivery.
