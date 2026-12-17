# Requirement Document: Microsoft Power Automate Hands-On Course
## Level 2 - Topic 9: Real-Time Price & Competitor Intelligence Platform

---

> [!NOTE]
> **Working Solution & Workflow Reference**:
> This topic is fully implemented and tested in the Power Platform solution package **`Aish_1_0_0_2`**.
> * Solution Archive: [Aish_1_0_0_2.zip](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Power_Automate_Hands_on%20Level%202/Aish_1_0_0_2.zip)
> * Workflow JSON: [Solution/Workflows/PriceIntelligencePipeline*.json](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Power_Automate_Hands_on%20Level%202/Solution/Workflows)
> * Publisher Prefix: `crd6a_`

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Level 2 - Real-Time Price & Competitor Intelligence Platform |
| **Course** | Microsoft Power Automate Hands-on - Level 2 (Intermediate) |
| **Target Audience** | Business Analyst / Automation Engineer / Power Platform Developer / Integration Engineer |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | August 22, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The objective of this module is to guide trainees through designing and implementing a scheduled **Price & Competitor Intelligence Platform** in Power Automate. Trainees will develop a solution-aware cloud flow triggered by a scheduled Recurrence trigger that retrieves active product catalogs from a Microsoft Dataverse environment, loops concurrently to request live competitor pricing via REST APIs, standardizes and parses response bodies, calculates pricing differentials and percentage deviations in-memory, writes transaction history ledgers, logs alerts in Dataverse, and emails warning notifications to sales/pricing analysts when competitors under-cut our pricing.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Pre-creating the OneDrive directory `/PowerAutomateWork/Pricing/SyncLogs/` to log error diagnostics.
    *   Triggering the flow dynamically on a scheduled **Recurrence** trigger (e.g., daily checks at 08:00 UTC).
    *   Retrieving active product lists from Microsoft Dataverse table `crd6a_productcatalog`.
    *   Executing loops concurrently using **Concurrency Control** (Parallelism = `15`).
    *   Integrating HTTP GET calls targeting a mock competitor pricing endpoint using SKU parameters.
    *   Standardizing and parsing response data using the **Parse JSON** card.
    *   Executing float-casting and arithmetic calculations in-memory to calculate pricing differences and deviation percentages.
    *   Branching logic paths (Condition cards) to check if competitor prices are cheaper than our catalog values.
    *   Inserting historical entries to Microsoft Dataverse table `crd6a_competitorpricehistory`.
    *   Creating audit rows in Dataverse table `crd6a_priceintelligencealert` to track pricing adjustments.
    *   Sending warning emails to pricing analysts via standard Outlook connectors.
    *   Integrating Try/Catch scopes to log run exceptions.
*   **Out of Scope:**
    *   Building active pricing updates back to public web storefront catalogs.
    *   Developing secure competitor web scrapers (scraping raw HTML pages).

---

### 3. Target Audience Requirements (Pre-requisites)
*   Successful completion of the **Microsoft Power Automate Hands-on - Level 1** course.
*   An active M365 developer account with Power Automate (Premium enabled to utilize Microsoft Dataverse, Dataverse, and HTTP connectors) and OneDrive.
*   Access to an active Microsoft Dataverse environment.

---

### 4. Business Requirements Document (BRD)

| ID | Business Requirement | Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-001** | Scheduled Intelligence Pull | Competitor pricing catalogs must be scanned daily to maintain pricing competitiveness in the market. | High |
| **BRD-002** | Automated Overage Identification | The system must calculate pricing differences and percentage margins in-memory to isolate deviation risks. | High |
| **BRD-003** | Auditable Pricing Ledger | All historical competitor pricing checks and audits must log to database tables to identify pricing trends. | High |
| **BRD-004** | Direct Analyst Notifications | Pricing analysts must receive instant email warnings when a competitor price falls below our active pricing. | High |
| **BRD-005** | Solution Configuration Variables | API endpoints and catalog lists must be managed via solution variables to ease promotion across environments. | High |

---

### 5. Product Requirements Document (PRD)

| ID | Product Requirement | User Value | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-001** | Recurrence Check Scheduler | Initiates scanning operations on predefined dates without human intervention. | High |
| **PRD-002** | In-Memory Variance Calculator | Runs date-float castings, subtractions, and division math calculations dynamically. | High |
| **PRD-003** | History Ledger Poster | Writes data payloads to historical tables, preserving audit histories. | High |
| **PRD-004** | Solutions ALM Packager | Parameterizes connections to support safe promotion across test/prod stages. | High |

---

### 6. Software Requirements Specification (SRS)

#### 6.1 Functional Requirements

| ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **FR-001** | Scheduled Trigger | The flow shall execute automatically based on a set Recurrence timer. | High |
| **FR-002** | Catalog Fetch | The flow shall query Dataverse table `crd6a_productcatalog` to fetch SKU lists. | High |
| **FR-003** | Parallel Iteration | The flow shall process items in parallel loops with concurrency set to `15`. | High |
| **FR-004** | Competitor API call | The flow shall invoke HTTP GET using `ProductSKU` parameters to fetch competitor prices. | High |
| **FR-005** | Parsing JSON | The flow shall parse variables: `id`, `title` (competitor name), and `body` (price value). | High |
| **FR-006** | Deviation Calculate | The flow shall calculate: `OurPrice - CompetitorPrice` and percentage deviation in-memory. | High |
| **FR-007** | Deviation Branch | The flow shall branch based on whether competitor price is cheaper than our price. | High |
| **FR-008** | Dataverse History Insert | The flow shall write audit details to Dataverse table `crd6a_competitorpricehistory` on every check. | High |
| **FR-009** | Dataverse Audit | If competitor is cheaper, the flow shall log details to `crd6a_priceintelligencealert` status `ActionRequired`. | High |
| **FR-010** | Analyst Email alert | If competitor is cheaper, the flow shall email a price deviation warning alert to the analyst. | High |
| **FR-011** | Try-Catch Log | If errors occur, the flow shall write diagnostics to `/PowerAutomateWork/Pricing/SyncLogs/pricing_failures.txt`. | High |

#### 6.2 Non-Functional Requirements

| ID | Category | Requirement | Measurement |
| :--- | :--- | :--- | :--- |
| **NFR-001** | Performance | Webhook ingestion, date calculation, and database updates must execute under 5 seconds. | Execution tracking |
| **NFR-002** | Security | Customer email addresses and Dataverse connections must be managed via solution variables. | Solutions audit |
| **NFR-003** | Accuracy | Date math calculations must return correct integer differences, avoiding negative calculations. | Testing validation |

---

### 7. Technical Requirements

*   **TR-001 (Dataverse Product Catalog & Competitor Price Schemas):**
    *   **Table 1: Product Catalog (`crd6a_productcatalog`)**

| Column Display Name | Schema / Logical Name | Data Type | Notes |
| :--- | :--- | :--- | :--- |
| **ProductSKU** | `crd6a_productsku` | Single Line of Text | Product inventory code |
| **ProductName** | `crd6a_productname` | Single Line of Text | Catalog title |
| **OurPrice** | `crd6a_ourprice` | Currency / Decimal | Standard selling price |
| **MinMarkupDecimal** | `crd6a_minmarkupdecimal` | Decimal number | Margin threshold percentage |

    *   **Table 2: Competitor Price History (`crd6a_competitorpricehistory`)**

| Column Display Name | Schema / Logical Name | Data Type | Notes |
| :--- | :--- | :--- | :--- |
| **AuditID** | `crd6a_auditid` | Single Line of Text | Inspection record ID |
| **ProductSKU** | `crd6a_productsku` | Single Line of Text | Matched product SKU |
| **CompetitorName** | `crd6a_competitorname` | Single Line of Text | Rival retailer identifier |
| **CompetitorPrice** | `crd6a_competitorprice` | Currency / Decimal | Scraped competitor price |
| **PriceDifference** | `crd6a_pricedifference` | Currency / Decimal | Calculated differential |
| **LastCheckedDate** | `crd6a_lastcheckeddate` | Date and Time | Pricing observation date |

    *   **Catalog Seed Data:**

| ProductSKU | ProductName | OurPrice | MinMarkupDecimal |
| :--- | :--- | :--- | :--- |
| `SKU-1001` | Wireless Noise-Cancelling Headphones | $149.99 | 0.15 |
| `SKU-1002` | Mechanical Gaming Keyboard | $89.99 | 0.20 |
| `SKU-1003` | 4K Gaming Monitor 32-inch | $399.99 | 0.12 |

*   **TR-002 (Dataverse Schema - `crd6a_priceintelligencealert`):**
    *   Entity System Name: `crd6a_priceintelligencealert`
    *   Columns: `crd6a_auditid` (PK, text), `crd6a_productsku` (text), `crd6a_deviationpercent` (Decimal), `crd6a_alertstatus` (Choice: `Normal`, `ActionRequired`, `Error`), `crd6a_alertdate` (Date and time).

*   **TR-003 (Competitor Mock JSON Schema):**
    ```json
    {
        "type": "object",
        "properties": {
            "id": { "type": "integer" },
            "title": { "type": "string" },
            "body": { "type": "string" }
        },
        "required": ["id", "title", "body"]
    }
    ```
    *   *Note:* The mock API endpoint `https://jsonplaceholder.typicode.com/posts/<sku>` returns a payload where the `body` contains text. We will configure our mock test so that SKU `2` (OurPrice = `149.50`) returns a body string that we cast to a float, representing the competitor price (e.g. `120.00`), triggering the deviation path.

---

### 8. User Stories

| ID | User Story | Acceptance Criteria | Priority | Linked Req |
| :--- | :--- | :--- | :--- | :--- |
| **US-001** | As a Pricing Manager, I want competitor pricing monitored automatically daily, so that we identify when we are being under-cut. | **Given** products in Dataverse catalog, **When** scheduled timer fires, **Then** competitor APIs are queried. | High | `FR-001`, `FR-002`, `FR-003`, `FR-004` |
| **US-002** | As a Sales Lead, I want a historical database log of competitor pricing, so that we analyze market price trends over time. | **Given** completed API price scans, **When** finished, **Then** audit records are inserted to `crd6a_competitorpricehistory`. | High | `FR-008` |
| **US-003** | As a Pricing Analyst, I want email warnings for under-cut products, so that we can immediately adjust our catalog pricing. | **Given** a competitor price cheaper than our price, **When** checked, **Then** Dataverse updates, Dataverse flags `ActionRequired`, and an email alert is sent. | High | `FR-006`, `FR-007`, `FR-009`, `FR-010` |

---

### 9. Traceability Matrix

| Requirement Name | BRD Mapping | PRD Mapping | Functional Req | User Story |
| :--- | :--- | :--- | :--- | :--- |
| **Recurrence Trigger**   | `BRD-001` | `PRD-001` | `FR-001`           | `US-001` |
| **Dataverse Catalog Fetch**    | `BRD-001` | — | `FR-002`           | `US-001` |
| **Parallel Loop Check**  | `BRD-001` | — | `FR-003`, `FR-004` | `US-001` |
| **In-Memory Price Math** | `BRD-002` | `PRD-002` | `FR-005`, `FR-006` | `US-003` |
| **Branching & Email Alert**| `BRD-004`| — | `FR-007`, `FR-010` | `US-003` |
| **Dataverse History Database** | `BRD-003` | `PRD-003` | `FR-008`           | `US-002` |
| **Dataverse Overage Log**| `BRD-003` | — | `FR-009`           | `US-003` |
| **OneDrive Crash Files** | `BRD-001` | — | `FR-011`           | — |

---

### 10. References
*   [Recurrence Trigger connector reference details](https://learn.microsoft.com/en-us/power-automate/run-scheduled-tasks)
*   [Microsoft Dataverse Get rows (V2) pagination parameters](https://learn.microsoft.com/en-us/connectors/dataverse/#get-rows-(v2))
*   [HTTP GET API connection configurations](https://learn.microsoft.com/en-us/connectors/http/)
*   [Office 365 Outlook Send Email connector references](https://learn.microsoft.com/en-us/connectors/office365/)
