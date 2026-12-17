# n8n Automation Engineering — Assessment Project 2
## Daily E-Commerce Competitor Price Monitor & Alert Engine

## 💡 Project Understanding: What Needs to be Built Using the System

### 1. The Business Problem & Automation Goal
In modern digital commerce, product pricing changes dynamically based on inventory levels, flash promotions, and competitor maneuvers. Merchandising managers and category leads must track competitor catalogs on a daily basis. Manually visiting competitor websites or inspecting raw API feeds is labor-intensive, slow, and error-prone. Critical pricing shifts are frequently missed, resulting in uncompetitive pricing or lost margin.

The goal of this project is to build an automated **Daily Competitor Price Monitoring Pipeline** in n8n. The workflow triggers automatically on a morning schedule (or manually during testing), consumes live product catalog data from an external mock REST API (`https://dummyjson.com/products`), loops sequentially through each item using the `Split in Batches` node, evaluates discount percentages and pricing thresholds, updates an audit ledger in Google Sheets, and dispatches a rich HTML digest email via Gmail to the merchandise manager detailing newly discovered hot deals and major price drops.

### 2. System Components & Architecture
* **Trigger Layer (Schedule Trigger & Manual Trigger):** Scheduled Cron trigger running daily at 08:00 AM (`0 8 * * *`), combined with a parallel Manual Trigger for on-demand evaluator testing.
* **API Intake Layer (HTTP Request Node):** Executes an HTTP `GET` request against the external REST API endpoint (`https://dummyjson.com/products?limit=10`) to ingest live competitor catalog items as a JSON array.
* **Batch Processing & Looping (Split in Batches Node):** Processes catalog items sequentially (batch size: 1) to ensure reliable item-level data mapping and avoid spreadsheet write rate limits.
* **Pricing Logic & Threshold Filtering (IF Node):** Checks whether `discountPercentage >= 15.0%`. Items meeting this criterion are tagged as `"HOT_DEAL"`, while others are tagged as `"NORMAL"`.
* **Data Persistence Layer (Google Sheets Node):** Appends or updates product pricing records in the `Competitor_Pricing_Ledger` with current price, discount percentage, alert flag, and last-checked timestamp.
* **Automated Alerting (Gmail Node):** Triggered after batch loop completion; compiles and sends an executive HTML table listing all identified competitor deals directly to the merchandise team.

### 3. Architecture & Data Flow Diagram
```
[ Schedule Trigger: Daily 08:00 AM ] ──┐
                                       ├──> [ HTTP Request: GET dummyjson.com/products ]
[ Manual Trigger: On-Demand Test ]   ──┘          │ (Parses JSON Array of Products)
                                                  ▼
                                      [ Split in Batches: Batch Size 1 ] <──────┐
                                                  │                             │
                                                  ▼                             │
                                      [ IF Node: Discount >= 15% ]              │
                                         ├── TRUE  ──> Set Tag: "HOT_DEAL" ──┐  │
                                         └── FALSE ──> Set Tag: "NORMAL"   ──┤  │
                                                                             ▼  │
                                      [ Google Sheets: Append/Update Row ] ──┘  │
                                        (Sheet: Competitor_Pricing_Ledger)      │
                                                  │                             │
                                                  └─── (Loop Back Next Item) ───┘
                                                  │
                                                  ▼ (Loop Complete: Done Output)
                                      [ Gmail: Send Daily Deal Digest HTML Report ]
```

---

## Assessment Governance & Execution Charter

### 📌 Key Assessment Parameters

| Parameter | Specification |
| :--- | :--- |
| **Project Code** | **N8N-PRJ-02** |
| **Allocated Timeframe** | **1.5 Hours** (Time-boxed practical assessment) |
| **Lead Assessor & Reviewer** | **Deepesh Jain** (Course Lead / Lead Evaluator) |
| **Passing Score Threshold** | Minimum **70 / 100 points** (100% compliance on Zero-Tolerance Gates) |
| **Submission Format** | Exported workflow `.json`, Google Sheets link, test execution matrix, and walkthrough video |

### 1. What Gets Assessed
* Schedule Cron configuration and parallel Manual trigger hookup.
* External REST API consumption via HTTP Request node (URL, headers, query parameters).
* Looping mechanics and batch management using Split in Batches.
* Numerical comparison logic in IF nodes.
* Accurate Google Sheets row insertion and updating.
* Aggregation and delivery of an HTML digest email via Gmail upon loop completion.

### 📦 Mandatory Submission Package Specifications
1. **n8n Workflow JSON File (`.json`):** Exported workflow file with well-organized node layout and descriptive node labels.
2. **Supporting Documentation & Test Execution Matrix:** Google Sheet link populated with live API data, and documented test runs comparing raw API data with spreadsheet entries.
3. **Recorded Walkthrough Video (5–7 minutes):** Screen recording showing:
   * REST API node configuration and schema inspection.
   * Execution of the batch loop processing each product.
   * Verification of live rows in Google Sheets and receipt of the Gmail digest.

### 2. Official 100-Point Scoring Rubric

| Evaluation Dimension | Points | Scoring Criteria |
| :--- | :---: | :--- |
| **Functional Delivery** | **35** | Workflow runs scheduled/manual trigger, calls external API, loops through all batch items, writes to sheet, and sends digest email. |
| **API & Batch Processing** | **20** | HTTP Request properly handles JSON array; Split in Batches iterates smoothly without infinite loop traps. |
| **Threshold Logic & Expressions** | **15** | Accurate numerical evaluation for discount percentages; proper date formatting expressions for sync timestamps. |
| **Google Sheets & Gmail Integration** | **15** | Spreadsheet columns correctly match schema; Gmail email displays formatted HTML summary table of hot deals. |
| **Testing Evidence & Traceability** | **10** | Documented test execution runs (TC-001 to TC-003) with matching n8n execution IDs. |
| **Code Hygiene & Oral Defense** | **5** | Clean canvas layout, sticky notes on batch logic, and confident explanation during review. |
| **Total** | **100** | **Passing Score: 70.0 / 100.0** |

### 🛑 Zero-Tolerance Quality Gates (Immediate Auto-Fail)
* **Gate 1: Unbounded Infinite Loops:** Configuring the Split in Batches loop incorrectly such that the workflow executes indefinitely.
* **Gate 2: Exposed Credentials / Hardcoded Auth:** Hardcoding private API tokens or credentials inside raw URL parameters.
* **Gate 3: Partial Batch Abortion:** Allowing a single product error to crash the entire batch run without processing remaining items.

---

## Project Requirements Specification

### 1. Document Control
| Field | Value |
| :--- | :--- |
| Document Title | Requirement Document: Daily E-Commerce Competitor Price Monitor & Alert Engine |
| Course | n8n Hands-On Automation Course (Topics 1–15) |
| Author / Reviewer | **Deepesh Jain** (Course Lead / Lead Evaluator) |
| Timeframe | **1.5 Hours** |
| Status | Approved for Learner Assessment |

### 2. Business Requirements Document (BRD)
* **BRD-001 (Automated Daily Polling):** System must run automatically every day at 08:00 AM without human intervention.
* **BRD-002 (Competitor Intelligence):** System must retrieve live pricing and discount rates from external vendor API feeds.
* **BRD-003 (Ledger Maintenance):** System must maintain an up-to-date pricing ledger in Google Sheets for business reporting.
* **BRD-004 (Actionable Digest):** Merchandising leaders must receive an immediate morning email highlighting products with deep discounts.

### 3. Product Requirements Document (PRD)
* **PRD-001:** Schedule Trigger configured with Cron expression `0 8 * * *`.
* **PRD-002:** HTTP Request node fetching product data from `https://dummyjson.com/products?limit=10`.
* **PRD-003:** Split in Batches node configured for single-item iteration.
* **PRD-004:** IF node evaluating `discountPercentage >= 15.0`.
* **PRD-005:** Google Sheets node appending/updating item records.
* **PRD-006:** Gmail node sending a consolidated HTML summary upon loop exit.

### 4. Software Requirements Specification (SRS)

#### 4.1 Functional Requirements
* **FR-001 (Trigger Initiation):** Support both `Schedule Trigger` and `When clicking 'Test workflow'` (Manual Trigger).
* **FR-002 (HTTP Request Ingestion):** Make `GET` request to `https://dummyjson.com/products?limit=10`. Extract the `products` array.
* **FR-003 (Batch Processing):** Configure Split in Batches with batch size `1`. Loop back output to process subsequent items.
* **FR-004 (Pricing Threshold Calculation):** IF node checks `{{ Number($json.discountPercentage) >= 15 }}`. Assign `Alert_Status = "HOT_DEAL"` if true; otherwise `Alert_Status = "NORMAL"`.
* **FR-005 (Google Sheets Persistence):** Append row to `Competitor_Pricing_Ledger` with `Product_ID`, `Title`, `Price`, `Discount_Pct`, `Alert_Status`, and `Last_Checked_At`.
* **FR-006 (Digest Compilation & Email):** Connect the `Done` port of Split in Batches to a Gmail node. Send an HTML summary email to `merchandising@company.com`.

#### 4.2 Non-Functional Requirements
* **NFR-001 (Execution Safety):** Total batch loop execution for 10 items must complete in under 60 seconds.
* **NFR-002 (Idempotency):** Re-running the monitor on the same day must update existing product rows or cleanly log sync timestamps without corrupting the sheet.

---

## Technical Specifications & Integration Details

### 1. Google Sheets Data Schema (`Competitor_Pricing_Ledger`)
| Column Name | Data Type | Required | Sample Value | Description |
| :--- | :--- | :---: | :--- | :--- |
| `Product_ID` | Number | Yes | `1` | External product identifier |
| `Product_Title` | String | Yes | `Essence Mascara Lash Princess` | Full product name |
| `Competitor_Price`| Number | Yes | `9.99` | Current retail price (USD) |
| `Discount_Pct` | Number | Yes | `15.5` | Discount percentage |
| `Alert_Status` | String | Yes | `HOT_DEAL` | `HOT_DEAL` or `NORMAL` |
| `Last_Checked_At`| DateTime | Yes | `2026-10-16 08:00:15` | Timestamp of check |

### 2. Target API Endpoint Details
* **URL:** `https://dummyjson.com/products?limit=10`
* **Method:** `GET`
* **Sample Response Structure:**
```json
{
  "products": [
    {
      "id": 1,
      "title": "Essence Mascara Lash Princess",
      "price": 9.99,
      "discountPercentage": 15.48,
      "category": "beauty"
    }
  ],
  "total": 194,
  "skip": 0,
  "limit": 10
}
```

### 3. Node Expression Formulas
* **Array Extraction (Item Lists):**
  ```javascript
  ={{ $json.products }}
  ```
* **Discount Condition (IF Node):**
  ```javascript
  ={{ Number($json.discountPercentage) >= 15 }}
  ```
* **Timestamp Expression:**
  ```javascript
  ={{ $now.toFormat('yyyy-MM-dd HH:mm:ss') }}
  ```

---

## Test Execution Matrix

| Test ID | Test Scenario | Input Data | Expected Outcome | Execution Evidence Required |
| :--- | :--- | :--- | :--- | :--- |
| **TC-001** | **Batch Loop & Storage (Happy Path)** | Run manual trigger; fetch 10 items from API | All 10 items processed sequentially; rows recorded in Google Sheets; loop terminates cleanly. | Screenshot of n8n execution overview + Google Sheet rows |
| **TC-002** | **Hot Deal Threshold Validation** | Products with discounts: 15.5% and 7.2% | Item with 15.5% tagged `HOT_DEAL`; item with 7.2% tagged `NORMAL`. | Screenshot of Google Sheet showing both tags |
| **TC-003** | **Digest Email Delivery** | Loop completion triggers Done port | Merchandising email received with formatted HTML table of hot deals. | Screenshot of received email in Gmail inbox |

---

## 📌 Candidate Pre-Submission Checklist
- [ ] Workflow is exported as `N8N_PRJ_02_Price_Monitor.json`.
- [ ] Both Schedule Trigger (`0 8 * * *`) and Manual Trigger are present on canvas.
- [ ] Split in Batches loop terminates cleanly without getting stuck in an infinite cycle.
- [ ] Google Sheet schema matches table specifications exactly.
- [ ] 5-minute video walkthrough demonstrates batch iteration and Gmail inbox receipt.
