# Test Plan: Microsoft Power Automate Hands-On Course
## Topic 29: Admin Governance & DLP

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Test Plan: Topic 29 - Admin Governance & DLP |
| **Course** | Microsoft Power Automate Hands-on - Level 1 |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | August 21, 2026 |

---

### 2. Test Environment Requirements

Ensure the sandbox environment matches these criteria:
* **M365 Tenant:** Access to the Power Platform Admin Center is available (to inspect active default data policies).
* **Workflows Status:** The test flow `DLP_Compliance_Test_Flow` resides in solution `EnterpriseInvoiceSolution`.

---

### 3. Test Cases & Verification Procedures

#### Test Case 1: DLP Group Classification Audit
* **Description:** Verify that OneDrive Business and personal Gmail reside in separate connector groups inside the admin center.
* **Test Steps:**
  1. Open the Power Platform Admin Center: `https://admin.powerplatform.microsoft.com/`.
  2. Navigate to **Policies** -> **Data policies**.
  3. Select the default policy -> click **Connectors**.
  4. Search for: `OneDrive for Business` and `Gmail`.
* **Expected Result:**
  * OneDrive for Business is classified in the **Business** list.
  * Gmail (or personal connectors) is classified in the **Non-Business** (or Blocked) list.

---

#### Test Case 2: DLP Save Block Interception (Failure Path)
* **Description:** Verify that the flow designer blocks saving when a flow combines OneDrive and Gmail.
* **Test Steps:**
  1. Open the Power Automate portal, go to solutions -> open `DLP_Compliance_Test_Flow` in edit mode.
  2. Add the **Get file content - OneDrive for Business** action.
  3. Add the **Send email (V2) - Gmail** action. Map the OneDrive content token inside the email body.
  4. Click **Save** in the designer toolbar.
* **Expected Result:** The save operation fails. A red error banner appears: `Flow save failed because of Data Loss Prevention (DLP) policy violation.`

---

#### Test Case 3: Compliance Save Success (Success Path)
* **Description:** Verify that replacing the Non-Business connector with a Business connector allows the flow to save and execute.
* **Test Steps:**
  1. Delete the Gmail action from the canvas.
  2. Add the **Send an email (V2) - Office 365 Outlook** card (both are in the Business group).
  3. Click **Save**.
  4. Trigger a manual run.
* **Expected Result:**
  * The flow saves successfully.
  * The execution trace completes with a green checkmark.
 Richmond, USA
