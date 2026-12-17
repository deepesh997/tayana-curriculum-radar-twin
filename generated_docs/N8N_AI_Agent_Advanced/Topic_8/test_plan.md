# Test Plan: N8N AI Agent Advanced Hands-On Course
## Topic 8: Single-Agent vs. Multi-Agent Systems

This document outlines the test cases and validation criteria to verify that a trainee can successfully construct multi-agent chains, define specialized roles, configure context handoff variables, and test collaboration flows.

---

### 1. Test Environment Setup & Preconditions

*   **Platform:** An active n8n instance and configured LLM credentials.
*   **User Role:** Trainee / Employee developer account.
*   **Initial State:** The trainee has completed Topic 7 and has a blank canvas ready.
*   **Pre-requisites:**
    *   Active internet connection for API querying.

---

### 2. Test Cases

Below is the list of test cases to verify the Multi-Agent Systems learning objectives.

#### Test Case 1: Model Node Selection & Independent Mappings
*   **Test Case ID:** `TC-001`
*   **Linked Requirement:** `REQ-001`, `TR-003`
*   **Description:** Confirm that both agents are connected to independent model configurations.
*   **Steps:**
    1. Double-click the model node connected to the `Researcher_Agent`. Verify **Temperature** is set to `0.0`.
    2. Double-click the model node connected to the `Editor_Agent`. Verify **Temperature** is set to `0.7`.
*   **Expected Result:** Both agent nodes have independent model sub-nodes with different temperature thresholds configured.
*   **Priority:** High

---

#### Test Case 2: Tool Exclusion Restrictive Guardrail
*   **Test Case ID:** `TC-002`
*   **Linked Requirement:** `REQ-003`
*   **Description:** Verify that the copywriter/editor agent is restricted from calling tools.
*   **Steps:**
    1. Inspect the `Editor_Agent` node on the canvas.
*   **Expected Result:** The Tools slot on the `Editor_Agent` node is empty (no tools connected), preventing tool selection hallucinations.
*   **Priority:** High

---

#### Test Case 3: Sequential Pipeline Routing Flow
*   **Test Case ID:** `TC-003`
*   **Linked Requirement:** `REQ-006`
*   **Description:** Verify that n8n routes execution linearly through the agent chain.
*   **Steps:**
    1. Open the Chat Message preview pane.
    2. Input: `"Look up database record 2 and write an email summary."`
    3. Click Send.
    4. View the execution log timeline.
*   **Expected Result:** The execution timeline shows `Researcher_Agent` completes its run, and only then does `Editor_Agent` trigger and execute.
*   **Priority:** High

---

#### Test Case 4: Handoff Variable Capture and Mapping
*   **Test Case ID:** `TC-004`
*   **Linked Requirement:** `REQ-004`, `TR-001`, `REQ-005`
*   **Description:** Confirm that the Researcher's output is mapped into the Editor's input prompt.
*   **Steps:**
    1. Click on the completed `Editor_Agent` execution node.
    2. View its Input properties.
    3. Inspect the prompt payload.
*   **Expected Result:** The input prompt text matches the mapped expression values, successfully capturing the original query and the raw facts string retrieved by the researcher.
*   **Priority:** High

---

#### Test Case 5: Output Consistency Validation
*   **Test Case ID:** `TC-005`
*   **Linked Requirement:** `REQ-002`, `REQ-003`
*   **Description:** Verify that the final editor response contains the correct database facts without making up details.
*   **Steps:**
    1. Check the final text response outputted by the `Editor_Agent`.
    2. Compare the text details (e.g. titles or IDs) against the raw mock REST API response values.
*   **Expected Result:** The newsletter output contains the exact title and body content returned by the REST API database search tool, formatted in a professional, polite tone.
*   **Priority:** High
