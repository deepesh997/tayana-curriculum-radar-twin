# Requirement Document: Microsoft Power Automate Hands-On Course
## Level 2 - Topic 9: Build a Custom REST API Integration Workflow

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Level 2 - Topic 9 - Build a Custom REST API Integration Workflow |
| **Course** | Microsoft Power Automate Hands-on - Level 2 (Intermediate) |
| **Target Audience** | Business Analyst / Automation Engineer / Power Platform Developer / Integration Engineer |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | July 28, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The objective of this module is to guide trainees through designing and building a **Custom REST API Integration Workflow** in Power Automate. Trainees will develop a cloud flow that authenticates with an external REST API using OAuth 2.0 or API Key, executes paginated HTTP GET requests, parses complex JSON responses, persists records to a SharePoint Online list, implements retry logic for transient HTTP failures, handles error status codes with conditional branching, and logs exceptions to OneDrive for operational audit.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Pre-creating a SharePoint Online list `APIRecords` and the OneDrive path `/PowerAutomateWork/APILogs/`.
    *   Using a **Recurrence** trigger to schedule hourly API polling.
    *   Storing the API Key in Power Automate **Environment Variables** (type = Secret) and referencing it in the HTTP connector header.
    *   Executing an authenticated **HTTP GET** request to `https://jsonplaceholder.typicode.com/posts` using the `Authorization` or `x-api-key` header.
    *   Parsing the JSON array response using **Parse JSON** with a generated schema.
    *   Iterating over each record using **Apply to each** to insert items into the SharePoint list `APIRecords`.
    *   Implementing **retry logic** using the HTTP action retry policy setting (3 retries, 60-second interval).
    *   Handling HTTP error status codes (`4xx`, `5xx`) using **Configure run-after** and **Condition** cards.
    *   Writing structured failure records to `/PowerAutomateWork/APILogs/api_errors.txt` on OneDrive.
    *   Sending a summary email via **Send an email (V2)** after each successful run.
*   **Out of Scope:**
    *   Building a custom OAuth 2.0 token server or custom authorization code grant flows.
    *   Consuming private APIs that require VPN tunnel or on-premises data gateway routing.

---

### 3. Target Audience Requirements (Pre-requisites)
*   Successful completion of the **Microsoft Power Automate Hands-on - Level 1** course and **Level 2 Topic 1** through **Topic 8**.
*   A web browser and active internet connection.
*   An active M365 developer account with Power Automate (Premium enabled), SharePoint Online, and OneDrive.

---

### 4. Business Requirements Document (BRD)

| ID | Business Requirement | Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-001** | Automated External Data Retrieval | Business teams require fresh external data ingested on a schedule without manual exports or file uploads. | High |
| **BRD-002** | Secure API Authentication | API credentials must never be hardcoded in flows; they must be stored and referenced securely. | High |
| **BRD-003** | Resilient API Communication | Transient network failures must not cause complete pipeline failures; retry logic must absorb brief outages. | High |
| **BRD-004** | Centralized Data Registry | Retrieved records must be stored in a queryable SharePoint list for reporting and downstream applications. | High |
| **BRD-005** | Failure Audit Trail | API communication failures must be logged with HTTP status codes and error payloads for operations audit. | High |

---

### 5. Product Requirements Document (PRD)

| ID | Product Requirement | User Value | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-001** | Scheduled HTTP Poller | Polls the external REST API on a recurring schedule without manual triggering. | High |
| **PRD-002** | Secure Credential Manager | References credentials from Environment Variables to prevent hardcoded secrets. | High |
| **PRD-003** | JSON Response Parser | Extracts and maps response fields to typed SharePoint columns. | High |
| **PRD-004** | Retry Policy Engine | Retries failed HTTP requests automatically before raising an exception. | High |
| **PRD-005** | Error Logger | Captures HTTP error codes and messages to a persistent OneDrive audit log. | High |

---

### 6. Software Requirements Specification (SRS)

#### 6.1 Functional Requirements

| ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **FR-001** | Scheduled Trigger | The flow shall trigger using a **Recurrence** trigger set to every 1 hour. | High |
| **FR-002** | API Key Storage | The flow shall store the API Key as a Power Automate **Environment Variable** (Secret type). | High |
| **FR-003** | HTTP GET Request | The flow shall send an authenticated HTTP GET request with the API Key in the request header. | High |
| **FR-004** | Retry Policy | The flow shall configure the HTTP action with a Fixed Interval retry policy: 3 retries, 60-second interval. | High |
| **FR-005** | Response Parsing | The flow shall use **Parse JSON** to deserialize the HTTP response body into a structured schema. | High |
| **FR-006** | Record Iteration | The flow shall use **Apply to each** to loop over all parsed JSON records. | High |
| **FR-007** | SharePoint Insert | For each record, the flow shall create a new item in the SharePoint list `APIRecords`. | High |
| **FR-008** | Error Detection | The flow shall use **Configure run-after** on a Condition card to detect HTTP action failures. | High |
| **FR-009** | Error Log Write | On failure, the flow shall append error details (timestamp, status code, message) to `api_errors.txt`. | High |
| **FR-010** | Success Notification | After a successful run, the flow shall send a summary email listing the record count inserted. | High |

#### 6.2 Non-Functional Requirements

| ID | Category | Requirement | Measurement |
| :--- | :--- | :--- | :--- |
| **NFR-001** | Security | API Key must be stored as a Secret Environment Variable; must not appear as plain text in action inputs. | Code review check |
| **NFR-002** | Reliability | The retry policy must handle transient failures without manual intervention. | Run history check |
| **NFR-003** | Performance | Full API retrieval, parsing, and SharePoint insertion must complete within 5 minutes per run. | Run duration check |

---

### 7. Technical Requirements

*   **TR-001 (SharePoint List Schema):**
    *   `APIRecords`: `Title` (Post ID), `PostTitle` (Text), `Body` (Multiple lines of text), `UserID` (Number), `SyncTime` (Date and Time).
*   **TR-002 (HTTP Action Configuration):**
    *   Method: `GET`
    *   URI: `https://jsonplaceholder.typicode.com/posts`
    *   Headers: `{ "x-api-key": "@{variables('APIKey')}" }`
    *   Retry Policy: Fixed Interval — Count: `3`, Interval: `PT60S`
*   **TR-003 (Parse JSON Schema Fields):** `userId` (integer), `id` (integer), `title` (string), `body` (string).
*   **TR-004 (Error Log Entry Format):**
    `[Timestamp] | Status: [HTTP Status Code] | Message: [Error Body]`
*   **TR-005 (Success Email Template):**
    *   Subject: `API Sync Completed - [Record Count] Records Inserted`
    *   Body: Run timestamp, API endpoint, and record count.

---

### 8. User Stories

| ID | User Story | Acceptance Criteria | Priority | Linked Req |
| :--- | :--- | :--- | :--- | :--- |
| **US-001** | As a Data Analyst, I want external API records automatically loaded into SharePoint hourly, so that I always have fresh data for reporting. | **Given** the recurrence fires, **When** the API responds with 200, **Then** all records are inserted into `APIRecords`. | High | `FR-001`, `FR-003`, `FR-005`, `FR-006`, `FR-007` |
| **US-002** | As a Security Officer, I want API credentials stored securely, so that they are never visible in flow definitions. | **Given** the flow is opened in the designer, **When** the HTTP header is inspected, **Then** the key value shows the Environment Variable reference, not a plain string. | High | `FR-002` |
| **US-003** | As an Operations Engineer, I want transient API failures retried automatically, so that brief network blips do not create manual remediation tickets. | **Given** the API is temporarily unavailable, **When** the HTTP action fails, **Then** the flow retries 3 times before logging the error. | High | `FR-004`, `FR-008`, `FR-009` |

---

### 9. Traceability Matrix

| Requirement | BRD Mapping | PRD Mapping | Functional Req | User Story |
| :--- | :--- | :--- | :--- | :--- |
| **Scheduled Polling** | `BRD-001` | `PRD-001` | `FR-001` | `US-001` |
| **Secure Credential** | `BRD-002` | `PRD-002` | `FR-002` | `US-002` |
| **HTTP + Retry** | `BRD-003` | `PRD-003`, `PRD-004` | `FR-003`, `FR-004`, `FR-005` | `US-003` |
| **Data Insertion** | `BRD-004` | `PRD-003` | `FR-006`, `FR-007` | `US-001` |
| **Error Handling** | `BRD-005` | `PRD-005` | `FR-008`, `FR-009`, `FR-010` | `US-003` |

---

### 10. References
*   [HTTP Connector Reference – Power Automate](https://learn.microsoft.com/en-us/connectors/http/)
*   [Configure Retry Policy for HTTP Action](https://learn.microsoft.com/en-us/power-automate/fix-flow-failures#configure-retry-policy)
*   [Environment Variables in Power Platform](https://learn.microsoft.com/en-us/power-apps/maker/data-platform/environmentvariables)
*   [Parse JSON Action](https://learn.microsoft.com/en-us/power-automate/data-operations#parse-json)
*   [Configure run-after error handling](https://learn.microsoft.com/en-us/power-automate/error-handling#configure-run-after)
