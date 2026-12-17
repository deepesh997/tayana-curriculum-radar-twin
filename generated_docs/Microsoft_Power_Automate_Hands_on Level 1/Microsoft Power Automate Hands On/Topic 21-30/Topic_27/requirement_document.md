# Requirement Document: Microsoft Power Automate Hands-On Course
## Topic 27: Static Results

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 27 - Static Results |
| **Course** | Microsoft Power Automate Hands-on - Level 1 |
| **Target Audience** | Business Analyst / Automation Engineer / Citizen Developer / IT Professional |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | August 21, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The primary objective of this module is to guide trainees through using **Static Results** (mocking action outputs) inside Power Automate. Trainees will study how static result mocking enables developers to test complex logic paths, error handlers, and condition cards without executing live connections to external databases, files, or payment gateways.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Toggling Static Results to **On** inside settings panels.
    *   Defining custom mock HTTP status codes (e.g. 200, 201, 400, 404, 500).
    *   Configuring mock output headers and JSON bodies containing specific keys.
    *   Using static dynamic tokens downstream to verify variables logic.
    *   Recognizing visually mocked cards inside run history traces.
*   **Out of Scope:**
    *   Writing customized JavaScript mock engines inside client interfaces.

---

### 3. Target Audience Requirements (Pre-requisites)
*   A machine running Windows, macOS, or Linux with an active internet connection.
*   Completion of Topics 1 through 26.
*   Access to a Microsoft 365 or developer sandbox account.

---

### 4. Business Requirements Document (BRD)

| ID | Business Requirement | Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-001** | Non-Destructive Testing | Developers must test production integrations safely without writing test rows to live ERP systems or calling paid API endpoints. | High |
| **BRD-002** | Staged Logic Sign-Off | Business managers must sign off on logical condition routes (e.g., handling server error exceptions) under simulated errors. | High |

---

### 5. Product Requirements Document (PRD)

| ID | Product Requirement | User Value | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-001** | Platform-Native Mocking | Users can configure mock responses (static results) directly on standard action cards. | High |
| **PRD-002** | Visual Mock Indicators | The run history visualizes mocked cards, displaying a distinct beaker icon. | High |

---

### 6. Software Requirements Specification (SRS)

#### 6.1 Functional Requirements

| ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **FR-001** | Static Mock Setup | The flow shall include a OneDrive `Get file metadata` action with **Static Results** turned **On**. | High |
| **FR-002** | Mock Status Definition | The static result shall mock status: `Succeeded` (HTTP 200). | High |
| **FR-003** | Mock Properties | The mock outputs body shall define custom properties: `Name` set to `mock_invoice.pdf` and `Size` set to `500000` bytes. | High |
| **FR-004** | Target Condition card | The flow shall evaluate the mocked `Size` output inside a Condition card, checking if size is greater than `100000`. | High |
| **FR-005** | Fallback Logging | If true, the system shall write a confirmation receipt file to OneDrive `/PowerAutomateWork/StaticLogs/`. | High |

#### 6.2 Non-Functional Requirements

| ID | Category | Requirement | Measurement |
| :--- | :--- | :--- | :--- |
| **NFR-001** | Stability | When static results are active, the connector must not make any outbound API calls to the target system. | Run history connection check |
| **NFR-002** | Traceability | Mocked runs must log execution steps successfully, keeping the mock active until manually toggled off. | Settings audit |

---

### 7. Technical Requirements

| ID | Technical Requirement | Details |
| :--- | :--- | :--- |
| **TR-001** | Static JSON Payload | The static outputs JSON schema must match: <br>`{ "Name": "mock_invoice.pdf", "Size": 500000 }`. |
| **TR-002** | Mock Status Code | The static header must specify: `status: "Succeeded"`. |

---

### 8. User Stories

| ID | User Story | Acceptance Criteria | Priority | Linked Req |
| :--- | :--- | :--- | :--- | :--- |
| **US-001** | As a Flow Developer, I want to mock metadata outputs, so that I can test file routing logic without creating actual files. | **Given** static results is ON, **When** flow runs, **Then** metadata fields return the mock text and size. | High | `FR-001`, `FR-002`, `FR-003` |
| **US-002** | As an QA Lead, I want to verify size-based condition routing, so that we sign off on large invoice processing rules. | **Given** mock size > 100,000, **When** flow runs, **Then** condition routes to the Yes path automatically. | High | `FR-004`, `FR-005` |

---

### 9. Traceability Matrix

| Requirement Name | BRD Mapping | PRD Mapping | Functional Req | User Story |
| :--- | :--- | :--- | :--- | :--- |
| **Mocked Testing**      | `BRD-001` | `PRD-001` | `FR-001`, `FR-002`, `FR-003` | `US-001` |
| **Logic Verification**  | `BRD-002` | `PRD-002` | `FR-004`, `FR-005`           | `US-002` |

---

### 10. References
*   [Microsoft Learn: Mock Action Outputs using Static Results](https://learn.microsoft.com/en-us/power-automate/static-results-flow)
*   [Testing and Troubleshooting Workflows in Power Automate Solutions](https://learn.microsoft.com/en-us/power-automate/fix-flow-failures)
 Richmond, USA
