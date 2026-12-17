# Requirement Document: Microsoft Power Automate Hands-On Course
## Topic 19: Child Flows

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 19 - Child Flows |
| **Course** | Microsoft Power Automate Hands-on - Level 1 |
| **Target Audience** | Business Analyst / Automation Engineer / Citizen Developer / IT Professional |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | August 21, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The primary objective of this module is to guide trainees through the implementation of a modular parent-child workflow architecture inside solutions. Trainees will study why solution packaging is mandatory for child flow execution. The course covers how to configure a **Child Flow** using virtual response buttons, pass variables/parameters from the **Parent Flow**, execute child processes synchronously, and return status codes and message strings back to the parent.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Packaging parent and child workflows inside a single Solution sandbox.
    *   Constructing a modular **Child Flow** that triggers on a manual virtual input block and responds using **Respond to a PowerApp or flow**.
    *   Invoking the child workflow from a **Parent Flow** using the **Run a Child Flow** action.
    *   Mapping dynamic parameter variables (strings) from parent to child.
    *   Evaluating return data parameters sent back by the child workflow.
*   **Out of Scope:**
    *   Calling child flows across separate non-solution cloud environments (flows must reside in the same solution).

---

### 3. Target Audience Requirements (Pre-requisites)
*   A machine running Windows, macOS, or Linux with an active internet connection.
*   Completion of Topics 1 through 18.
*   Access to a Microsoft 365 or developer sandbox account.

---

### 4. Business Requirements Document (BRD)

| ID | Business Requirement | Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-001** | Modular Code Reusability | Common utility processes (like sending uniform logs or notifications) must be consolidated into reusable helper workflows to avoid duplication. | High |
| **BRD-002** | Centralized Maintenance | Updates to core notification schemas must be made in a single centralized flow rather than editing dozens of separate flows. | High |

---

### 5. Product Requirements Document (PRD)

| ID | Product Requirement | User Value | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-001** | Synchronous Sub-Runs | The parent workflow halts execution while calling the child flow, resuming only after receiving the child's return payload. | High |
| **PRD-002** | Multi-Parameter Handshakes | The workflow engine handles mapping multiple input parameters and return parameters between flows. | High |

---

### 6. Software Requirements Specification (SRS)

#### 6.1 Functional Requirements

| ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **FR-001** | Solution Context | Both parent and child flows shall be created inside the solution `FlowFundamentalsSandbox`. | High |
| **FR-002** | Child Flow Trigger | The child flow shall trigger via **Manually trigger a flow**, accepting parameters: `Subj` and `Msg`. | High |
| **FR-003** | Child Flow Action | The child flow shall write the passed parameters to `/PowerAutomateWork/ChildLogs/log.txt`. | High |
| **FR-004** | Child Flow Return | The child flow shall execute **Respond to a PowerApp or flow**, returning a text parameter: `ResultStatus` set to `Success`. | High |
| **FR-005** | Parent Flow Trigger | The parent flow shall trigger manually via a button input. | High |
| **FR-006** | Run Child Call | The parent flow shall call the child flow using **Run a Child Flow - Flow**. | High |
| **FR-007** | Parameter Transfer | The parent shall map values: `Subj` set to `Parent Execution` and `Msg` set to `Dynamic data from parent`. | High |
| **FR-008** | Response Check | The parent flow shall evaluate the returned `ResultStatus` parameter in a condition card. | High |

#### 6.2 Non-Functional Requirements

| ID | Category | Requirement | Measurement |
| :--- | :--- | :--- | :--- |
| **NFR-001** | Transportability | The connection configuration on the Run Child action card must map to a Connection Reference to ensure portability. | Solution export check |
| **NFR-002** | Performance | The response handshake between parent and child execution threads must complete in under 500 milliseconds. | Trace latency log |

---

### 7. Technical Requirements

| ID | Technical Requirement | Details |
| :--- | :--- | :--- |
| **TR-001** | Child Connection Run-Only | The child flow **Run-only users** properties must specify connection references rather than user-delegated tokens. |
| **TR-002** | Return Schema Format | The response action must use properties: `{ "ResultStatus": "Success" }`. |

---

### 8. User Stories

| ID | User Story | Acceptance Criteria | Priority | Linked Req |
| :--- | :--- | :--- | :--- | :--- |
| **US-001** | As a Systems Architect, I want unified email helper flows, so that I can reuse the same notification logic across 10 parent workflows. | **Given** a child notification flow, **When** parent triggers a run child step, **Then** parameters are received and executed. | High | `FR-002`, `FR-003`, `FR-006`, `FR-007` |
| **US-002** | As an Operations Developer, I want to verify child response values inside parent conditions, so that I can route errors if child steps fail. | **Given** a child flow completion, **When** parent receives the return parameter, **Then** condition routes successfully. | High | `FR-004`, `FR-008` |

---

### 9. Traceability Matrix

| Requirement Name | BRD Mapping | PRD Mapping | Functional Req | User Story |
| :--- | :--- | :--- | :--- | :--- |
| **Modular Sub-Runs** | `BRD-001` | `PRD-001` | `FR-001`, `FR-002`, `FR-005`, `FR-006`, `FR-007` | `US-001` |
| **Response Handshake** | `BRD-002` | `PRD-002` | `FR-003`, `FR-004`, `FR-008` | `US-002` |

---

### 10. References
*   [Microsoft Learn: Create Child Flows in Power Automate Solutions](https://learn.microsoft.com/en-us/power-automate/create-child-flows)
*   [Configure Run-Only User Permissions for Solution Child Flows](https://learn.microsoft.com/en-us/power-automate/run-only-user-permissions)
 Richmond, USA
