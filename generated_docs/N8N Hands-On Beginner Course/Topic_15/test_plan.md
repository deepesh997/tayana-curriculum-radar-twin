# Test Plan: N8N Hands-On Beginner Course
## Topic 15: Split in Batches & Basic Error Handling

This document outlines the test cases and validation criteria to verify that a trainee can successfully implement the Split in Batches node to loop through datasets and apply Continue on Fail settings to handle individual item failures.

---

### 1. Test Environment Setup & Preconditions

*   **Platform:** n8n instance accessible via browser.
*   **User Role:** Trainee / Employee account login.
*   **Initial State:** The workspace has `Topic 15 Split in Batches Workflow` loaded, consisting of:
    *   Manual Trigger -> Edit Fields (Mock Items List) -> Split in Batches -> HTTP Request (Fetch Details) -> Loop back connection.
    *   The "Done" output of the Split in Batches node is connected to an Edit Fields node named `Compile Final List`.
*   **Pre-requisites:**
    *   Completion of prior modules (Topic 1 to Topic 14).
    *   Outbound internet access to query test API URLs.

---

### 2. Test Cases

Below is the list of test cases to verify the Split in Batches & Error Handling learning objectives.

#### Test Case 1: Workflow Setup and Naming
*   **Test Case ID:** `TC-001`
*   **Linked Requirement:** `REQ-007`
*   **Description:** Verify the trainee creates a new workflow and names it correctly.
*   **Steps:**
    1. Create a blank workflow.
    2. Change the title to `Topic 15 Split in Batches Workflow` and save.
*   **Expected Result:** The workflow is saved under the correct name.
*   **Priority:** High

---

#### Test Case 2: Mock Items List Configuration
*   **Test Case ID:** `TC-002`
*   **Linked Requirement:** `REQ-003`, `REQ-005`
*   **Description:** Verify mock data contains 5 items, with 1 item designed to trigger a network failure.
*   **Steps:**
    1. Open the configuration of the `Mock Items List` node.
    2. Check the output JSON array.
*   **Expected Result:** The node outputs an array of 5 objects containing a `url` field:
    *   Items 1, 2, 4, 5: `url` = `https://jsonplaceholder.typicode.com/posts/1` (valid URL)
    *   Item 3: `url` = `https://invalid-url-domain-does-not-exist.xyz/` (invalid URL)
*   **Priority:** High

---

#### Test Case 3: Split in Batches Node Configuration
*   **Test Case ID:** `TC-003`
*   **Linked Requirement:** `REQ-001`, `REQ-002`
*   **Description:** Verify that the Split in Batches node has batch size set to 2.
*   **Steps:**
    1. Open the configuration of the Split in Batches node.
    2. Verify **Batch Size** parameter value.
*   **Expected Result:** Batch Size is set to `2`.
*   **Priority:** High

---

#### Test Case 4: Continue on Fail Configuration
*   **Test Case ID:** `TC-004`
*   **Linked Requirement:** `REQ-005`
*   **Description:** Verify that the HTTP Request node has error handling enabled.
*   **Steps:**
    1. Open the configuration of the HTTP Request node inside the loop (named `Fetch Details`).
    2. Open the **Settings** tab (or options gear icon).
    3. Verify that **On Error** (or Continue on Fail) is set to **`Continue`** (or enabled).
*   **Expected Result:** Error handling settings indicate the node will continue execution upon failure.
*   **Priority:** High

---

#### Test Case 5: Feedback Loop Path Verification
*   **Test Case ID:** `TC-005`
*   **Linked Requirement:** `REQ-003`
*   **Description:** Verify that the loop connector path is configured correctly to avoid infinite recursion.
*   **Steps:**
    1. Inspect the connections in the editor canvas.
    2. Check that the output of `Fetch Details` node connects back to the input of the `Split in Batches` node.
*   **Expected Result:** Loop routes back to the Split in Batches input connector, forming a closed cycle.
*   **Priority:** High

---

#### Test Case 6: Resiliency and Failure Survival Verification
*   **Test Case ID:** `TC-006`
*   **Linked Requirement:** `REQ-006`, `REQ-007`
*   **Description:** Verify that the workflow survives the network failure on Item 3 and finishes processing subsequent items.
*   **Steps:**
    1. Click the **Test workflow** button in n8n.
    2. Watch the execution flow.
*   **Expected Result:** 
    *   When processing the batch containing the invalid URL, the `Fetch Details` node displays a warning/error state but does not halt the workflow.
    *   The loop continues to process the next batch.
*   **Priority:** High

---

#### Test Case 7: Completion Branch Execution
*   **Test Case ID:** `TC-007`
*   **Linked Requirement:** `REQ-004`, `REQ-007`
*   **Description:** Verify that the Done branch of the Split in Batches node executes after all items are processed.
*   **Steps:**
    1. Run the entire workflow.
    2. Check that the node `Compile Final List` (connected to the Done port) executes.
*   **Expected Result:** 
    *   The `Compile Final List` node executes successfully once all 3 loops are completed.
    *   All 5 items (including the error payload from the failed request) are output.
*   **Priority:** High
