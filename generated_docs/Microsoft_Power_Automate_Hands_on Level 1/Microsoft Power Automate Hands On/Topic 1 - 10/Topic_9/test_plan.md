# Test Plan: Microsoft Power Automate Hands-On Course
## Topic 9: Data Operations

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Test Plan: Topic 9 - Data Operations |
| **Course** | Microsoft Power Automate Hands-on - Level 1 |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | August 21, 2026 |

---

### 2. Test Environment Requirements

Ensure the sandbox environment matches these criteria:
* **Workflows Status:** The flow `Data_Operations_Sandbox` is turned **On**.
* **M365 Mailbox:** The Outlook.com or Exchange mailbox is active and accessible.

---

### 3. Test Cases & Verification Procedures

#### Test Case 1: In-Memory Filter Array Verification (Price Threshold)
* **Description:** Verify that `Filter Array` successfully extracts elements exceeding $100 and discards elements under the threshold.
* **Test Steps:**
  1. Open `Data_Operations_Sandbox` and click **Run** (or Test -> Manually).
  2. Paste the following JSON array into the inputs field:
     ```json
     [
       { "ItemName": "Item A", "Price": 50, "CustomerName": "X" },
       { "ItemName": "Item B", "Price": 150, "CustomerName": "Y" },
       { "ItemName": "Item C", "Price": 200, "CustomerName": "Z" }
     ]
     ```
  3. Click **Run flow** -> **Done**.
  4. Open the execution trace and expand the **Filter array** card.
* **Expected Result:** The Inputs body lists 3 objects. The Outputs body lists 2 objects (Item B and Item C). Item A is successfully filtered out.

---

#### Test Case 2: Array Key Mapping Verification (Select Action)
* **Description:** Verify that `Select` renames keys and filters columns correctly in-memory.
* **Test Steps:**
  1. Inspect the same execution trace from Test Case 1.
  2. Expand the **Select** card.
  3. Inspect the outputs JSON array.
* **Expected Result:** The output array contains objects with keys renamed to `Product` and `Client`. Verify the keys `ItemName` and `CustomerName` no longer exist.
  ```json
  [
    { "Product": "Item B", "Client": "Y" },
    { "Product": "Item C", "Client": "Z" }
  ]
  ```

---

#### Test Case 3: Parse JSON Schema Enforcement
* **Description:** Verify that the schema parser throws an error if required properties are missing.
* **Test Steps:**
  1. Run `Data_Operations_Sandbox` again.
  2. Paste an invalid JSON payload missing the required `Price` key:
     ```json
     [
       { "ItemName": "Broken Item", "CustomerName": "Null User" }
     ]
     ```
  3. Click **Run flow** -> **Done**.
  4. Inspect the execution run trace.
* **Expected Result:** The flow run fails at the `Parse JSON` step. Expand the card and confirm the error reads: `ValidationFailed. The schema validation failed.`

---

#### Test Case 4: HTML Table Output & Delivery
* **Description:** Verify that the HTML table converts successfully and is delivered to the Outlook mailbox.
* **Test Steps:**
  1. Inspect the successful run trace from Test Case 1.
  2. Go to your Outlook inbox.
  3. Locate the "High-Value Sales Audit Report" email.
* **Expected Result:** The email body displays a formatted HTML table containing rows:
  * Item B / Y
  * Item C / Z
