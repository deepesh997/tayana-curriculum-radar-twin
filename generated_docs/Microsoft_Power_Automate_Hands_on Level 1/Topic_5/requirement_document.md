# Requirement Document: Microsoft Power Automate Hands-On Course
## Topic 5: Expressions & Functions

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 5 - Expressions & Functions |
| **Course** | Microsoft Power Automate Hands-on - Level 1 |
| **Target Audience** | Business Analyst / Automation Engineer / Citizen Developer / IT Professional |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | August 21, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The primary objective of this module is to guide trainees through mastering the **Power Automate Expression Engine**. Trainees will design and build an automated pipeline that manipulates data payloads programmatically before archiving. The module covers 14 essential functions grouped by behavior: string formatting (`concat`, `replace`, `split`, `join`), boolean and conditional logic (`if`, `equals`, `and`, `or`, `contains`), array handling (`length`, `empty`, `coalesce`), and date calculation (`formatDateTime`, `addDays`).

#### 2.2 Learning Scope
*   **In Scope:**
    *   Evaluating file structures and checking for empty contents using `empty()` and `coalesce()`.
    *   Manipulating text strings by replacing formatting marks, splitting csv lines, and joining strings.
    *   Implementing multi-condition logical gates inside expressions (combining `if`, `and`, `or`, `equals`, and `contains`).
    *   Executing date/time calculations, formatting strings with `formatDateTime()`, and adding intervals via `addDays()`.
*   **Out of Scope:**
    *   Writing custom JavaScript execution blocks (all logic must be implemented via standard Workflow Definition Language formulas).
    *   Using third-party regular expression APIs.

---

### 3. Target Audience Requirements (Pre-requisites)
*   A machine running Windows, macOS, or Linux with an active internet connection.
*   Completion of Topics 1 through 4.
*   Access to a Microsoft 365 or developer sandbox account.

---

### 4. Business Requirements Document (BRD)

| ID | Business Requirement | Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-001** | Data Standardization | Raw system uploads containing erratic formatting and timezone timestamps must be cleaned and uniform before archiving. | High |
| **BRD-002** | Automated SLA Calculation | System workflows must dynamically calculate and write Task Due Dates based on transaction reception time. | High |
| **BRD-003** | Null-Data Safeguards | Flows must implement failsafe default values to prevent pipeline crashes when optional user fields are submitted blank. | High |

---

### 5. Product Requirements Document (PRD)

| ID | Product Requirement | User Value | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-001** | String Parsers | Users can split, format, and re-join comma-separated user inputs in-memory. | High |
| **PRD-002** | Date Arithmetic | Workflows can automatically parse current timestamps and calculate custom deadline dates. | High |
| **PRD-003** | Null Coalescence | The workflow engine handles empty inputs gracefully, inserting default placeholders when fields are null. | High |

---

### 6. Software Requirements Specification (SRS)

#### 6.1 Functional Requirements

| ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **FR-001** | Incoming Trigger | The flow shall trigger automatically when a file is uploaded to OneDrive folder `/PowerAutomateWork/ExpressionsIncoming/`. | High |
| **FR-002** | Emptiness Verification | The flow shall check if the uploaded file is empty using the `empty()` expression. | High |
| **FR-003** | File Size Check | The flow shall count the character length of the file body using `length()`. | High |
| **FR-004** | Null Coalesce Guard | The flow shall check the file author property. If null/blank, it shall fallback to `Anonymous` using `coalesce()`. | High |
| **FR-005** | String Normalization | The flow shall clean commas, split lines, and replace spaces inside the file content using `replace()`, `split()`, and `join()`. | High |
| **FR-006** | Logical Filtering | The flow shall evaluate a multi-condition rule: If the name contains `urgent` AND (urgency equals `High` OR size is greater than 100), it sets status to `Priority` using `if()`, `and()`, `or()`, and `contains()`. | High |
| **FR-007** | Date Generation | The flow shall format the reception date to `yyyy-MM-dd` and calculate a 3-day SLA due date using `formatDateTime()` and `addDays()`. | High |

#### 6.2 Non-Functional Requirements

| ID | Category | Requirement | Measurement |
| :--- | :--- | :--- | :--- |
| **NFR-001** | Accuracy | Calculated date strings must match the ISO 8601 standard output (`YYYY-MM-DD`). | Output validation test |
| **NFR-002** | Stability | The expression evaluator must not throw a null pointer exception when optional fields are empty. | Coalesce verification runs |

---

### 7. Technical Requirements

| ID | Technical Requirement | Details |
| :--- | :--- | :--- |
| **TR-001** | Logical Gate Syntax | The priority evaluator expression must follow the pattern: <br>`if(and(contains(..., 'urgent'), or(equals(..., 'High'), gt(..., 100))), 'Priority', 'Standard')` |
| **TR-002** | Date Arithmetic Syntax | The SLA calculation expression must be: <br>`addDays(utcNow(), 3, 'yyyy-MM-dd')` |
| **TR-003** | Coalesce Syntax | The name fallback expression must be: <br>`coalesce(triggerOutputs()?['body/Author'], 'Anonymous')` |

---

### 8. User Stories

| ID | User Story | Acceptance Criteria | Priority | Linked Req |
| :--- | :--- | :--- | :--- | :--- |
| **US-001** | As a Data Clerk, I want incoming timestamps formatted to standard date formats, so that database logging is consistent. | **Given** a raw UTC time, **When** the flow runs, **Then** it reformats the string to `yyyy-MM-dd` and adds 3 days. | High | `FR-007` |
| **US-002** | As an Operations Supervisor, I want files automatically flagged as Priority based on content, so that high-value tickets are routed quickly. | **Given** a file starting with `urgent` and size > 100, **When** processed, **Then** the output status displays `Priority`. | High | `FR-006` |
| **US-003** | As an Automation Developer, I want a fallback for blank names, so that the flow does not fail when users omit optional fields. | **Given** a null Author field, **When** the flow evaluates the expression, **Then** the output defaults to `Anonymous`. | High | `FR-004` |

---

### 9. Traceability Matrix

| Requirement Name | BRD Mapping | PRD Mapping | Functional Req | User Story |
| :--- | :--- | :--- | :--- | :--- |
| **Data Standardization** | `BRD-001` | `PRD-001` | `FR-002`, `FR-003`, `FR-005` | `US-001` |
| **SLA Date Generation**  | `BRD-002` | `PRD-002` | `FR-007` | `US-001` |
| **Failsafe Null Guards** | `BRD-003` | `PRD-003` | `FR-004`, `FR-006` | `US-003`, `US-002` |

---

### 10. References
*   [Reference Guide to Workflow Expressions in Power Automate](https://learn.microsoft.com/en-us/azure/logic-apps/workflow-definition-language-functions-reference)
*   [Date and Time Functions in Power Automate](https://learn.microsoft.com/en-us/power-automate/desktop-flows/actions-reference/datetime)
*   [Handling Null Values in Power Platform](https://learn.microsoft.com/en-us/power-platform/power-fx/reference/function-isblank-isempty)
