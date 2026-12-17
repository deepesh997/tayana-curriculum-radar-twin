# n8n Automation Engineering — Assessment Project 8
## Vendor Invoice Payment Due-Date Tracker & Reminder Engine

## 💡 Project Understanding: What Needs to be Built Using the System

### 1. The Business Problem & Automation Goal
Finance and accounts payable (AP) departments process large volumes of vendor invoices every month. When payment due dates are tracked manually inside static spreadsheets, bills frequently slip past their payment window. This results in costly late-payment penalties, damaged supplier relationships, and missed early-settlement discounts. Conversely, making payments too early strains corporate cash flow.

The goal of this project is to build an automated **Accounts Payable Due-Date Guardian & Reminder Engine** in n8n. The workflow runs on a daily morning schedule (or on-demand during testing), reads unpaid vendor invoices from Google Sheets, loops through records using the `Split in Batches` node, computes the exact number of days remaining until the invoice due date using JavaScript date arithmetic, flags invoices that are overdue or due within 3 days, writes the reminder timestamp directly into the spreadsheet, and dispatches dynamic notification emails via Gmail to both the vendor and the internal accounting manager.

### 2. System Components & Architecture
* **Trigger Layer (Schedule Trigger & Manual Trigger):** Daily morning Cron trigger configured for 08:30 AM (`30 8 * * *`), combined with a parallel Manual Trigger for on-demand evaluator testing.
* **Intake Query (Google Sheets Node):** Reads all rows from `Vendor_Invoice_Ledger` where `Payment_Status` equals `Unpaid`.
* **Batch Execution (Split in Batches Node):** Processes unpaid invoices sequentially (batch size: 1) to allow per-record date evaluation, email notification, and timestamp tracking.
* **Date Arithmetic Engine (Edit Fields / Code Node):**
  * Extracts invoice due date string (`YYYY-MM-DD`).
  * Computes difference in days: $DaysRemaining = \lceil (DueDate - CurrentDate) / 86,400,000 \rceil$.
  * Assigns urgency tier: `OVERDUE` (Days $< 0$), `DUE_SOON` (Days $0$ to $3$), or `FUTURE` (Days $> 3$).
* **Conditional Filter (IF Node):** Verifies if `DaysRemaining <= 3`. Invoices meeting this condition proceed to the reminder pipeline; future invoices are skipped.
* **State Persistence (Google Sheets Node):** Updates the matching invoice row in `Vendor_Invoice_Ledger` by `Invoice_Number`, stamping `Last_Reminder_Sent = Now()` and recording `Days_Remaining`.
* **Communication Layer (Gmail Node):** Dispatches a structured invoice reminder email with bold invoice amounts, due dates, and remittance instructions.

### 3. Architecture & Data Flow Diagram
```
[ Schedule Trigger: Daily 08:30 AM ] ──┐
                                       ├──> [ Google Sheets: Read Unpaid Invoices ]
[ Manual Trigger: On-Demand Test ]   ──┘          │ (Filter: Payment_Status == "Unpaid")
                                                  ▼
                                      [ Split in Batches: Batch Size 1 ] <──────┐
                                                  │                             │
                                                  ▼                             │
                                      [ Edit Fields: Date Difference Math ]     │
                                        * DaysRemaining = (DueDate - Now)       │
                                        * Urgency = OVERDUE / DUE_SOON / FUTURE │
                                                  │                             │
                                                  ▼                             │
                                      [ IF Node: DaysRemaining <= 3? ]          │
                                         ├── TRUE (Due Soon or Overdue) ──┐     │
                                         │                                │     │
                                         │   [ Gmail: Send Reminder ]     │     │
                                         │              │                 │     │
                                         │   [ Google Sheets: Update ] ───┘     │
                                         │     (Stamp Last_Reminder_Sent)       │
                                         │                                      │
                                         └── FALSE (Future Invoice) ────────────┤
                                                                                │
                                                  ┌─────────────────────────────┘
                                                  │
                                                  └─── (Loop Back Next Invoice)
```

---

## Assessment Governance & Execution Charter

### 📌 Key Assessment Parameters

| Parameter | Specification |
| :--- | :--- |
| **Project Code** | **N8N-PRJ-08** |
| **Allocated Timeframe** | **2.0 Hours** (Time-boxed practical assessment) |
| **Lead Assessor & Reviewer** | **Deepesh Jain** (Course Lead / Lead Evaluator) |
| **Passing Score Threshold** | Minimum **70 / 100 points** (100% compliance on Zero-Tolerance Gates) |
| **Submission Format** | Exported workflow `.json`, Google Sheets link, test execution matrix, and walkthrough video |

### 1. What Gets Assessed
* Configuration of daily schedule triggers and manual test triggers.
* Filtered querying of spreadsheet rows in Google Sheets.
* Batch processing of tabular data with Split in Batches.
* Date manipulation and arithmetic using Luxon or JavaScript Date objects.
* Conditional branching isolating invoices within the 3-day reminder window.
* In-place row updates in Google Sheets matching by a unique key (`Invoice_Number`).
* Professional HTML reminder email formatting.

### 📦 Mandatory Submission Package Specifications
1. **n8n Workflow JSON File (`.json`):** Exported workflow file with clean node structure and sticky notes.
2. **Supporting Documentation & Test Execution Matrix:** Google Sheet populated with test invoices (overdue, due in 2 days, and due in 20 days), plus test logs.
3. **Recorded Walkthrough Video (5–7 minutes):** Screen recording showing:
   * Google Sheet initial state with test invoices.
   * Execution of date math expressions and IF condition filtering.
   * Verification of live reminder emails received and Google Sheet updated with reminder timestamps.

### 2. Official 100-Point Scoring Rubric

| Evaluation Dimension | Points | Scoring Criteria |
| :--- | :---: | :--- |
| **Functional Delivery** | **35** | Accurately polls unpaid invoices, calculates date differences, updates sheet timestamps, and sends emails for due/overdue bills. |
| **Date Arithmetic & Expressions** | **25** | Correct calculation of days remaining without off-by-one errors; accurate timezone handling. |
| **Batch Looping & Row Updates** | **15** | Split in Batches operates reliably; updates target the correct row using `Invoice_Number` without cell corruption. |
| **Google Sheets & Gmail Integration** | **15** | Spreadsheet columns correctly match schema; Gmail templates are clear, professional, and include invoice details. |
| **Testing Evidence & Traceability** | **10** | Documented test execution runs (TC-001 to TC-003) for overdue, due-soon, and future invoices. |
| **Code Hygiene & Oral Defense** | **5** | Clean visual arrangement, descriptive node names, and clear explanation during evaluator review. |
| **Total** | **100** | **Passing Score: 70.0 / 100.0** |

### 🛑 Zero-Tolerance Quality Gates (Immediate Auto-Fail)
* **Gate 1: Reminder Spamming (Future Invoices):** Sending reminder emails for invoices due far in the future (e.g. 30 days away) due to inverted date comparison.
* **Gate 2: Bulk Cell Overwrites:** Overwriting invoice amounts or vendor names due to misconfigured Google Sheets update node settings.
* **Gate 3: Hardcoded Personal Credentials:** Storing email account passwords in cleartext inside workflow bodies.

---

## Project Requirements Specification

### 1. Document Control
| Field | Value |
| :--- | :--- |
| Document Title | Requirement Document: Vendor Invoice Payment Due-Date Tracker & Reminder Engine |
| Course | n8n Hands-On Automation Course (Topics 1–15) |
| Author / Reviewer | **Deepesh Jain** (Course Lead / Lead Evaluator) |
| Timeframe | **2.0 Hours** |
| Status | Approved for Learner Assessment |

### 2. Business Requirements Document (BRD)
* **BRD-001 (Automated Daily Review):** System must scan all unpaid invoices every morning.
* **BRD-002 (Aging & Due Date Calculation):** System must calculate days remaining until payment deadline.
* **BRD-003 (Targeted Reminders):** Reminders must only be sent if an invoice is overdue or due within 3 days.
* **BRD-004 (Audit Logging):** The system must record when a reminder was dispatched to avoid duplicate daily sends.

### 3. Product Requirements Document (PRD)
* **PRD-001:** Schedule Trigger configured with Cron `30 8 * * *`.
* **PRD-002:** Google Sheets node reading unpaid rows from `Vendor_Invoice_Ledger`.
* **PRD-003:** Split in Batches node configured with batch size `1`.
* **PRD-004:** Edit Fields node calculating date differences.
* **PRD-005:** IF node evaluating `days_remaining <= 3`.
* **PRD-006:** Gmail node sending structured invoice reminders.
* **PRD-007:** Google Sheets node updating row where `Invoice_Number = $json.Invoice_Number`.

### 4. Software Requirements Specification (SRS)

#### 4.1 Functional Requirements
* **FR-001 (Read Unpaid Invoices):** Read rows where `Payment_Status` equals `Unpaid`.
* **FR-002 (Batch Iteration):** Pass candidate records into Split in Batches (Batch Size: 1).
* **FR-003 (Date Arithmetic Expression):**
  `days_remaining`: `={{ Math.ceil((new Date($json.Due_Date).getTime() - new Date().getTime()) / (1000 * 3600 * 24)) }}`
* **FR-004 (Urgency Classification):**
  `urgency`: `={{ $json.days_remaining < 0 ? 'OVERDUE' : ($json.days_remaining <= 3 ? 'DUE_SOON' : 'FUTURE') }}`
* **FR-005 (Filtering Logic):** IF node checks `{{ Number($json.days_remaining) <= 3 }}`.
* **FR-006 (Reminder Dispatch):** Send HTML email to `{{ $json.Vendor_Email }}` and copy `accounting@company.com`.
* **FR-007 (Google Sheets Update):** Update row by `Invoice_Number`, setting `Last_Reminder_Sent = $now` and `Days_Remaining = $json.days_remaining`.

#### 4.2 Non-Functional Requirements
* **NFR-001 (Timezone Consistency):** Date comparisons must use standard ISO dates (`YYYY-MM-DD`).
* **NFR-002 (Idempotency):** Invoices with `Last_Reminder_Sent` set to today's date should be skipped if configured.

---

## Technical Specifications & Integration Details

### 1. Google Sheets Data Schema (`Vendor_Invoice_Ledger`)
| Column Name | Data Type | Required | Sample Value | Description |
| :--- | :--- | :---: | :--- | :--- |
| `Invoice_Number`| String | Yes | `INV-2026-081` | Unique invoice code |
| `Vendor_Name` | String | Yes | `Cloud Hosting LLC` | Vendor legal name |
| `Vendor_Email` | String | Yes | `billing@cloudhost.com`| Billing email |
| `Invoice_Amount`| Number | Yes | `1450.00` | Dollar amount due |
| `Due_Date` | Date | Yes | `2026-10-18` | Due date string (YYYY-MM-DD) |
| `Payment_Status`| String | Yes | `Unpaid` | `Unpaid` or `Paid` |
| `Days_Remaining`| Number | Yes | `2` | Calculated dynamically |
| `Last_Reminder_Sent`| DateTime| No | `2026-10-16 08:30:15`| Stamped upon email dispatch |

### 2. Node Expression Formulas
* **Days Remaining Formula:**
  ```javascript
  ={{ Math.ceil((new Date($json.Due_Date).getTime() - new Date().getTime()) / (1000 * 3600 * 24)) }}
  ```
* **Filter Condition in IF Node:**
  ```javascript
  ={{ Number($json.days_remaining) <= 3 }}
  ```
* **Timestamp Formula:**
  ```javascript
  ={{ $now.toFormat('yyyy-MM-dd HH:mm:ss') }}
  ```

---

## Test Execution Matrix

| Test ID | Test Scenario | Input Data | Expected Outcome | Execution Evidence Required |
| :--- | :--- | :--- | :--- | :--- |
| **TC-001** | **Invoice Due Soon (2 Days Remaining)** | Due Date: Today + 2 days | Evaluated as `DUE_SOON`; reminder email delivered; sheet stamped with reminder date. | Screenshot of Google Sheet row + 1 Gmail reminder |
| **TC-002** | **Overdue Invoice (-3 Days Remaining)** | Due Date: Today - 3 days | Evaluated as `OVERDUE`; urgent overdue email delivered; sheet stamped. | Screenshot of Google Sheet row + 1 Gmail overdue alert |
| **TC-003** | **Future Invoice (20 Days Remaining)** | Due Date: Today + 20 days | Evaluated as `FUTURE`; reminder skipped; sheet row remains unchanged. | n8n execution log showing False branch taken |

---

## 📌 Candidate Pre-Submission Checklist
- [ ] Workflow is exported as `N8N_PRJ_08_Invoice_Tracker.json`.
- [ ] Google Sheet contains test rows representing Due Soon, Overdue, and Future invoices.
- [ ] Date arithmetic expression handles time differences accurately.
- [ ] Google Sheet update node matches strictly by `Invoice_Number`.
- [ ] 5-minute video walkthrough demonstrates batch iteration and Gmail inbox receipt.
