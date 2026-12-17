# Test Plan: Microsoft Power Automate Hands-On Course
## Topic 6: Conditions & Branching

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Test Plan: Topic 6 - Conditions & Branching |
| **Course** | Microsoft Power Automate Hands-on - Level 1 |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | August 21, 2026 |

---

### 2. Test Environment Requirements

Ensure the sandbox environment matches these criteria:
* **Target Directories:** OneDrive folders `/PowerAutomateWork/Routing/Premium/`, `/Standard/`, `/Support/`, and `/Errors/` are created and empty.
* **Workflows Status:** The flow `Ticket_Routing_Pipeline` is turned **On**.

---

### 3. Test Cases & Verification Procedures

#### Test Case 1: Switch Routing - Support Category Match
* **Description:** Verify that support inputs route directly to the Support case and write a log in the support folder.
* **Test Steps:**
  1. Open `Ticket_Routing_Pipeline` and click **Run** (or Test -> Manually).
  2. Input parameters:
     * **Department:** `Support`
     * **Amount:** `0`
  3. Click **Run flow** -> **Done**.
  4. Inspect the run history execution trace.
* **Expected Result:** The `Switch` card trace highlights the `Support` branch as active. The `Billing` case and `Default` branches are grayed out. Go to OneDrive `/PowerAutomateWork/Routing/Support/` and verify a log file is written containing the text: `Support Ticket: Customer requires help. Department logged: Support.`

---

#### Test Case 2: Nested Condition Routing - High-Value Billing (Premium)
* **Description:** Verify that billing inputs exceeding $1,000 route to the nested condition's True branch (Premium folder).
* **Test Steps:**
  1. Trigger `Ticket_Routing_Pipeline` manually.
  2. Input parameters:
     * **Department:** `Billing`
     * **Amount:** `1200`
  3. Click **Run flow** -> **Done**.
  4. Expand the run trace.
* **Expected Result:** The `Switch` card routed to `Billing`. Inside the Billing container, the nested `Condition` evaluates to `True` (Yes). The `LogPremiumBilling` action has a green checkmark. Verify OneDrive `/PowerAutomateWork/Routing/Premium/` contains the file: `premium_<timestamp>.txt`.

---

#### Test Case 3: Nested Condition Routing - Standard Billing (Standard)
* **Description:** Verify that billing inputs under or equal to $1,000 route to the nested condition's False branch (Standard folder).
* **Test Steps:**
  1. Trigger the flow. Input parameters:
     * **Department:** `Billing`
     * **Amount:** `850`
  2. Click **Run flow** -> **Done**.
* **Expected Result:** The `Switch` routed to `Billing`. The nested `Condition` evaluates to `False` (No). The `LogStandardBilling` action has a green checkmark. The premium copy action is skipped. Verify `/PowerAutomateWork/Routing/Standard/` contains the file: `standard_<timestamp>.txt`.

---

#### Test Case 4: Default Fallback Case (Case Mismatch)
* **Description:** Verify that unclassified department values execute the default fallback case.
* **Test Steps:**
  1. Trigger the flow. Input parameters:
     * **Department:** `Marketing` *(Note: does not match Billing or Support)*
     * **Amount:** `200`
  2. Click **Run flow** -> **Done**.
* **Expected Result:** The Switch bypasses both cases and routes execution to the **Default** container. The file-writing action inside Default executes successfully. Verify OneDrive `/PowerAutomateWork/Routing/Errors/` contains the log.
