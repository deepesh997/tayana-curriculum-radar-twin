# Test Plan: Microsoft Power Automate Hands-On Course
## Topic 14: JSON

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Test Plan: Topic 14 - JSON |
| **Course** | Microsoft Power Automate Hands-on - Level 1 |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | August 21, 2026 |

---

### 2. Test Environment Requirements

Ensure the sandbox environment matches these criteria:
* **Target Directories:** OneDrive folder `/PowerAutomateWork/JSONLogs/` is created.
* **Workflows Status:** The flow `JSON_Payload_Sandbox` is turned **On**.

---

### 3. Test Cases & Verification Procedures

#### Test Case 1: Custom JSON Object Composition
* **Description:** Verify that the `ConstructCustomerJSON` Compose card compiles the JSON text as a valid JSON object.
* **Test Steps:**
  1. Open the Power Automate portal, go to Solutions -> `FlowFundamentalsSandbox` -> open `JSON_Payload_Sandbox`.
  2. Click **Test** -> select **Manually** -> click **Test** -> **Run flow**.
  3. Wait for execution to finish. Open the run trace.
  4. Expand the **ConstructCustomerJSON** card.
* **Expected Result:** The Inputs and Outputs bodies display the raw JSON text successfully.

---

#### Test Case 2: Parse JSON Schema Validation (Success Path)
* **Description:** Verify that the `ParseCustomerData` action successfully parses the properties defined in the schema.
* **Test Steps:**
  1. Inspect the successful run trace from Test Case 1.
  2. Expand the **ParseCustomerData** card.
* **Expected Result:** The status of the card is **Succeeded**. The output shows parsed keys: `ClientID` (`C_MARKET_99`), `Active` (`true`), and `Orders` (array of objects).

---

#### Test Case 3: Parse JSON Schema Validation (Failure Path)
* **Description:** Verify that modifying the data type of the input payload triggers a validation error.
* **Test Steps:**
  1. Open the flow in edit mode.
  2. In the `ConstructCustomerJSON` card, change `"Active": true` to `"Active": "Yes"` *(Note: "Yes" is a string, but the schema requires boolean)*.
  3. Save the flow and click **Test** -> select **Automatically** -> **With a recently used trigger** -> click **Test**.
  4. Wait for execution to finish. Open the run trace.
* **Expected Result:** The `ParseCustomerData` card fails. Expand the card and confirm the error reads: `The property 'Active' is of type 'string' but should be of type 'boolean'.`
  *Remember to restore the value back to `true` and save.*

---

#### Test Case 4: Array Index Parameter Extraction
* **Description:** Verify that the bracket index expression successfully retrieves the first item inside the nested Orders array.
* **Test Steps:**
  1. Open OneDrive and navigate to `/PowerAutomateWork/JSONLogs/`.
  2. Open the file `json_receipt.txt`.
  3. Verify the values.
* **Expected Result:** The file contents show:
  * Parsed Client ID: C_MARKET_99
  * Client Active State: true
  * First Order Item ID: IT_101
  * First Order Qty: 5
