# n8n Automation Engineering — 9 Industry Hands-On Assessment Projects
## Level 1 & Level 2 Practical Assessment Specification & Assessment Methodology

### 📋 Executive Overview & Assessment Charter

This document establishes the official enterprise assessment framework and comprehensive project requirement specifications for the **n8n Hands-On Automation Course (Topics 1–15)**. 

The assessment is designed to test an associate's ability to architect, build, debug, test, and document real-world, production-grade automated workflows using core n8n capabilities:
* **Trigger Architecture:** Webhook triggers (POST payloads), Scheduled triggers (Cron/Interval), and Manual execution.
* **External Integration & REST APIs:** HTTP Request node configuration, external REST endpoint consumption, query parameters, headers, and authentication tokens.
* **Data Transformation & Logic:** Core Set/Edit Fields nodes, dynamic expressions (`{{ $json.fieldName }}`), built-in date formatting helpers, IF conditional branching, and multi-path Switch nodes.
* **Looping & Batch Processing:** Split in Batches node for resilient iteration through arrays without memory exhaustion.
* **Persistent Enterprise Storage:** **Google Sheets** for audit tracking, ledger persistence, state updates, and record retrieval.
* **Automated Communications:** **Gmail** for dynamic HTML alerts, escalations, acknowledgments, and management reports.
* **Enterprise Resilience:** Error triggers, Continue on Fail settings, and exception auditing to guarantee zero silent failures.

Assessments for these 9 projects are administered under the direct evaluation and review of **Deepesh Jain** (Course Lead / Lead Evaluator).

---

### ⏱️ Assessment Schedule & Allocated Timeframes

Each project is designed as a standalone, time-boxed practical challenge simulating realistic enterprise sprints and client delivery deliverables:

| Project ID | Project Title | Complexity | Allocated Timeframe | Target Delivery Milestone |
| :--- | :--- | :---: | :---: | :--- |
| **N8N-PRJ-01** | Automated Inbound Lead Qualification & CRM Sync System | Moderate | **1.5 Hours** | Webhook intake, data validation, Google Sheets insert, Gmail alerts |
| **N8N-PRJ-02** | Daily E-Commerce Competitor Price Monitor & Alert Engine | Moderate | **1.5 Hours** | Scheduled cron, HTTP API call, price comparison, Sheet update & alert |
| **N8N-PRJ-03** | Employee Onboarding Automation & Department Welcome Dispatcher | Advanced | **2.0 Hours** | Sheet lookup, Split in Batches, Switch department routing, status update |
| **N8N-PRJ-04** | Automated API & Server Health Monitor with Incident Escalation | Moderate | **1.5 Hours** | Cron polling, HTTP Request with Continue on Fail, incident logging |
| **N8N-PRJ-05** | Customer Support Ticket Triage, Routing & Auto-Responder | Advanced | **2.0 Hours** | Multi-priority Switch, text sanitization, customer auto-reply & Tier-2 alert |
| **N8N-PRJ-06** | Batch Timesheet & Overtime Discrepancy Auditing System | Advanced | **2.0 Hours** | Batch calculation, overtime expression logic, payroll digest email |
| **N8N-PRJ-07** | Customer Feedback Sentiment Analysis & Service Recovery Workflow | Moderate | **1.5 Hours** | Webhook rating intake, conditional branch (promoter vs detractor), alert |
| **N8N-PRJ-08** | Vendor Invoice Payment Due-Date Tracker & Reminder Engine | Advanced | **2.0 Hours** | Date difference calculation, aging audit, reminder timestamping in Sheets |
| **N8N-PRJ-09** | Event Registration & Dynamic Ticket Dispatcher | Moderate | **1.5 Hours** | Registration ID generation, VIP branch, personalized HTML ticket email |

---

## 🏛️ Assessment Governance, Methodology & Evaluation Charter

### 1. Key Assessment Parameters

| Parameter | Specification |
| :--- | :--- |
| **Assessment Window** | Time-boxed practical exam (1.5 to 2.0 hours per project) |
| **Lead Assessor & Reviewer** | **Deepesh Jain** (Course Lead / Lead Evaluator) |
| **Passing Score Threshold** | Minimum **70 / 100 points** (100% compliance on Zero-Tolerance Safety Gates required) |
| **Submission Format** | Exported n8n workflow JSON (`.json`), Google Sheets schema template, test execution evidence, and candidate walkthrough video |

---

### 2. Mandatory Candidate Submission Package

Every candidate must bundle and submit the following three mandatory deliverables prior to technical defense sign-off:

```
========================================================================================
                          CANDIDATE SUBMISSION DELIVERABLES
========================================================================================
  [1] N8N WORKFLOW JSON (.json)          --> Complete deployable workflow export
  [2] TEST EXECUTION EVIDENCE (.pdf/.md) --> Google Sheet link, sample payloads & logs
  [3] NARRATED WALKTHROUGH VIDEO (.mp4)  --> 5 to 7 min live execution & node breakdown
========================================================================================
```

1. **n8n Workflow JSON File (`.json`):**
   * Exported workflow containing clean, properly named nodes (no default `Node 1`, `Node 2` names).
   * Credentials must use credential placeholders; zero plaintext API keys or passwords hardcoded.
2. **Supporting Documentation & Test Execution Matrix:**
   * **Google Sheets Structure:** Header names, data types, and shareable link with edit/view permissions.
   * **Test Matrix:** Documentation of at least 3 distinct test runs (Happy path, boundary/invalid input, failure recovery).
   * **Execution Screenshots:** Visual proof of successful node executions (green pins/indicators) in the n8n execution history view.
3. **Recorded Walkthrough Video (5–7 minutes):**
   * Screen recording with clear verbal narration demonstrating:
     1. Architecture overview and trigger mechanism.
     2. Live execution triggering real Google Sheets write and Gmail inbox receipt.
     3. Handling of an edge case or simulated error (e.g., malformed payload or HTTP 500).

---

### 3. Official 100-Point Assessment Scoring Rubric

| Evaluation Dimension | Points | Scoring Criteria |
| :--- | :---: | :--- |
| **Functional Completeness** | **35** | Workflow runs end-to-end without unhandled interruptions; triggers, logic conditions, Google Sheets updates, and Gmail deliveries occur exactly as specified. |
| **Data Mapping & Transformation** | **20** | Clean use of Edit Fields, expressions, date formatting, and JSON array navigation. Zero hardcoded business variables in downstream nodes. |
| **Resilience & Error Handling** | **15** | Proper error handling (`Continue on Fail`, Error Trigger, or fallback branches); zero unhandled workflow crashes. |
| **Google Sheets & Gmail Integration** | **15** | Accurate column mapping in Google Sheets (no missing cells or column misalignment); clean, professional HTML formatting in Gmail messages. |
| **Testing & Execution Evidence** | **10** | Detailed test cases executed; valid and invalid test data documented with matching n8n execution IDs. |
| **Code Hygiene & Oral Defense** | **5** | Clean node naming, sticky notes/documentation on canvas, and confident explanation during evaluator technical review. |
| **Total** | **100** | **Passing Score: 70.0 / 100.0** |

---

### 🛑 Zero-Tolerance Quality Gates (Immediate Failure)
The occurrence of any of the following triggers an automatic fail, requiring remediation and re-examination:
* **Gate 1: Exposed Credentials:** Hardcoding raw Google OAuth credentials, Gmail passwords, or private API tokens directly into workflow nodes.
* **Gate 2: Silent Flow Failure:** Allowing an unexpected API or data failure to crash the workflow without logging an incident or informing the stakeholder.
* **Gate 3: Fabricated Execution:** Submitting mock run summaries without verifiable live n8n execution IDs or without verifiable live Google Sheet rows.
* **Gate 4: Unbounded Batch Loops:** Implementing batch looping without exit conditions, resulting in an infinite execution loop.

---

# 📚 Detailed Project Specifications (Projects 1 to 9)

---

## Project 1: Automated Inbound Lead Qualification & CRM Sync System (N8N-PRJ-01)
* **Allocated Timeframe:** **1.5 Hours**
* **Primary Focus:** Webhook intake, data normalization, conditional qualification, Google Sheets storage, and Gmail dispatch.

### 1. Business Problem & Automation Goal
Inbound marketing leads generated from marketing landing pages arrive in disparate formats. Sales development representatives (SDRs) spend hours manually filtering out spam, validating contact emails, and assessing company budgets. 
The goal of this project is to build an automated real-time lead intake gateway in n8n that captures webhook form submissions, normalizes user inputs, qualifies high-value leads against budget thresholds, records them in a central Google Sheet, and immediately dispatches a personalized welcome email to the lead while alerting the regional sales team.

### 2. Architecture & Flow Diagram
```
[ Incoming Webhook ] 
         │ (POST Lead JSON)
         ▼
[ Edit Fields / Normalizer ] ──> Clean phone, trim whitespace, capitalize name
         │
         ▼
[ IF Node: Budget Check ]
         ├── (Budget >= $5,000) ──> [ Tag: Tier 1 - High Value ]
         └── (Budget < $5,000)  ──> [ Tag: Tier 2 - Standard ]
         │
         ▼
[ Google Sheets: Append Row ] ──> (Timestamp, LeadID, Name, Email, Budget, Tier, Status="New")
         │
         ▼
[ Branch: Gmail Dispatcher ]
         ├──> [ Gmail: Lead ]  (Send "Thank You for Contacting Us" with brochure link)
         └──> [ Gmail: SDR ]   (Send "Urgent: New Tier-1 Lead Alert" if Tier 1)
```

### 3. Google Sheets Data Schema (`Lead_Master_Tracker`)
| Column Name | Data Type | Sample Value | Notes |
| :--- | :--- | :--- | :--- |
| `Lead_ID` | String | `LEAD-2026-9041` | Generated uniquely via expression |
| `Submission_Date` | DateTime | `2026-10-16 14:15:00` | Current execution timestamp |
| `Full_Name` | String | `Sarah Jenkins` | Trimmed and title-cased |
| `Work_Email` | String | `s.jenkins@acmecorp.com` | Lowercased |
| `Company_Name` | String | `Acme Corp` | Organization name |
| `Budget_USD` | Number | `12500` | Normalized integer value |
| `Lead_Tier` | String | `Tier 1 - High Value` | Resolved by IF node |
| `Status` | String | `New` | Initial processing state |

### 4. Technical Requirements & Node Configurations
1. **Webhook Node:** Method `POST`, Path `/v1/lead-intake`. Must return HTTP 200 with JSON response: `{"status": "received", "lead_id": "..."}`.
2. **Edit Fields Node:** Create standardized variables using expressions:
   * `lead_id`: `='LEAD-' + $now.toFormat('yyyyMMdd') + '-' + Math.floor(Math.random() * 9000 + 1000)`
   * `formatted_email`: `={{ $json.body.email.toLowerCase().trim() }}`
3. **IF Node:** Condition: `{{ $json.budget }}` is greater than or equal to `5000`.
4. **Google Sheets Node:** Resource: `Sheet`, Operation: `Append Row`.
5. **Gmail Node:** Send rich HTML email with styled button and dynamic customer name.

### 5. Test Matrix
* **TC-01 (Happy Path - High Tier):** Submit JSON with budget `$8,000`. Verify lead appears in Google Sheet as `Tier 1` and two emails are received (Lead + Sales).
* **TC-02 (Happy Path - Standard Tier):** Submit JSON with budget `$2,500`. Verify lead appears in Google Sheet as `Tier 2` and only the lead welcome email is sent.
* **TC-03 (Invalid Input):** Submit payload missing email address. Verify error trigger captures failure and logs to sheet with status `Rejected - Invalid Data`.

---

## Project 2: Daily E-Commerce Competitor Price Monitor & Alert Engine (N8N-PRJ-02)
* **Allocated Timeframe:** **1.5 Hours**
* **Primary Focus:** Schedule Trigger (Cron), HTTP Request API consumption, array batch processing, Google Sheets price tracking, and Gmail digest alerts.

### 1. Business Problem & Automation Goal
Retail pricing managers must monitor competitors' dynamic pricing across key inventory items. Manually checking dozens of competitor web APIs every morning is tedious and error-prone.
The goal of this project is to build an automated n8n pipeline that runs every morning, fetches live product prices from a mock REST API (e.g. `dummyjson.com/products`), loops through products, compares the competitor price against the target profit threshold, logs updated pricing in Google Sheets, and sends a daily price alert digest to the merchandise manager.

### 2. Architecture & Flow Diagram
```
[ Schedule Trigger ] ──> Runs Daily at 08:00 AM (or Manual Trigger for testing)
         │
         ▼
[ HTTP Request: Public API ] ──> GET https://dummyjson.com/products?limit=5
         │
         ▼
[ Split in Batches Node ] ──> Processes 1 product item per cycle
         │
         ▼
[ IF Node: Discount / Price Threshold ] ──> Check if (discountPercentage >= 15%)
         │
         ├── True  ──> [ Tag: Hot Deal ]
         └── False ──> [ Tag: Normal Price ]
         │
         ▼
[ Google Sheets: Append/Update ] ──> Write ProductID, Title, Price, Discount, AlertTag
         │
         ▼
[ Loop Controller ] ──> Repeat until all products processed
         │
         ▼ (Done Output)
[ Gmail: Merchandising Digest ] ──> Send HTML email table of all Hot Deals detected
```

### 3. Google Sheets Data Schema (`Competitor_Pricing_Ledger`)
| Column Name | Data Type | Sample Value | Notes |
| :--- | :--- | :--- | :--- |
| `Product_ID` | Number | `1` | ID from REST response |
| `Product_Title` | String | `Essence Mascara Lash Princess` | Product name |
| `Competitor_Price`| Number | `9.99` | Current price |
| `Discount_Pct` | Number | `15.5` | Extracted discount percentage |
| `Last_Checked` | DateTime | `2026-10-16 08:00:12` | Sync timestamp |
| `Alert_Triggered`| String | `YES` | Set if discount exceeds 15% |

### 4. Technical Requirements
1. **Schedule Trigger:** Cron `0 8 * * *` (8:00 AM daily). Include a Manual Trigger connected for testing.
2. **HTTP Request Node:** GET `https://dummyjson.com/products?limit=5`, Response Format `JSON`.
3. **Split in Batches Node:** Batch size `1`.
4. **Google Sheets Node:** Append or update each product record.
5. **Gmail Node:** Triggered after batch completion; compiles a clean HTML email containing the monitored products.

### 5. Test Matrix
* **TC-01 (API Fetch & Parse):** Run flow; verify 5 product items correctly split and parsed from JSON array.
* **TC-02 (Threshold Logic):** Verify items with discount >= 15% are tagged `YES` in Google Sheet.
* **TC-03 (Summary Notification):** Verify Gmail inbox receives the completed morning digest summary table.

---

## Project 3: Employee Onboarding Automation & Department Welcome Dispatcher (N8N-PRJ-03)
* **Allocated Timeframe:** **2.0 Hours**
* **Primary Focus:** Google Sheets read/update, Split in Batches, multi-path Switch routing, dynamic string templates, and Gmail attachments/links.

### 1. Business Problem & Automation Goal
When new employees are hired, HR creates candidate rows in a spreadsheet. IT, HR, and Department Leads must send personalized equipment guidelines, handbook links, and departmental welcome notes depending on whether the employee is joining **Engineering**, **Sales**, or **Human Resources**. 
The goal of this project is to build an n8n workflow that periodically polls the New Hire sheet for records marked `Status = "Pending"`, iterates through them using batching, routes each hire through a `Switch Node` based on their department, sends personalized department-specific onboarding materials via Gmail, and marks the employee's status as `"Onboarded"` in Google Sheets.

### 2. Architecture & Flow Diagram
```
[ Schedule / Manual Trigger ]
         │
         ▼
[ Google Sheets: Read Rows ] ──> Read sheet where (Status == "Pending")
         │
         ▼
[ Split in Batches Node ] ──> Batch size: 1 employee per batch
         │
         ▼
[ Switch Node: Department ]
         ├── Case 1 (Engineering) ──> Tech Stack Guide + GitHub Setup info
         ├── Case 2 (Sales)       ──> CRM Login + Territory Playbook
         └── Case 3 (HR/Finance)  ──> HR Portal + Policy Documents
         │
         ▼
[ Gmail Node ] ──> Dispatch customized HTML welcome email to employee
         │
         ▼
[ Google Sheets: Update Row ] ──> Set Status = "Onboarded", Onboarding_Date = Now()
         │
         ▼
[ Loop Back ] ──> Next employee
```

### 3. Google Sheets Data Schema (`Employee_Onboarding_Register`)
| Column Name | Data Type | Sample Value | Notes |
| :--- | :--- | :--- | :--- |
| `Employee_ID` | String | `EMP-1082` | Unique identifier |
| `Full_Name` | String | `David Miller` | Employee Name |
| `Personal_Email`| String | `david.miller.test@gmail.com` | Destination for welcome email |
| `Department` | String | `Engineering` | Routing criteria (Engineering/Sales/HR) |
| `Role_Title` | String | `Frontend Developer` | Title used in email body |
| `Status` | String | `Pending` ➔ `Onboarded` | Must be updated upon completion |
| `Processed_At` | DateTime | `2026-10-16 14:30:00` | Timestamp of email dispatch |

### 4. Technical Requirements
1. **Google Sheets Read:** Operation: `Get Many Rows`, Filter: `Status` equals `Pending`.
2. **Split in Batches:** Batch size `1` to avoid bulk API throttling.
3. **Switch Node:** Evaluation property `{{ $json.Department }}`:
   * Rule 1: `Engineering`
   * Rule 2: `Sales`
   * Default Rule: `General / HR`
4. **Gmail Node:** Distinct email templates populated dynamically with `{{ $json.Full_Name }}` and `{{ $json.Role_Title }}`.
5. **Google Sheets Update:** Update row by `Employee_ID`, setting `Status` to `Onboarded`.

### 5. Test Matrix
* **TC-01 (Engineering Route):** Add pending Engineering employee. Verify recipient receives the GitHub/Tech setup guide and status becomes `Onboarded`.
* **TC-02 (Sales Route):** Add pending Sales employee. Verify recipient receives CRM playbook.
* **TC-03 (Empty Queue):** Run flow when zero rows have `Status = "Pending"`. Verify flow terminates gracefully without sending blank emails.

---

## Project 4: Automated API & Server Health Monitor with Incident Escalation (N8N-PRJ-04)
* **Allocated Timeframe:** **1.5 Hours**
* **Primary Focus:** Cron triggers, resilient HTTP requests, Continue on Fail mechanics, conditional incident evaluation, Google Sheets incident logging, and urgent Gmail alerts.

### 1. Business Problem & Automation Goal
Critical company microservices and client-facing web portals occasionally experience intermittent downtime, SSL expirations, or slow performance. Operations teams cannot rely on manual checks and need automatic incident logging and rapid notification.
The goal of this project is to build an n8n health-checker that pings an array of API endpoints (such as `https://dummyjson.com/test` and simulated broken endpoints) using the HTTP Request node with error tolerance enabled. When an endpoint fails (returns non-200 or times out), the workflow logs the incident details into an Outage Register in Google Sheets and triggers an immediate high-priority escalation email via Gmail to the DevOps on-call engineer.

### 2. Architecture & Flow Diagram
```
[ Schedule Trigger ] ──> Runs every 15 minutes (or 5 min interval)
         │
         ▼
[ Edit Fields: Endpoint List ] ──> Array of test endpoints (Valid & Invalid URLs)
         │
         ▼
[ Split in Batches ] ──> Process 1 URL at a time
         │
         ▼
[ HTTP Request Node ] ──> GET endpoint (Settings: "Continue on Fail" = TRUE)
         │
         ▼
[ IF Node: Health Evaluation ]
   Condition: Status Code == 200 AND Response Time < 3000ms
         │
         ├── True  ──> [ Healthy: Optional log or pass ]
         │
         └── False ──> [ Incident Detected ]
                           │
                           ├──> [ Google Sheets: Append Row ] (Log endpoint, error, time)
                           └──> [ Gmail: Urgent Alert ]       (Send high-priority email)
```

### 3. Google Sheets Data Schema (`Service_Incident_Log`)
| Column Name | Data Type | Sample Value | Notes |
| :--- | :--- | :--- | :--- |
| `Incident_ID` | String | `INC-8812` | Autogenerated ID |
| `Endpoint_URL` | String | `https://api.internal.com/health` | URL pinged |
| `Status_Code` | Number | `503` | Returned HTTP status |
| `Error_Message`| String | `Service Unavailable / Timeout` | Error summary |
| `Severity` | String | `CRITICAL` | Assigned by logic |
| `Detected_At` | DateTime | `2026-10-16 14:45:10` | Incident timestamp |

### 4. Technical Requirements
1. **HTTP Request Node Settings:** Crucial: Enable **`Continue On Fail`** in node settings so that a 404 or 500 error does not stop the n8n execution abruptly.
2. **IF Node Logic:** Check `{{ $json.statusCode }}` is not equal to `200` or `{{ $json.error }}` exists.
3. **Google Sheets:** Write incident records only when an outage condition occurs.
4. **Gmail Node:** High-priority email with subject line: `🚨 [ALERT] Service Outage Detected: {{ $json.Endpoint_URL }}`.

### 5. Test Matrix
* **TC-01 (Successful Health Check):** Ping a healthy URL (`https://dummyjson.com/test`). Verify status 200 is evaluated as healthy; no email sent.
* **TC-02 (Simulated 404/500 Outage):** Ping an invalid endpoint (`https://dummyjson.com/invalid-path-404`). Verify node does not crash, incident is logged in Google Sheets, and alert email is delivered.

---

## Project 5: Customer Support Ticket Triage, Routing & Auto-Responder (N8N-PRJ-05)
* **Allocated Timeframe:** **2.0 Hours**
* **Primary Focus:** Webhook payload intake, text sanitization, multi-level Switch routing, Google Sheets ticket master ledger, and dual-party Gmail notifications.

### 1. Business Problem & Automation Goal
Customer support teams receive incoming tickets ranging from basic password resets to mission-critical system outages. Without automated classification, critical tickets sit in the same queue as low-priority requests, causing SLA breaches.
The goal of this project is to build an automated ticketing intake pipeline in n8n. Incoming tickets are submitted via webhook, formatted and sanitized, categorized by priority (`Critical`, `High`, `Standard`) using a `Switch Node`, logged into a Google Sheets master ledger, and handled with appropriate notification flows: customers receive an immediate auto-responder acknowledgment with estimated resolution times, and the on-duty support lead is immediately alerted for `Critical` tickets.

### 2. Architecture & Flow Diagram
```
[ Webhook Trigger ] ──> POST /v1/support-ticket
         │
         ▼
[ Edit Fields / Sanitizer ] ──> Generate TicketID (TCK-xxxx), Trim Text, Timestamp
         │
         ▼
[ Google Sheets: Log Ticket ] ──> Insert new ticket row with Status = "Open"
         │
         ▼
[ Switch Node: Priority Routing ]
         ├── Case 1: "Critical"  ──> [ Gmail: Urgent Escalation to On-Duty Lead ]
         ├── Case 2: "High"      ──> [ Gmail: Priority Notification to Support Queue ]
         └── Case 3: "Standard"  ──> [ Standard Workflow ]
         │
         ▼
[ Gmail: Customer Acknowledgment ] ──> Send branded auto-response with TicketID & SLA info
```

### 3. Google Sheets Data Schema (`Support_Ticket_Register`)
| Column Name | Data Type | Sample Value | Notes |
| :--- | :--- | :--- | :--- |
| `Ticket_ID` | String | `TCK-2026-4401` | Unique generated ticket reference |
| `Customer_Email`| String | `john.doe@company.com` | Requester contact |
| `Category` | String | `Billing` / `Technical` / `Bug` | Inbound category |
| `Priority` | String | `Critical` / `High` / `Standard` | Priority field |
| `Subject` | String | `Database connection timeout` | Issue headline |
| `Description` | String | `Production database unreachable since 2pm` | Sanitized issue body |
| `Status` | String | `Open` | Lifecycle state |
| `Assigned_Team` | String | `Tier 2 Support` | Resolved by switch |

### 4. Technical Requirements
1. **Webhook Node:** Captures customer payload (`customer_email`, `subject`, `description`, `priority`, `category`).
2. **Switch Node:** Direct routing based on `{{ $json.priority }}`.
3. **Google Sheets:** Append row to `Support_Ticket_Register`.
4. **Customer Gmail:** Dynamic auto-reply quoting the ticket ID, estimated turnaround time (2 hours for Critical, 24 hours for Standard), and customer name.
5. **Team Gmail:** Formatted alert sent to support lead only for `Critical` and `High` tickets.

### 5. Test Matrix
* **TC-01 (Critical Ticket):** Submit payload with priority `Critical`. Verify row inserted in sheet, customer receives urgent SLA auto-reply, and internal lead receives escalation alert.
* **TC-02 (Standard Ticket):** Submit payload with priority `Standard`. Verify row inserted; customer receives standard 24-hour SLA confirmation; no escalation email triggered.

---

## Project 6: Batch Timesheet & Overtime Discrepancy Auditing System (N8N-PRJ-06)
* **Allocated Timeframe:** **2.0 Hours**
* **Primary Focus:** Schedule trigger, Google Sheets reading & computation, Split in Batches, JavaScript expressions, threshold filtering, and payroll summary emails.

### 1. Business Problem & Automation Goal
At the end of each payroll cycle, the HR and finance teams must audit hundreds of contractor timesheets. Employees who worked more than 40 hours need overtime rate calculations, while records with zero hours or missing logs require compliance investigation. Manually checking each row leads to payroll delays and payout discrepancies.
The goal of this project is to build an automated auditing workflow in n8n. The workflow triggers every Friday, reads all timesheet submissions from Google Sheets, iterates through them in batches, calculates total hours, flags overtime (> 40 hours) or under-reporting (< 30 hours), writes audit flags back to the spreadsheet, and emails a formatted payroll digest to the payroll manager.

### 2. Architecture & Flow Diagram
```
[ Schedule Trigger: Friday 18:00 ]
         │
         ▼
[ Google Sheets: Read Timesheets ] ──> Retrieve rows for current pay period
         │
         ▼
[ Split in Batches Node ] ──> Iterate 1 record at a time
         │
         ▼
[ Edit Fields / Calculator ]
   Expressions:
   * TotalHours = Mon + Tue + Wed + Thu + Fri
   * OvertimeHours = (TotalHours > 40) ? (TotalHours - 40) : 0
   * AuditFlag = (TotalHours > 40) ? "OVERTIME" : (TotalHours < 30 ? "UNDER_HOURS" : "NORMAL")
         │
         ▼
[ Google Sheets: Update Row ] ──> Update TotalHours, OvertimeHours, AuditFlag
         │
         ▼
[ Loop Controller ] ──> Next employee
         │
         ▼ (Done Output)
[ Gmail: Payroll Audit Digest ] ──> Email summary report listing all overtime/under-hour cases
```

### 3. Google Sheets Data Schema (`Timesheet_Audit_Master`)
| Column Name | Data Type | Sample Value | Notes |
| :--- | :--- | :--- | :--- |
| `Emp_ID` | String | `EMP-304` | Employee code |
| `Emp_Name` | String | `Michael Chang` | Contractor name |
| `Mon_Hours` | Number | `9` | Daily logged hours |
| `Tue_Hours` | Number | `9` | Daily logged hours |
| `Wed_Hours` | Number | `9` | Daily logged hours |
| `Thu_Hours` | Number | `9` | Daily logged hours |
| `Fri_Hours` | Number | `8` | Daily logged hours |
| `Total_Hours` | Number | `44` | Calculated by n8n |
| `Overtime_Hours`| Number | `4` | Calculated by n8n |
| `Audit_Status` | String | `OVERTIME` | `OVERTIME` / `UNDER_HOURS` / `NORMAL` |

### 4. Technical Requirements
1. **Dynamic Expression Calculation:** 
   * `total_hours`: `={{ Number($json.Mon_Hours) + Number($json.Tue_Hours) + Number($json.Wed_Hours) + Number($json.Thu_Hours) + Number($json.Fri_Hours) }}`
   * `overtime_hours`: `={{ $json.total_hours > 40 ? $json.total_hours - 40 : 0 }}`
2. **Google Sheets Update:** Update the matching row with calculated values.
3. **Gmail Node:** Sends a digest to the payroll team summarizing all flagged cases.

### 5. Test Matrix
* **TC-01 (Overtime Case):** Process an employee with 44 total hours. Verify sheet updates with 4 overtime hours and status `OVERTIME`.
* **TC-02 (Under-hours Case):** Process an employee with 25 total hours. Verify status `UNDER_HOURS`.
* **TC-03 (Audit Digest Email):** Verify payroll officer receives summary containing both flagged candidates.

---

## Project 7: Customer Feedback Sentiment Analysis & Service Recovery Workflow (N8N-PRJ-07)
* **Allocated Timeframe:** **1.5 Hours**
* **Primary Focus:** Webhook survey intake, rating evaluation, conditional branching (Promoter vs Detractor), Google Sheets feedback tracking, and targeted Gmail engagement.

### 1. Business Problem & Automation Goal
Customer retention depends on closing the feedback loop quickly. When customers submit a 1-star or 2-star review, delayed responses often result in public negative reviews and customer churn. Conversely, 5-star reviewers represent prime opportunities for referral requests.
The goal of this project is to build a real-time Net Promoter / Customer Satisfaction feedback handler in n8n. Incoming survey submissions are parsed, evaluated by numerical rating (1 to 5), stored in a Google Sheet feedback repository, and routed conditionally: promoters (ratings 4–5) receive an automatic thank-you email with a link to leave a public review, while detractors (ratings 1–2) immediately trigger an urgent service recovery ticket to customer support alongside a sincere email to the customer.

### 2. Architecture & Flow Diagram
```
[ Webhook: Feedback Intake ] ──> POST Survey Submission (Rating, Comments, Email)
         │
         ▼
[ Edit Fields / Scoring Node ] ──> Compute Sentiment Label:
         * Rating >= 4 ➔ "PROMOTER"
         * Rating == 3 ➔ "NEUTRAL"
         * Rating <= 2 ➔ "DETRACTOR"
         │
         ▼
[ Google Sheets: Append Row ] ──> Record Feedback Entry & Sentiment
         │
         ▼
[ IF Node: Sentiment Evaluation ]
         ├── Promoter (4-5) ──> [ Gmail: Thank You & Google Review / Referral Request ]
         ├── Detractor (1-2)──> ┬─> [ Gmail: Apology & Customer Success Team Escalation ]
         │                      └─> [ Gmail: Internal Urgent Alert to Support Manager ]
         └── Neutral (3)    ──> [ Gmail: Standard Thank You Note ]
```

### 3. Google Sheets Data Schema (`Customer_Feedback_Repository`)
| Column Name | Data Type | Sample Value | Notes |
| :--- | :--- | :--- | :--- |
| `Feedback_ID` | String | `FBK-9012` | Autogenerated ID |
| `Customer_Name`| String | `Emily Watson` | Reviewer name |
| `Customer_Email`| String| `emily.watson@gmail.com`| Contact email |
| `Rating` | Number | `1` | Score from 1 to 5 |
| `Feedback_Text`| String | `Delivery was 3 days late, no tracking updates` | Review text |
| `Sentiment_Type`| String| `DETRACTOR` | `PROMOTER` / `NEUTRAL` / `DETRACTOR` |
| `Follow_Up_Status`| String| `Escalated` | Status tracker |

### 4. Technical Requirements
1. **Webhook Node:** Captures user submission.
2. **IF Node:** Branch condition: `{{ $json.Rating }}` is greater than or equal to `4`.
3. **Sub-Branch IF Node:** If false, check if `{{ $json.Rating }}` is less than or equal to `2`.
4. **Google Sheets Node:** Records all feedback submissions with timestamp and sentiment label.
5. **Gmail Nodes:**
   * Promoter Email: Warm tone, invites user to share feedback on social/public links.
   * Detractor Email: Apologetic, assigns reference ticket ID, informs customer that a manager is reviewing their file.

### 5. Test Matrix
* **TC-01 (Promoter - 5 Stars):** Submit rating `5`. Verify Google Sheet records `PROMOTER` and user receives public review invite.
* **TC-02 (Detractor - 1 Star):** Submit rating `1`. Verify Google Sheet records `DETRACTOR`, status set to `Escalated`, and support lead receives alert.

---

## Project 8: Vendor Invoice Payment Due-Date Tracker & Reminder Engine (N8N-PRJ-08)
* **Allocated Timeframe:** **2.0 Hours**
* **Primary Focus:** Scheduled execution, Google Sheets query & date arithmetic, Split in Batches, IF condition date comparison, Sheet status updates, and automated vendor reminders.

### 1. Business Problem & Automation Goal
Finance departments deal with hundreds of vendor invoices every month. Invoices often incur late penalties or miss early-payment discounts because payment due dates are tracked manually. 
The goal of this project is to build an automated Accounts Payable guardian in n8n. The flow triggers daily at 08:30 AM, reads unpaid vendor invoices from Google Sheets, loops through each invoice, uses n8n date expressions to calculate the number of days remaining until due date, checks if an invoice is overdue or due within 3 days, updates the sheet with the reminder dispatch date, and sends personalized payment reminder emails to the vendor and accounts payable manager.

### 2. Architecture & Flow Diagram
```
[ Schedule Trigger: Daily 08:30 AM ]
         │
         ▼
[ Google Sheets: Read Invoices ] ──> Filter: Status == "Unpaid"
         │
         ▼
[ Split in Batches Node ] ──> Batch size: 1 invoice
         │
         ▼
[ Edit Fields / Date Math ]
   Expressions:
   * CurrentDate = $now
   * DaysRemaining = Math.floor((DateTime.fromISO($json.Due_Date) - $now) / 86400000)
         │
         ▼
[ IF Node: Reminder Window Check ]
   Condition: DaysRemaining <= 3
         │
         ├── True ──> [ Eligible for Reminder ]
         │                 │
         │                 ├──> [ Gmail: Send Vendor Reminder / Internal Alert ]
         │                 └──> [ Google Sheets: Update Last_Reminder_Sent Date ]
         │
         └── False ──> [ Skip: Due date is far out ]
         │
         ▼
[ Loop Controller ] ──> Next invoice
```

### 3. Google Sheets Data Schema (`Vendor_Invoice_Ledger`)
| Column Name | Data Type | Sample Value | Notes |
| :--- | :--- | :--- | :--- |
| `Invoice_Number`| String | `INV-2026-081` | Unique invoice code |
| `Vendor_Name` | String | `Cloud Hosting LLC` | Vendor business name |
| `Vendor_Email` | String | `billing@cloudhost.com`| Contact email |
| `Invoice_Amount`| Number | `1450.00` | Dollar amount |
| `Due_Date` | Date | `2026-10-18` | Due date string (YYYY-MM-DD) |
| `Payment_Status`| String | `Unpaid` | `Unpaid` / `Paid` |
| `Days_Remaining`| Number | `2` | Calculated dynamically |
| `Reminder_Sent` | DateTime | `2026-10-16 08:30:15` | Updated when email sent |

### 4. Technical Requirements
1. **Date Difference Expression:** Leverage Luxon or JavaScript math inside n8n:
   `={{ Math.ceil((new Date($json.Due_Date).getTime() - new Date().getTime()) / (1000 * 3600 * 24)) }}`
2. **IF Node Condition:** `{{ $json.days_remaining }}` is less than or equal to `3`.
3. **Google Sheets Update:** Update the invoice row with `Reminder_Sent = $now`.
4. **Gmail Node:** Sends a structured email detailing the invoice number, amount due, and due date.

### 5. Test Matrix
* **TC-01 (Due in 2 Days):** Insert unpaid invoice due in 2 days. Verify reminder email is sent and Google Sheet updates `Reminder_Sent` timestamp.
* **TC-02 (Due in 20 Days):** Insert unpaid invoice due in 20 days. Verify reminder is NOT sent and row remains unchanged.
* **TC-03 (Overdue Invoice):** Insert invoice with negative days remaining (past due). Verify urgent overdue notification is sent to Finance.

---

## Project 9: Event Registration & Dynamic Ticket Dispatcher (N8N-PRJ-09)
* **Allocated Timeframe:** **1.5 Hours**
* **Primary Focus:** Webhook intake, data enrichment, unique reference code generation, Google Sheets database persistence, IF branching (VIP vs General Admission), and branded HTML email delivery.

### 1. Business Problem & Automation Goal
Event organizers hosting conferences and training seminars need an automated guest management pipeline. When attendees register online, manual ticketing leads to delayed ticket deliveries, attendee frustration, and untracked registrations.
The goal of this project is to build an instant registration and ticket dispatch system in n8n. The workflow ingests registration payloads via webhook, generates a verifiable unique ticket number, records attendee data in Google Sheets, checks ticket tier (`VIP` vs `General Admission`), and immediately emails the attendee an aesthetic, mobile-friendly HTML confirmation ticket containing their unique QR/registration code, venue/webinar links, and personalized instructions.

### 2. Architecture & Flow Diagram
```
[ Webhook Trigger ] ──> POST /v1/event-registration
         │
         ▼
[ Edit Fields / Ticket Generator ]
   Expressions:
   * TicketCode = "TKT-" + $json.Ticket_Type.slice(0,3).toUpperCase() + "-" + Math.floor(100000 + Math.random()*900000)
   * RegisteredAt = $now.toFormat('yyyy-MM-dd HH:mm:ss')
         │
         ▼
[ Google Sheets: Append Attendee ] ──> Store TicketCode, Name, Email, TicketType, RegDate
         │
         ▼
[ IF Node: Ticket Type Check ]
         ├── VIP Ticket ──> [ Gmail: VIP Pass with Executive Lounge & Keynote Access ]
         └── General    ──> [ Gmail: Standard Admission Confirmation & Schedule ]
         │
         ▼
[ Webhook Response ] ──> Return HTTP 200 {"status": "confirmed", "ticket": TicketCode}
```

### 3. Google Sheets Data Schema (`Event_Registration_Master`)
| Column Name | Data Type | Sample Value | Notes |
| :--- | :--- | :--- | :--- |
| `Ticket_Code` | String | `TKT-VIP-849201` | Unique ticket identifier |
| `Attendee_Name`| String | `Alex Mercer` | Full attendee name |
| `Attendee_Email`| String| `alex.mercer@techconf.org`| Ticket recipient email |
| `Company` | String | `Mercer Solutions` | Organization name |
| `Ticket_Type` | String | `VIP` | `VIP` or `General Admission` |
| `Check_In_Status`| String| `Registered` | Default initial state |
| `Registration_Date`| DateTime| `2026-10-16 15:00:20` | Registration timestamp |

### 4. Technical Requirements
1. **Webhook Node:** Captures registration details and returns an immediate response with the generated ticket code.
2. **Ticket Code Generator:** Unique string generated via n8n expression.
3. **Google Sheets:** Appends row to `Event_Registration_Master`.
4. **IF Node:** Branch condition: `{{ $json.Ticket_Type }}` contains `VIP` (case-insensitive).
5. **Gmail Nodes:**
   * VIP Email: Features distinctive VIP badge styling, priority check-in instructions, and networking session details.
   * General Email: Clean admission ticket format with standard schedule.

### 5. Test Matrix
* **TC-01 (VIP Registration):** Submit registration with `VIP` tier. Verify unique `TKT-VIP-xxxxxx` generated, row recorded in Google Sheets, and VIP HTML email delivered.
* **TC-02 (General Admission):** Submit registration with `General Admission`. Verify `TKT-GEN-xxxxxx` created and standard ticket email delivered.
* **TC-03 (Immediate Webhook Response):** Confirm client receives HTTP 200 with ticket code in JSON body within 2 seconds.

---

## 📌 Candidate Assessment Checklist & Submission Protocol

Prior to requesting assessment evaluation with **Deepesh Jain**, candidates must verify:

- [ ] All 9 workflow files are exported as clean, readable `.json` files.
- [ ] Google Sheets are populated with matching header schemas and test data rows.
- [ ] No hardcoded passwords, tokens, or personal emails exist in node configurations.
- [ ] Every workflow contains descriptive node names and visual sticky notes explaining major phases.
- [ ] Error handling (`Continue on Fail` or fallback branches) has been verified by intentionally simulating an error.
- [ ] Test execution matrix document is completed with verifiable n8n execution IDs.
- [ ] 5-to-7 minute walkthrough video is recorded, demonstrating live workflow triggers and inbox deliveries.
