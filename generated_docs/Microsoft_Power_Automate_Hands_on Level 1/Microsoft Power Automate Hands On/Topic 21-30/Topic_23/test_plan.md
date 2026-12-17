# Test Plan: Microsoft Power Automate Hands-On Course
## Topic 23: Connection References

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Test Plan: Topic 23 - Connection References |
| **Course** | Microsoft Power Automate Hands-on - Level 1 |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | August 21, 2026 |

---

### 2. Test Environment Requirements

Ensure the sandbox environment matches these criteria:
* **Solution Bundle:** Flow `Connection_Reference_Flow` and Connection Reference `tr_OneDriveConnectionReference` reside inside the solution container `EnterpriseInvoiceSolution`.
* **Workflows Status:** The flow is turned **On**.

---

### 3. Test Cases & Verification Procedures

#### Test Case 1: Connection Reference Creation & Association
* **Description:** Verify that the Connection Reference is declared and associated with the target flow.
* **Test Steps:**
  1. Open the Power Automate portal, go to Solutions -> `EnterpriseInvoiceSolution`.
  2. Filter component list by **Connection references** tab.
  3. Verify display name and schema name.
* **Expected Result:**
  * Component displays: `tr_OneDriveConnectionReference`.
  * Connector type maps to: `OneDrive for Business`.

---

#### Test Case 2: Dependency Mapping Verification
* **Description:** Verify that the workflow depends on the connection reference pointer rather than personal credentials directly.
* **Test Steps:**
  1. Open the solution components list.
  2. Select `Connection_Reference_Flow` -> click **Advanced** -> **Show dependencies**.
* **Expected Result:** The visual dependency map displays a link connecting `Connection_Reference_Flow` to `tr_OneDriveConnectionReference`.

---

#### Test Case 3: Flow Execution & Logging
* **Description:** Verify that the flow executes successfully using the reference mapping.
* **Test Steps:**
  1. Trigger `Connection_Reference_Flow` manually.
  2. Wait for completion. Inspect the execution trace.
* **Expected Result:** The Create file card displays a green checkmark. Verify OneDrive folder `/PowerAutomateWork/` contains `reference_log.txt`.

---

#### Test Case 4: Global Re-mapping Verification
* **Description:** Verify that changing credentials at the reference level propagates updates to the flow.
* **Test Steps:**
  1. Edit `tr_OneDriveConnectionReference` in the Solution manager.
  2. Select a different connection profile from the dropdown and save.
  3. Rerun `Connection_Reference_Flow`.
* **Expected Result:** The execution trace completes successfully. The card inputs display mapping to the updated connection credential profile.
 Richmond, USA
