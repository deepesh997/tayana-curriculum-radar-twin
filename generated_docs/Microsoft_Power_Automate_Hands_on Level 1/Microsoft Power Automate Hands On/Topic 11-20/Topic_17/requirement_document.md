# Requirement Document: Microsoft Power Automate Hands-On Course
## Topic 17: Retry Policies

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 17 - Retry Policies |
| **Course** | Microsoft Power Automate Hands-on - Level 1 |
| **Target Audience** | Business Analyst / Automation Engineer / Citizen Developer / IT Professional |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | August 21, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The primary objective of this module is to guide trainees through the configuration of **Retry Policies** on API-based action cards in Power Automate. Trainees will study the difference between transient connection failures (HTTP 408, 429, 5xx) and permanent failures. The course covers how to configure Fixed Interval and Exponential Backoff retry parameters inside card settings to build fault-tolerant integrations.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Accessing the Settings panel of HTTP and connector actions to adjust retry rules.
    *   Comparing retry mechanics: None, Default, Fixed Interval, and Exponential Interval.
    *   Configuring custom retry limits (max count) and wait durations.
    *   Tracing retry execution blocks inside the flow's execution logs.
*   **Out of Scope:**
    *   Deploying dynamic mock servers that simulate transient HTTP codes (mock execution will rely on manual settings inspection and static verification).

---

### 3. Target Audience Requirements (Pre-requisites)
*   A machine running Windows, macOS, or Linux with an active internet connection.
*   Completion of Topics 1 through 16.
*   A Power Apps Developer Plan environment (enabling access to the premium HTTP connector).

---

### 4. Business Requirements Document (BRD)

| ID | Business Requirement | Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-001** | Fault-Tolerant Integrations | Integrations must tolerate brief network dropouts or API rate-limiting delays without failing critical transactions. | High |
| **BRD-002** | Efficient Backoffs | Retrying blocked calls must use dynamic pauses (backoff) to prevent overloading external systems. | High |

---

### 5. Product Requirements Document (PRD)

| ID | Product Requirement | User Value | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-001** | Action Settings Interface | Users can access retry parameter inputs (Fixed, Exponential) directly on any connector card. | High |
| **PRD-002** | Automatic Retry Execution | The workflow engine automatically retries failed connector calls in the background based on defined rules. | High |

---

### 6. Software Requirements Specification (SRS)

#### 6.1 Functional Requirements

| ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **FR-001** | Sandbox Environment | Trainees shall execute the exercises within a developer environment enabling the premium **HTTP** action card. | High |
| **FR-002** | HTTP Action Card | The flow shall execute an **HTTP GET** action targeting a public API URL. | High |
| **FR-003** | Settings Audit | The HTTP GET card settings must be customized to use an **Exponential Interval** retry policy. | High |
| **FR-004** | Retry Count Bound | The exponential retry policy must specify a retry count of `3` attempts. | High |
| **FR-005** | Retry Interval Bound | The exponential retry policy must define minimum and maximum interval bounds. | High |
| **FR-006** | Success Logging | After the HTTP action executes, the flow shall write a status receipt to OneDrive `/PowerAutomateWork/RetryLogs/`. | High |

#### 6.2 Non-Functional Requirements

| ID | Category | Requirement | Measurement |
| :--- | :--- | :--- | :--- |
| **NFR-001** | Reliability | The workflow engine must wait the exact duration calculated by the exponential backoff algorithm before retrying. | Run history time audit |
| **NFR-002** | Stability | If all retry attempts fail, the action must report a failure state, triggering any downstream error-handling scopes. | Exception validation |

---

### 7. Technical Requirements

| ID | Technical Requirement | Details |
| :--- | :--- | :--- |
| **TR-001** | Retry JSON Schema | The retry policy JSON block in the action must specify: <br>`"retryPolicy": { "type": "exponential", "count": 3, "minInterval": "PT10S", "maxInterval": "PT1M" }`. |
| **TR-002** | Target Endpoint | The GET request URL must target: `https://jsonplaceholder.typicode.com/posts/2`. |

---

### 8. User Stories

| ID | User Story | Acceptance Criteria | Priority | Linked Req |
| :--- | :--- | :--- | :--- | :--- |
| **US-001** | As a Systems Architect, I want our integrations to use exponential backoff, so that transient connection drops are bypassed. | **Given** an action setting, **When** Exponential is configured with count 3, **Then** the card retries up to 3 times before failing. | High | `FR-003`, `FR-004`, `FR-005` |
| **US-002** | As an Operator, I want to verify retry attempts in the trace log, so that I can audit API response histories. | **Given** a failed run, **When** checking run history outputs, **Then** timestamps of each retry attempt are visible. | High | `FR-002`, `FR-006` |

---

### 9. Traceability Matrix

| Requirement Name | BRD Mapping | PRD Mapping | Functional Req | User Story |
| :--- | :--- | :--- | :--- | :--- |
| **Exponential Retry Backoff** | `BRD-001`, `BRD-002` | `PRD-001` | `FR-001`, `FR-003`, `FR-004`, `FR-005` | `US-001` |
| **Retry Status Verification** | `BRD-001` | `PRD-002` | `FR-002`, `FR-006` | `US-002` |

---

### 10. References
*   [Microsoft Learn: Configure Retry Policies in Cloud Workflows](https://learn.microsoft.com/en-us/azure/logic-apps/logic-apps-exception-handling#retry-policies)
*   [Handle Transient Failures and Throttling in Power Automate](https://learn.microsoft.com/en-us/power-automate/limits-and-config#retry-policy)
