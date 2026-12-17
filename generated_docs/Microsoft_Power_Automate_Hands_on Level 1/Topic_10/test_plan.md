# Test Plan: Microsoft Power Automate Hands-On Course
## Topic 10: Connectors

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Test Plan: Topic 10 - Connectors |
| **Course** | Microsoft Power Automate Hands-on - Level 1 |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | August 21, 2026 |

---

### 2. Test Environment Requirements

Ensure the sandbox environment matches these criteria:
* **Target Directories:** OneDrive folder `/PowerAutomateWork/ConnectorsLogs/` is created.
* **Excel File:** File `/PowerAutomateWork/ConnectorTracker.xlsx` is created and contains the table `Table1` with the row: `Topic 10 Lab` / `Trainee` / `Active`.
* **Workflows Status:** The flow `Multi_Connector_Pipeline` is turned **On** in your solution sandbox.

---

### 3. Test Cases & Verification Procedures

#### Test Case 1: Excel Connector Query (Get Row)
* **Description:** Verify that the Excel Online connector successfully queries the target file and returns the correct columns.
* **Test Steps:**
  1. Open `Multi_Connector_Pipeline` and click **Run** (or Test -> Manually).
  2. In the input prompt, enter: `Topic 10 Lab` (matching the table key value).
  3. Click **Run flow** -> **Done**.
  4. Open the execution trace and expand the **Get a row** Excel card.
* **Expected Result:** The Outputs body displays the row properties:
  `TaskName: Topic 10 Lab`, `Owner: Trainee`, and `Status: Active`.

---

#### Test Case 2: Multi-Connector File Logging Verification
* **Description:** Verify that the retrieved Excel metadata is written successfully to OneDrive by the OneDrive connector.
* **Test Steps:**
  1. Inspect the successful run trace from Test Case 1.
  2. Navigate to OneDrive directory `/PowerAutomateWork/ConnectorsLogs/`.
  3. Locate the newly created text file `receipt_<timestamp>.txt`.
  4. Open the file and verify the text.
* **Expected Result:** The file contains the correct text structure:
  ```text
  Connector Audit Output:
  Task Name: Topic 10 Lab
  Owner Account: Trainee
  Status Flag: Active
  ```

---

#### Test Case 3: Solution Connection Reference Audit
* **Description:** Verify that the flow components utilize Solution Connection References rather than direct personal connections.
* **Test Steps:**
  1. Open the Power Automate portal, go to Solutions -> `FlowFundamentalsSandbox`.
  2. Click on the **Connection references** tab in the sidebar.
  3. Inspect the listed items.
* **Expected Result:** The solution lists references for Excel Online, OneDrive for Business, and Outlook. Verify that the flows display connection references mapped in their JSON metadata structures.

---

#### Test Case 4: DLP Policy Compliance Check
* **Description:** Verify that the connectors are not blocked by administrative security policies.
* **Test Steps:**
  1. Inspect the flow checker diagnostic panel in the designer toolbar.
  2. Inspect the latest run status.
* **Expected Result:** The flow checker registers 0 warnings or blocks. The execution completes successfully without showing a DLP policy violation error.
