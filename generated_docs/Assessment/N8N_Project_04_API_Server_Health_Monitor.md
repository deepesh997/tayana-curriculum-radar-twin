# n8n Automation Engineering — Assessment Project 4
## Automated API & Server Health Monitor with Incident Escalation

## 💡 Project Understanding: What Needs to be Built Using the System

### 1. The Business Problem & Automation Goal
In high-availability enterprise environments, microservices, authentication servers, and partner API integrations periodically experience unexpected outages, database lockups, or slow response times. When IT operations teams rely on manual monitoring or customer complaints to identify downtime, mean-time-to-resolution (MTTR) increases significantly, resulting in SLA penalties and customer churn.

The goal of this project is to build an automated, resilient **API & Server Health Monitoring Engine** in n8n. The workflow runs on an automated schedule (every 15 minutes) or on-demand, pings a collection of mission-critical endpoints using the `HTTP Request` node configured with `Continue on Fail` tolerance, analyzes HTTP status codes and response latency, records outage details into an audit log in Google Sheets, and dispatches an urgent incident escalation email via Gmail to the DevOps on-call engineer when an outage or degraded performance is detected.

### 2. System Components & Architecture
* **Trigger Layer (Schedule Trigger & Manual Trigger):** Interval trigger configured for every 15 minutes, with a parallel Manual Trigger for live assessment testing.
* **Service Inventory (Edit Fields / Code Node):** Contains an array of target endpoints to inspect, including healthy endpoints (`https://dummyjson.com/test`) and simulated failing/non-existent endpoints (`https://dummyjson.com/http/503`, `https://dummyjson.com/http/404`).
* **Batch Execution (Split in Batches Node):** Iterates through endpoints sequentially to monitor each service independently.
* **Probe Layer (HTTP Request Node):** Executes an HTTP `GET` with a 3,000 ms timeout. Crucially configured with **`Continue on Fail`** enabled so that a 404, 500, or 503 response does not crash the entire workflow execution.
* **Health Evaluation (IF Node):** Verifies if `statusCode == 200` AND response error is null:
  * **Healthy (Pass):** No incident action required.
  * **Degraded / Outage (Fail):** Initiates incident response pipeline.
* **Persistent Incident Log (Google Sheets Node):** Appends incident records into the `Service_Incident_Log` spreadsheet with endpoint URL, status code, error message, and detection timestamp.
* **Urgent Alerting Layer (Gmail Node):** Dispatches high-priority incident emails with bold outage metrics to `devops-alerts@company.com`.

### 3. Architecture & Data Flow Diagram
```
[ Schedule Trigger: Every 15 Min ] ──┐
                                     ├──> [ Set: Target Endpoints Array ]
[ Manual Trigger: On-Demand Test ] ──┘          │ (Healthy & Degraded URLs)
                                                ▼
                                    [ Split in Batches: Batch Size 1 ] <──────┐
                                                │                             │
                                                ▼                             │
                                    [ HTTP Request: GET Endpoint ]            │
                                      (Setting: Continue On Fail = TRUE)      │
                                                │                             │
                                                ▼                             │
                                    [ IF Node: StatusCode == 200? ]           │
                                       ├── TRUE  ──> [ Status: HEALTHY ] ─────┤
                                       └── FALSE ──> [ Status: OUTAGE ]       │
                                                           │                  │
                                                           ▼                  │
                                    [ Google Sheets: Append Incident Row ]    │
                                      (Sheet: Service_Incident_Log)           │
                                                           │                  │
                                                           ▼                  │
                                    [ Gmail: Send Urgent Escalation Email ]   │
                                                           │                  │
                                                           └──── (Next URL) ──┘
```

---

## Assessment Governance & Execution Charter

### 📌 Key Assessment Parameters

| Parameter | Specification |
| :--- | :--- |
| **Project Code** | **N8N-PRJ-04** |
| **Allocated Timeframe** | **1.5 Hours** (Time-boxed practical assessment) |
| **Lead Assessor & Reviewer** | **Deepesh Jain** (Course Lead / Lead Evaluator) |
| **Passing Score Threshold** | Minimum **70 / 100 points** (100% compliance on Zero-Tolerance Gates) |
| **Submission Format** | Exported workflow `.json`, Google Sheets link, test execution matrix, and walkthrough video |

### 1. What Gets Assessed
* Configuration of scheduled triggers and manual test triggers.
* Implementation of error-tolerant HTTP Request nodes (`Continue on Fail`).
* Conditional logic distinguishing healthy HTTP 200 responses from error codes.
* Accurate incident record logging in Google Sheets.
* Dynamic high-priority incident alerting via Gmail.
* Prevention of catastrophic flow crashes during external downtime.

### 📦 Mandatory Submission Package Specifications
1. **n8n Workflow JSON File (`.json`):** Exported workflow file with descriptive node names and visual annotations.
2. **Supporting Documentation & Test Execution Matrix:** Google Sheet with live incident logs generated by testing healthy vs broken endpoints.
3. **Recorded Walkthrough Video (5–7 minutes):** Screen recording showing:
   * Verification of `Continue on Fail` setting in HTTP Request node.
   * Live execution pinging both a 200 OK endpoint and an error endpoint.
   * Google Sheet updating with outage details and Gmail inbox receiving the alert.

### 2. Official 100-Point Scoring Rubric

| Evaluation Dimension | Points | Scoring Criteria |
| :--- | :---: | :--- |
| **Functional Delivery** | **35** | Accurately tests endpoints, tolerates HTTP errors without crashing, logs outages to sheet, and dispatches incident emails. |
| **Resilience & Error Handling** | **25** | Correct implementation of `Continue on Fail`; workflow completes successfully even when target endpoints return 500/503/timeout. |
| **Conditional Evaluation** | **15** | IF logic accurately isolates non-200 responses and avoids false alarm alerts for healthy endpoints. |
| **Google Sheets & Gmail Integration** | **15** | Clean column mapping in incident sheet; high-priority formatted email with actionable diagnostics. |
| **Testing Evidence & Traceability** | **10** | Documented test execution runs (TC-001 to TC-003) for both success and simulated failure cases. |
| **Code Hygiene & Oral Defense** | **5** | Clean visual arrangement, sticky notes, and thorough oral explanation of error tolerance mechanics. |
| **Total** | **100** | **Passing Score: 70.0 / 100.0** |

### 🛑 Zero-Tolerance Quality Gates (Immediate Auto-Fail)
* **Gate 1: Unhandled Flow Crashes:** Failing to enable `Continue on Fail`, causing the workflow to terminate abruptly when an API returns an HTTP 500 error.
* **Gate 2: Alert Storms:** Sending incident emails for healthy 200 OK endpoints due to inverted conditional logic.
* **Gate 3: Hardcoded Private Credentials:** Exposing basic authentication passwords or private bearer tokens in cleartext.

---

## Project Requirements Specification

### 1. Document Control
| Field | Value |
| :--- | :--- |
| Document Title | Requirement Document: Automated API & Server Health Monitor with Incident Escalation |
| Course | n8n Hands-On Automation Course (Topics 1–15) |
| Author / Reviewer | **Deepesh Jain** (Course Lead / Lead Evaluator) |
| Timeframe | **1.5 Hours** |
| Status | Approved for Learner Assessment |

### 2. Business Requirements Document (BRD)
* **BRD-001 (Automated Health Checks):** System must poll critical infrastructure endpoints at regular intervals.
* **BRD-002 (Zero Disruption):** Endpoint downtime must never disrupt the monitoring engine itself.
* **BRD-003 (Audit Trail):** Every detected incident must be archived in Google Sheets with timestamp and HTTP code.
* **BRD-004 (Immediate Escalation):** Outages must immediately trigger high-priority alerts to on-call personnel.

### 3. Product Requirements Document (PRD)
* **PRD-001:** Schedule Trigger configured for 15-minute intervals.
* **PRD-002:** Inventory node providing target URLs.
* **PRD-003:** HTTP Request node with `Continue on Fail` activated.
* **PRD-004:** IF node checking `statusCode == 200`.
* **PRD-005:** Google Sheets node appending incident rows.
* **PRD-006:** Gmail node sending urgent notifications.

### 4. Software Requirements Specification (SRS)

#### 4.1 Functional Requirements
* **FR-001 (Endpoint Iteration):** Split in Batches iterates through the list of URLs.
* **FR-002 (HTTP Probe):** Issue `GET` request with 3,000 ms timeout. Settings must have `Continue on Fail = true`.
* **FR-003 (Health Check Evaluation):**
  * Condition: `{{ $json.statusCode == 200 }}`
  * If true: Pass (no incident).
  * If false (or error object present): Route to Outage Handler.
* **FR-004 (Incident Persistence):** Generate unique `Incident_ID` (`INC-xxxx`) and append row to `Service_Incident_Log`.
* **FR-005 (Urgent Gmail Dispatch):** Send email to `devops@company.com` with subject: `🚨 [INCIDENT] Service Failure Detected: {{ $json.url }}`.

#### 4.2 Non-Functional Requirements
* **NFR-001 (Reliability):** An endpoint timeout (e.g. DNS failure) must not prevent the workflow from checking remaining endpoints.
* **NFR-002 (Maintainability):** Adding new target endpoints should only require modifying the initial inventory array.

---

## Technical Specifications & Integration Details

### 1. Google Sheets Data Schema (`Service_Incident_Log`)
| Column Name | Data Type | Required | Sample Value | Description |
| :--- | :--- | :---: | :--- | :--- |
| `Incident_ID` | String | Yes | `INC-2026-8812` | Autogenerated incident reference |
| `Endpoint_URL` | String | Yes | `https://dummyjson.com/http/503` | Target endpoint checked |
| `Status_Code` | Number | Yes | `503` | Returned HTTP status code |
| `Error_Message`| String | Yes | `Service Unavailable` | Summary of error |
| `Severity` | String | Yes | `CRITICAL` | Assigned incident severity |
| `Detected_At` | DateTime | Yes | `2026-10-16 14:45:10` | Detection timestamp |

### 2. Sample Endpoint Inventory Array
```json
[
  { "name": "Catalog API", "url": "https://dummyjson.com/products?limit=1" },
  { "name": "Auth Health Check", "url": "https://dummyjson.com/test" },
  { "name": "Payment Gateway (Simulated Down)", "url": "https://dummyjson.com/http/503" },
  { "name": "Legacy Portal (Simulated 404)", "url": "https://dummyjson.com/http/404" }
]
```

### 3. Node Expression Formulas
* **Incident ID Expression:**
  ```javascript
  ='INC-' + $now.toFormat('yyyyMMdd') + '-' + Math.floor(1000 + Math.random() * 9000)
  ```
* **Evaluation Condition:**
  ```javascript
  ={{ $json.statusCode == 200 }}
  ```
* **Detection Timestamp:**
  ```javascript
  ={{ $now.toFormat('yyyy-MM-dd HH:mm:ss') }}
  ```

---

## Test Execution Matrix

| Test ID | Test Scenario | Input Data | Expected Outcome | Execution Evidence Required |
| :--- | :--- | :--- | :--- | :--- |
| **TC-001** | **Healthy Endpoint (200 OK)** | URL: `https://dummyjson.com/test` | Evaluated as healthy; no incident logged; no email dispatched. | n8n node execution history showing True branch taken |
| **TC-002** | **Simulated 503 Outage** | URL: `https://dummyjson.com/http/503` | Node does not crash; row appended to `Service_Incident_Log`; urgent email sent. | Screenshot of Google Sheet incident row + Gmail alert |
| **TC-003** | **Simulated 404 Not Found** | URL: `https://dummyjson.com/http/404` | Node captures 404; incident logged with status 404; alert email sent. | Screenshot of Google Sheet incident row + Gmail alert |

---

## 📌 Candidate Pre-Submission Checklist
- [ ] Workflow is exported as `N8N_PRJ_04_Health_Monitor.json`.
- [ ] HTTP Request node has `Continue on Fail` verified enabled in settings.
- [ ] The workflow successfully checks healthy and broken endpoints in the same run.
- [ ] Google Sheet contains at least one logged incident with matching execution ID.
- [ ] 5-minute video walkthrough demonstrates simulated downtime and immediate alert delivery.
