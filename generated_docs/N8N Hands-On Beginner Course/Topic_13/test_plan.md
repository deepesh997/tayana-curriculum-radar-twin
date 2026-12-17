# Test Plan: N8N Hands-On Beginner Course
## Topic 13: IF Node & Conditional Logic

This document outlines the test cases and validation criteria to verify that a trainee can successfully configure the IF node in n8n to filter and route items along True and False branches based on specific conditions.

---

### 1. Test Environment Setup & Preconditions

*   **Platform:** n8n instance accessible via browser.
*   **User Role:** Trainee / Employee account login.
*   **Initial State:** The workspace has `Topic 13 IF Node Workflow` loaded, consisting of:
    *   Manual Trigger -> Edit Fields (Mock Orders) -> IF (Check Order VIP Status) -> True branch: Edit Fields (Set VIP) -> False branch: Edit Fields (Set Regular).
*   **Pre-requisites:**
    *   Completion of prior modules (Topic 1 to Topic 12).

---

### 2. Test Cases

Below is the list of test cases to verify the IF Node & Conditional Logic learning objectives.

#### Test Case 1: Workflow Setup and Naming
*   **Test Case ID:** `TC-001`
*   **Linked Requirement:** `REQ-007`
*   **Description:** Verify the trainee creates a new workflow and names it correctly.
*   **Steps:**
    1. Create a blank workflow.
    2. Change the title to `Topic 13 IF Node Workflow` and save.
*   **Expected Result:** The workflow is saved under the correct name.
*   **Priority:** High

---

#### Test Case 2: Mock Orders Configuration
*   **Test Case ID:** `TC-002`
*   **Linked Requirement:** `REQ-003`
*   **Description:** Verify that the mock data contains multiple records representing orders with different amounts.
*   **Steps:**
    1. Open the configuration of the `Mock Orders` node.
    2. Check the output values (array of items).
*   **Expected Result:** The node outputs at least two test profiles:
    *   Item 1: `customerName` = `Alice`, `orderValue` = 150 (should route True)
    *   Item 2: `customerName` = `Bob`, `orderValue` = 75 (should route False)
*   **Priority:** High

---

#### Test Case 3: IF Node Condition Setup
*   **Test Case ID:** `TC-003`
*   **Linked Requirement:** `REQ-001`, `REQ-002`, `REQ-003`
*   **Description:** Verify that the IF node comparison operator and inputs are configured correctly.
*   **Steps:**
    1. Open the configuration of the IF node named `Check Order VIP Status`.
    2. Verify the condition setup:
       *   **Type of comparison:** Number (or Numeric).
       *   **Value 1:** Expression `{{ $json.orderValue }}`.
       *   **Operator:** `Greater Than` (or `Greater Than or Equal`).
       *   **Value 2:** Static value `100`.
*   **Expected Result:** The node is set to evaluate if the order amount is greater than or equal to 100.
*   **Priority:** High

---

#### Test Case 4: True Branch Verification
*   **Test Case ID:** `TC-004`
*   **Linked Requirement:** `REQ-004`, `REQ-006`
*   **Description:** Verify that items meeting the condition route to the True path.
*   **Steps:**
    1. Run the `Check Order VIP Status` node.
    2. Check the **True** output channel of the IF node.
*   **Expected Result:** 
    *   The True branch output displays only the item where `customerName` = `Alice` (`orderValue` = 150).
    *   The downstream node `Set VIP` (which appends `status` = `VIP`) executes for Alice's record.
*   **Priority:** High

---

#### Test Case 5: False Branch Verification
*   **Test Case ID:** `TC-005`
*   **Linked Requirement:** `REQ-005`, `REQ-006`
*   **Description:** Verify that items failing the condition route to the False path.
*   **Steps:**
    1. Run the `Check Order VIP Status` node.
    2. Check the **False** output channel of the IF node.
*   **Expected Result:** 
    *   The False branch output displays only the item where `customerName` = `Bob` (`orderValue` = 75).
    *   The downstream node `Set Regular` (which appends `status` = `Regular`) executes for Bob's record.
*   **Priority:** High

---

#### Test Case 6: End-to-End Execution and Results
*   **Test Case ID:** `TC-006`
*   **Linked Requirement:** `REQ-007`
*   **Description:** Verify that running the workflow routes all items correctly and outputs appropriate states.
*   **Steps:**
    1. Click the **Test workflow** button in n8n.
    2. Inspect that all nodes turn green.
    3. Examine the outputs of the downstream leaf nodes.
*   **Expected Result:** 
    *   The entire workflow runs without errors.
    *   Both branches execute successfully.
    *   Alice has been marked as `VIP` and Bob has been marked as `Regular`.
*   **Priority:** High
