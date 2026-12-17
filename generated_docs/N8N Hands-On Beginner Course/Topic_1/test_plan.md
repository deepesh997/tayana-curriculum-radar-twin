# Test Plan: N8N Hands-On Beginner Course
## Topic 1: Create Your First Workflow

This document outlines the test cases and validation criteria to verify that the beginner workflow has been correctly built, configured, and executed according to requirements.

---

### 1. Test Environment Setup & Preconditions

*   **Platform:** n8n instance accessible via browser.
*   **User Role:** Trainee / Employee account login.
*   **Initial State:** Blank workflow canvas open, workflow not yet saved or named.

---

### 2. Test Cases

Below is the list of test cases to verify successful completion of the exercise.

#### Test Case 1: Canvas Loading and Setup
*   **Test Case ID:** `TC-001`
*   **Linked Requirement:** `REQ-001`
*   **Description:** Verify the trainee can access the n8n editor and open a blank canvas.
*   **Steps:**
    1. Open the browser and go to the n8n instance.
    2. Click on **Workflows** in the sidebar.
    3. Click on the **Add workflow** button.
*   **Expected Result:** A blank grid editor canvas loads successfully with no pre-existing active nodes.
*   **Priority:** High

---

#### Test Case 2: Manual Trigger Configuration
*   **Test Case ID:** `TC-002`
*   **Linked Requirement:** `REQ-002`
*   **Description:** Verify the **When clicking "Test workflow"** (Manual Trigger) node is added to the canvas.
*   **Steps:**
    1. Click the **Add first step** button in the center.
    2. Search for `Manual`.
    3. Click on **When clicking "Test workflow"** node.
*   **Expected Result:** The node is placed on the canvas and labeled `"When clicking 'Test workflow'"` (or `"Manual Trigger"` depending on the version).
*   **Priority:** High

---

#### Test Case 3: Action Node Configuration
*   **Test Case ID:** `TC-003`
*   **Linked Requirement:** `REQ-003`, `REQ-005`
*   **Description:** Verify the **Edit Fields (Set)** node is added and configured with correct parameters.
*   **Steps:**
    1. Add the **Edit Fields (Set)** node and open its Configuration Panel.
    2. Add a **String** type field.
    3. Set Name to `greeting` and Value to `Hello, n8n!`.
*   **Expected Result:** The configuration panel saves the inputs. The values are saved exactly as specified.
*   **Priority:** High

---

#### Test Case 4: Node Connection
*   **Test Case ID:** `TC-004`
*   **Linked Requirement:** `REQ-004`
*   **Description:** Verify the connection between the trigger and the action node is established.
*   **Steps:**
    1. Check if an arrow flows from the right side of the **Manual Trigger** node to the left side of the **Edit Fields (Set)** node.
    2. If not connected, drag a line to connect them.
*   **Expected Result:** A solid connector arrow joins the output of the trigger node to the input of the action node.
*   **Priority:** High

---

#### Test Case 5: Workflow Execution
*   **Test Case ID:** `TC-005`
*   **Linked Requirement:** `REQ-006`, `REQ-007`
*   **Description:** Run the workflow and verify execution completes successfully with correct output data.
*   **Steps:**
    1. Click the orange **Test workflow** button.
    2. Wait for the green execution status lights to appear on both nodes.
    3. Click on the **Edit Fields (Set)** node and open the execution preview.
    4. View the output in **JSON** mode.
*   **Expected Result:**
    *   Both nodes display a green checkmark indicating success.
    *   The JSON output contains the exact key-value pair:
        ```json
        [
          {
            "greeting": "Hello, n8n!"
          }
        ]
        ```
*   **Priority:** High

---

#### Test Case 6: Naming and Saving Workflow
*   **Test Case ID:** `TC-006`
*   **Linked Requirement:** `REQ-008`
*   **Description:** Verify the workflow is named and saved in the system.
*   **Steps:**
    1. Click on the title at the top left of the screen.
    2. Input `My First N8N Workflow`.
    3. Click the **Save** button in the top right.
    4. Refresh the page or go to the Workflows dashboard and verify the workflow exists in the list.
*   **Expected Result:** The workflow is listed under the name `"My First N8N Workflow"` and can be loaded again.
*   **Priority:** Medium
