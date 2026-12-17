# Requirement Document: Microsoft Power Automate Hands-On Course
## Topic 8: Variables & Data Handling

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 8 - Variables & Data Handling |
| **Course** | Microsoft Power Automate Hands-on - Level 1 |
| **Target Audience** | Business Analyst / Automation Engineer / Citizen Developer / IT Professional |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | August 21, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The primary objective of this module is to guide trainees through the declaration, modification, and management of **Variables & Data Handling** inside Power Automate. Trainees will learn the lifecycle of variables: how to initialize variables at the root level, set values, increment integers, and append data dynamically. The module covers all essential variable data types: strings, integers, booleans, arrays, and objects.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Initializing variables at the flow's root level (understanding why they cannot be declared inside loops).
    *   Setting values dynamically based on runtime outputs.
    *   Incrementing integer variables to count items processed inside loop blocks.
    *   Appending items to array variables and strings.
    *   Evaluating variable types: Strings, Integers, Booleans, Arrays, and JSON Objects.
*   **Out of Scope:**
    *   Configuring environment variables (covered under Solutions).
    *   Creating global variables shared *across* separate workflows (variables are restricted to the local flow instance).

---

### 3. Target Audience Requirements (Pre-requisites)
*   A machine running Windows, macOS, or Linux with an active internet connection.
*   Completion of Topics 1 through 7.
*   Access to a Microsoft 365 or developer sandbox account.

---

### 4. Business Requirements Document (BRD)

| ID | Business Requirement | Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-001** | Transaction Counting | Automated batch pipelines must maintain a running count of successfully processed line items for logging. | High |
| **BRD-002** | Structured Output Compilation | Systems must compile processed transaction records into a unified array or block list before exporting reports. | High |

---

### 5. Product Requirements Document (PRD)

| ID | Product Requirement | User Value | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-001** | Running Counter Tracking | Developers can configure numeric counter variables that increment automatically during loop processing. | High |
| **PRD-002** | Multi-Type Data Handling | The workflow engine supports arrays and string logs that dynamically compile details on individual loop runs. | High |

---

### 6. Software Requirements Specification (SRS)

#### 6.1 Functional Requirements

| ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **FR-001** | Variable Initialization | The flow shall support initializing three variables at the root: `ProcessedCount` (integer), `CustomerList` (array), and `PipelineLog` (string). | High |
| **FR-002** | Folder Scan Trigger | The flow shall trigger on manual button click, retrieve files in `/PowerAutomateWork/VariablesIncoming/`. | High |
| **FR-003** | Counter Increment | Inside the loop, the flow shall execute `Increment variable` to add `1` to `ProcessedCount` for each file processed. | High |
| **FR-004** | Array Append Action | Inside the loop, the flow shall execute `Append to array variable` to add the processed file name to `CustomerList`. | High |
| **FR-005** | String Log Compilation | Inside the loop, the flow shall execute `Append to string variable` to write a text summary line (name and index) to `PipelineLog`. | High |
| **FR-006** | Audit File Export | After the loop completes, the flow shall create a log file in `/PowerAutomateWork/VariablesLogs/` containing the compiled variables. | High |

#### 6.2 Non-Functional Requirements

| ID | Category | Requirement | Measurement |
| :--- | :--- | :--- | :--- |
| **NFR-001** | Reliability | The counter variable must strictly match the count of processed elements in the array to prevent audit drift. | Logic verification test |
| **NFR-002** | Stability | Variables must be initialized at the root level; any compile attempt to initialize variables inside loops must trigger block validation. | Flow Checker audit |

---

### 7. Technical Requirements

| ID | Technical Requirement | Details |
| :--- | :--- | :--- |
| **TR-001** | Root Initialization | All `Initialize variable` actions must have no preceding loop or conditional blocks in the flow tree. |
| **TR-002** | Increment Step | The numeric adder value must be an integer: `1`. |
| **TR-003** | Array Element Format | Items appended to the array must follow the string format representing the filename: `triggerOutputs()?['body/Name']`. |

---

### 8. User Stories

| ID | User Story | Acceptance Criteria | Priority | Linked Req |
| :--- | :--- | :--- | :--- | :--- |
| **US-001** | As an Operations Auditor, I want a running counter of processed files, so that I can see the total processing volume at a glance. | **Given** a loop over 5 files, **When** execution completes, **Then** `ProcessedCount` equals `5`. | High | `FR-001`, `FR-003` |
| **US-002** | As an Integration Developer, I want file names collected in a list array during the run, so that I can export a clean summary. | **Given** files processed inside the loop, **When** appended, **Then** the final array variable contains the list of filenames. | High | `FR-004`, `FR-006` |

---

### 9. Traceability Matrix

| Requirement Name | BRD Mapping | PRD Mapping | Functional Req | User Story |
| :--- | :--- | :--- | :--- | :--- |
| **Running Counter** | `BRD-001` | `PRD-001` | `FR-001`, `FR-003` | `US-001` |
| **Data Array/Log Compilation**| `BRD-002` | `PRD-002` | `FR-004`, `FR-005`, `FR-006` | `US-002` |

---

### 10. References
*   [Microsoft Learn: Store and Manage Values in Variables](https://learn.microsoft.com/en-us/power-automate/create-variable-store-values)
*   [Variable Action Reference in Power Automate](https://learn.microsoft.com/en-us/power-automate/desktop-flows/actions-reference/variables)
