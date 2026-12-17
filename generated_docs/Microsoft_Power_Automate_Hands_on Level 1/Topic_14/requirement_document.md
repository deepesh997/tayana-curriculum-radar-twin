# Requirement Document: Microsoft Power Automate Hands-On Course
## Topic 14: JSON

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 14 - JSON |
| **Course** | Microsoft Power Automate Hands-on - Level 1 |
| **Target Audience** | Business Analyst / Automation Engineer / Citizen Developer / IT Professional |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | August 21, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The primary objective of this module is to guide trainees through the execution, parsing, and construction of **JSON (JavaScript Object Notation)** payloads in Power Automate. Trainees will learn the structural syntax of JSON (objects, key-value pairs, arrays, nested objects), how to generate validation schemas using sample data, how to parse payloads inside flow variables using `Parse JSON`, and how to manually construct complex nested JSON bodies using `Compose` and variable actions.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Evaluating JSON object structures (braces `{}` vs brackets `[]`).
    *   Parsing a complex nested JSON payload using `Parse JSON`.
    *   Constructing a custom nested JSON body from scratch using a `Compose` card.
    *   Extracting items from nested arrays inside JSON objects using expressions.
    *   Saving formatted JSON data to OneDrive text files.
*   **Out of Scope:**
    *   Validating JSON structure using external JavaScript libraries (all schema parsing must rely on the built-in Parse JSON card).

---

### 3. Target Audience Requirements (Pre-requisites)
*   A machine running Windows, macOS, or Linux with an active internet connection.
*   Completion of Topics 1 through 13.
*   Access to a Microsoft 365 or developer sandbox account.

---

### 4. Business Requirements Document (BRD)

| ID | Business Requirement | Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-001** | Structured Data Exchange | System data payloads (profiles, transactions, logs) must be packaged and validated using standardized, lightweight JSON formats. | High |
| **BRD-002** | Nested Record Support | Customer records containing arrays of purchases must be parsed and processed without data corruption. | High |

---

### 5. Product Requirements Document (PRD)

| ID | Product Requirement | User Value | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-001** | Schema Generation Wizard | Users can generate JSON validation schemas by pasting a sample payload in the Parse JSON card. | High |
| **PRD-002** | Object Composer | Users can design custom JSON objects directly in Compose editors, referencing variables dynamically. | High |

---

### 6. Software Requirements Specification (SRS)

#### 6.1 Functional Requirements

| ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **FR-001** | Object Composition | The system shall support constructing a nested JSON payload using a `Compose` action card. | High |
| **FR-002** | JSON Structure | The constructed payload shall contain: `ClientID` (string), `Active` (boolean), and `Orders` (array of items with `ItemID` and `Qty`). | High |
| **FR-003** | JSON Parsing | The system shall execute the `Parse JSON` card targeting the outputs of the Compose step. | High |
| **FR-004** | Schema Validation | The Parse JSON card shall enforce schema requirements, validating keys and data types. | High |
| **FR-005** | Variable Extraction | The flow shall extract the nested ClientID and the first item in the Orders array using index expressions. | High |
| **FR-006** | Audit File Logging | The flow shall write the extracted variables as a receipt file to OneDrive `/PowerAutomateWork/JSONLogs/`. | High |

#### 6.2 Non-Functional Requirements

| ID | Category | Requirement | Measurement |
| :--- | :--- | :--- | :--- |
| **NFR-001** | Integrity | The JSON validation schema must verify data types (e.g. `Active` must be boolean, not text). | Validation error logs |
| **NFR-002** | Performance | Parsing and constructing JSON payloads must complete in under 100 milliseconds. | Run trace analysis |

---

### 7. Technical Requirements

| ID | Technical Requirement | Details |
| :--- | :--- | :--- |
| **TR-001** | Dynamic JSON Payload | The Compose card must construct: <br>`{ "ClientID": "C101", "Active": true, "Orders": [ { "ItemID": "I1", "Qty": 5 } ] }` |
| **TR-002** | Validation Schema | The schema must define type properties: ClientID (string), Active (boolean), and Orders (array of objects). |
| **TR-003** | Nested Array Selector | The first order extraction expression must target: <br>`body('Parse_JSON')?['Orders']?[0]?['ItemID']` |

---

### 8. User Stories

| ID | User Story | Acceptance Criteria | Priority | Linked Req |
| :--- | :--- | :--- | :--- | :--- |
| **US-001** | As a Systems Developer, I want to construct JSON objects dynamically in-memory, so that I can compile structured bodies for APIs. | **Given** a Compose card with JSON text, **When** executed, **Then** it outputs a valid JSON object. | High | `FR-001`, `FR-002` |
| **US-002** | As an Integration Auditor, I want incoming customer objects validated against a schema, so that malformed data is rejected before writing. | **Given** an invalid data type (e.g., text for Active), **When** parsed, **Then** the Parse JSON action fails. | High | `FR-003`, `FR-004` |

---

### 9. Traceability Matrix

| Requirement Name | BRD Mapping | PRD Mapping | Functional Req | User Story |
| :--- | :--- | :--- | :--- | :--- |
| **Object Construction** | `BRD-001` | `PRD-002` | `FR-001`, `FR-002`, `FR-005`, `FR-006` | `US-001` |
| **Schema Validation**   | `BRD-002` | `PRD-001` | `FR-003`, `FR-004` | `US-002` |

---

### 10. References
*   [Microsoft Learn: Work with JSON inside Power Automate](https://learn.microsoft.com/en-us/power-automate/use-json-objects)
*   [JSON Schema Draft Specifications](https://json-schema.org/)
