# Implementation Plan: Microsoft Power Automate Hands-On Course
## Topic 29: Admin Governance & DLP (Step-by-Step Guide)

This step-by-step guide walks you through analyzing and verifying **Admin Governance & DLP** (Data Loss Prevention) rules. You will build a hands-on project to practice:
1. Creating a compliance test flow combining Business and Non-Business connectors.
2. Troubleshooting compiler policy violations when saving flows.
3. Auditing connector classification settings inside the Power Platform.

---

### Step 1: Initialize the Compliance Check Flow

Create a new flow inside your solution sandbox.

1. Navigate to the Power Automate Portal: `https://make.powerautomate.com/`.
2. Click **Solutions** -> open `EnterpriseInvoiceSolution`.
3. Click **+ New** -> **Automation** -> **Cloud flow** -> **Instant**.
4. Configure parameters:
   * **Flow name:** `DLP_Compliance_Test_Flow`
   * **Trigger:** Select **Manually trigger a flow**.
   * Click **Create**.

---

### Step 2: Add Business Connector (OneDrive)

Add an action linked to corporate/business directories.

1. Click **+** -> **Add an action** below the trigger.
2. Search and select: **Get file content - OneDrive for Business** (classified under the **Business** DLP connector group). Set parameters:
   * **File:** Select any mock text file path (e.g. `/PowerAutomateWork/receipt.txt`).

---

### Step 3: Add Non-Business Connector (Gmail or RSS)

Add an action card classified under personal/non-business directories.

1. Click **Add an action** below the OneDrive card.
2. Search and select: **Send email (V2) - Gmail** (or **RSS** / standard personal **Mail** connector).
   * *Note: Corporate IT administrators classify personal consumer services (like Gmail, Twitter, RSS) under the Non-Business group to prevent business data exfiltration.*
3. Set mock parameters:
   * **To:** `test@domain.com`
   * **Subject:** `DLP Test Sync`
   * **Body:** Select the **File content** token from the preceding OneDrive card outputs.
4. Click **Save** in the top-right toolbar.

---

### Step 4: Verify DLP Policy Validation Interception

Observe how the compiler blocks saving if a DLP policy is violated in the environment.

1. **DLP Active Scenario (Policy Blocked):**
   * If your M365 tenant has an active DLP policy restricting OneDrive (Business) from sharing data with Gmail (Non-Business):
     * The save operation will fail immediately.
     * The designer will display a red error banner at the top of the screen:
       `Flow save failed because of Data Loss Prevention (DLP) policy violation.`
     * The details panel will list the policy name (e.g. `Default Tenant Security Rules`) and the blocked connector mapping.
     * *The flow cannot be turned On or executed, securing corporate files.*

2. **DLP Inactive Scenario (Allowing Save - Audit Steps):**
   * If no active DLP policy restricts these connectors in your personal developer sandbox environment, the flow will save successfully.
   * You can check the environment's active DLP settings manually:
     1. Open the **Power Platform Admin Center**: `https://admin.powerplatform.microsoft.com/`.
     2. Expand **Policies** in the left sidebar -> select **Data policies**.
     3. Open the active default policy.
     4. Click **Connectors** and review the lists:
        * **Business:** (e.g., SharePoint, OneDrive, SQL).
        * **Non-Business:** (e.g., Gmail, Twitter, Slack).
        * **Blocked:** (e.g., HTTP, custom API connectors).
     5. Verify that OneDrive and Gmail sit in different lists, proving the boundary is defined.

---

### Step 5: Clean Up and Save Compliance Flow

Ensure the flow complies with default rules before wrapping up the lab.

1. Open `DLP_Compliance_Test_Flow` in edit mode.
2. Delete the **Gmail** (or Non-Business) card from the canvas.
3. Click **Add an action** in its place.
4. Search and select: **Send an email (V2) - Office 365 Outlook** (classified under the **Business** group, matching OneDrive). Set parameters:
   * **To:** Enter your own email.
   * **Subject:** `DLP Compliance Verified`
   * **Body:** Map the OneDrive file content token.
5. Click **Save**.
6. The flow saves successfully. Trigger a manual run to confirm it executes without errors.
   *This confirms that integrations combining connectors within the same DLP group execute successfully, while cross-boundary connections are blocked.*
 Richmond, USA

---

### Step 6: Detailed Troubleshooting Reference

| Issue | Root Cause | Detailed Solution |
| :--- | :--- | :--- |
| **Save failed due to policy violation** | Boundary violation. | Verify that the flow does not mix Business (OneDrive) and Non-Business (Gmail/Twitter) connectors. |
