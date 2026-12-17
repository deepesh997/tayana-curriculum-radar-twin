# Test Plan: Microsoft Power Automate Hands-On Course
## Topic 28: Co-authoring & Sharing

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Test Plan: Topic 28 - Co-authoring & Sharing |
| **Course** | Microsoft Power Automate Hands-on - Level 1 |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | August 21, 2026 |

---

### 2. Test Environment Requirements

Ensure the sandbox environment matches these criteria:
* **Target Directories:** OneDrive folder `/PowerAutomateWork/SharingLogs/` is created.
* **Workflows Status:** The flow `Shared_Ownership_Sandbox` is turned **On**.
* **Test Users:** Two active user accounts (Owner and Co-owner/Run-only user) are provisioned inside the tenant.

---

### 3. Test Cases & Verification Procedures

#### Test Case 1: Flow Type Conversion Verification
* **Description:** Verify that adding a co-owner converts the flow type from Personal to Team Flow.
* **Test Steps:**
  1. Open the Power Automate portal, navigate to Solutions -> `FlowFundamentalsSandbox`.
  2. Open the details page of `Shared_Ownership_Sandbox`.
  3. Under the **Owners** section, click Edit and add a test user email. Save changes.
  4. Return to the details page and verify the flow Type field.
* **Expected Result:** The flow Type displays the value **Team Flow**.

---

#### Test Case 2: Run-Only Connection Configuration (User Delegation)
* **Description:** Verify that the OneDrive connection is configured to "Provided by run-only user".
* **Test Steps:**
  1. Open the details page of `Shared_Ownership_Sandbox`.
  2. Locate the **Run-only users** section (bottom right). Click Edit.
  3. Verify the OneDrive connection dropdown value.
* **Expected Result:** The connection displays the value **Provided by run-only user**.

---

#### Test Case 3: Shared Execution File Path Verification
* **Description:** Verify that when the run-only user triggers the flow, the output text file is written to their OneDrive account, not the owner's.
* **Test Steps:**
  1. Log in to the portal using the *run-only user's* credentials.
  2. Open the shared flow and trigger a manual run.
  3. Wait for completion.
  4. Log in to the *owner's* OneDrive account. Inspect `/PowerAutomateWork/SharingLogs/`.
  5. Log in to the *run-only user's* OneDrive account. Inspect `/PowerAutomateWork/SharingLogs/`.
* **Expected Result:**
  * Owner's OneDrive: No file is created.
  * Run-only user's OneDrive: The file `share_audit.txt` is created successfully.
  * This confirms that connection credentials were delegated correctly.
 Richmond, USA
