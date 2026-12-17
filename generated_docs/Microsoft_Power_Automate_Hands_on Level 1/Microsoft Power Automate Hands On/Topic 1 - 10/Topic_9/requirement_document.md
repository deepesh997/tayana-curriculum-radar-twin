# Requirement Document: Microsoft Power Automate Hands-On Course
## Topic 9: Data Operations

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 9 - Data Operations |
| **Course** | Microsoft Power Automate Hands-on - Level 1 |
| **Target Audience** | Business Analyst / Automation Engineer / Citizen Developer / IT Professional |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | August 21, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The primary objective of this module is to guide trainees through the execution of **Data Operations** inside Power Automate. Trainees will design and build workflows that ingest raw text JSON payloads, parse their schemas, filter items based on price thresholds, map specific key fields, format data arrays into HTML report tables, and join records to output clean CSV files. By the end of this module, trainees will be able to process complex data arrays entirely in-memory without using loops or variables.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Evaluating raw JSON payload structures and parsing schemas using `Parse JSON`.
    *   Filtering arrays in-memory based on threshold values using `Filter Array`.
    *   Reshaping arrays and mapping key properties using `Select`.
    *   Formatting arrays into structured HTML tables using `Create HTML table`.
    *   Formatting arrays into delimited CSV rows using `Create CSV table` and `Join`.
    *   Using the `Compose` action to write text blocks.
*   **Out of Scope:**
    *   Querying external REST APIs to fetch payloads (handled in API topics).
    *   Iterating array rows using `Apply to each` loops (this module focuses entirely on *in-memory non-looping* data operations).

---

### 3. Target Audience Requirements (Pre-requisites)
*   A machine running Windows, macOS, or Linux with an active internet connection.
*   Completion of Topics 1 through 8.
*   Access to a Microsoft 365 or developer sandbox account.

---

### 4. Business Requirements Document (BRD)

| ID | Business Requirement | Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-001** | High-Speed Payload Parsing | Flows must parse and evaluate raw webhook data streams instantly to prevent integration timeouts. | High |
| **BRD-002** | Automated Sales Audits | Large sales transactions must be filtered and formatted automatically into clean email HTML reports for accounting. | High |

---

### 5. Product Requirements Document (PRD)

| ID | Product Requirement | User Value | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-001** | In-Memory Filtering | Users can isolate rows from arrays matching target filters without running slow loops. | High |
| **PRD-002** | HTML Table Conversion | The system compiles raw JSON array outputs into formatted HTML tables suitable for email bodies. | High |

---

### 6. Software Requirements Specification (SRS)

#### 6.1 Functional Requirements

| ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **FR-001** | Trigger Payload | The flow shall trigger on manual button click, accepting a text input containing a raw JSON sales array. | High |
| **FR-002** | JSON Schema Parsing | The system shall execute `Parse JSON` to validate and extract properties: `ItemName`, `Price`, and `CustomerName`. | High |
| **FR-003** | In-Memory Filter | The system shall execute a `Filter Array` action to filter items where `Price` is greater than `100`. | High |
| **FR-004** | Array Mapping | The system shall execute a `Select` action on the filtered array to output only two keys: `Product` (mapping `ItemName`) and `Client` (mapping `CustomerName`). | High |
| **FR-005** | HTML Table Output | The system shall execute a `Create HTML table` action on the mapped array outputs. | High |
| **FR-006** | Email Report delivery | The system shall send an Outlook email containing the generated HTML table in the body. | High |

#### 6.2 Non-Functional Requirements

| ID | Category | Requirement | Measurement |
| :--- | :--- | :--- | :--- |
| **NFR-001** | Performance | In-memory data filtering (Filter Array) must run in under 200 milliseconds for arrays containing up to 500 rows. | Run history time audit |
| **NFR-002** | Security | The Parse JSON card must enforce schema checking, throwing a validation error if required properties are missing. | Runtime validation |

---

### 7. Technical Requirements

| ID | Technical Requirement | Details |
| :--- | :--- | :--- |
| **TR-001** | JSON Schema Template | The schema must define types: `ItemName` (string), `Price` (integer), and `CustomerName` (string). |
| **TR-002** | Filter Evaluation | The filter expression must target: `item()?['Price']` is greater than `100`. |
| **TR-003** | Select Key Mapping | The mapping keys inside Select must align to: `Product: item()?['ItemName']`, `Client: item()?['CustomerName']`. |

---

### 8. User Stories

| ID | User Story | Acceptance Criteria | Priority | Linked Req |
| :--- | :--- | :--- | :--- | :--- |
| **US-001** | As an Auditor, I want raw transaction arrays filtered in-memory, so that the workflow completes quickly without triggering slow loops. | **Given** 10 transactions, **When** I run the flow, **Then** only transactions > $100 are compiled. | High | `FR-003` |
| **US-002** | As an Accounts Receivable Clerk, I want high-value transactions formatted in an HTML email table, so that I can audit daily logs from my phone. | **Given** the filtered sales array, **When** the flow executes, **Then** an HTML table is delivered to my inbox. | High | `FR-004`, `FR-005`, `FR-006` |

---

### 9. Traceability Matrix

| Requirement Name | BRD Mapping | PRD Mapping | Functional Req | User Story |
| :--- | :--- | :--- | :--- | :--- |
| **JSON Array Filtering** | `BRD-001` | `PRD-001` | `FR-001`, `FR-002`, `FR-003` | `US-001` |
| **HTML Report Delivery** | `BRD-002` | `PRD-002` | `FR-004`, `FR-005`, `FR-006` | `US-002` |

---

### 10. References
*   [Microsoft Learn: Use Data Operations in Cloud Flows](https://learn.microsoft.com/en-us/power-automate/data-operations)
*   [Parse JSON Action Reference Guide](https://learn.microsoft.com/en-us/power-automate/desktop-flows/actions-reference/json)
