# Implementation Plan: Microsoft Power Automate Hands-On Course
## Topic 14: JSON (Step-by-Step Guide)

This step-by-step guide walks you through building an automated workflow to master **JSON** data handling. You will construct a nested JSON payload using a Compose action, validate and parse its schema using a `Parse JSON` card, extract nested array properties via expressions, and log the variables.

---

### Step 1: Pre-Create the Folder Path in OneDrive

Create folders for JSON logs.

1. Open **OneDrive** via the App Launcher.
2. Navigate to: `My files > PowerAutomateWork`.
3. Create a new folder named `JSONLogs`.
4. Verify the folder path is `/PowerAutomateWork/JSONLogs`.

---

### Step 2: Initialize the JSON Sandbox Flow

Create a new flow inside your solution sandbox.

1. Navigate to the Power Automate Portal: `https://make.powerautomate.com/`.
2. Click **Solutions** -> open `FlowFundamentalsSandbox`.
3. Click **+ New** -> **Automation** -> **Cloud flow** -> **Instant**.
4. Configure parameters:
   * **Flow name:** `JSON_Payload_Sandbox`
   * **Trigger:** Select **Manually trigger a flow**.
   * Click **Create**.

---

### Step 3: Construct a Nested JSON Payload

Add a Compose card to manually write a custom JSON payload.

1. Click **+** -> **Add an action** below the trigger.
2. Search and select: **Compose - Data Operations**. Rename this action to: `ConstructCustomerJSON`.
3. Click the **Inputs** field. Paste the following JSON block exactly:
   ```json
   {
     "ClientID": "C_MARKET_99",
     "Active": true,
     "Orders": [
       { "ItemID": "IT_101", "Qty": 5 },
       { "ItemID": "IT_102", "Qty": 12 }
     ]
   }
   ```
   *Note: This text represents a nested JSON structure featuring an array of order objects inside a parent object.*

---

### Step 4: Add Parse JSON Action and Generate Schema

Add a Parse JSON card to validate the payload structure.

1. Click **Add an action** below the `ConstructCustomerJSON` card.
2. Search and select: **Parse JSON - Data Operations**. Rename this card to `ParseCustomerData`.
3. Configure parameters:
   * **Content:** Click the field -> select the **Outputs** token from the preceding `ConstructCustomerJSON` step.
   * **Schema:** We will generate the schema.
     1. Click the button **Use sample payload to generate schema** at the bottom of the card.
     2. In the popup dialog box, paste the exact same JSON block from Step 3:
        ```json
        {
          "ClientID": "C_MARKET_99",
          "Active": true,
          "Orders": [
            { "ItemID": "IT_101", "Qty": 5 },
            { "ItemID": "IT_102", "Qty": 12 }
          ]
        }
        ```
     3. Click **Done**.
     4. Confirm the schema is generated successfully (defining `ClientID` as type string, `Active` as type boolean, and `Orders` as an array of items).

---

### Step 5: Extract Nested Parameters and Log to OneDrive

Use bracket index expressions to pull values from the parsed JSON array.

1. Click **Add an action** below the `ParseCustomerData` card.
2. Search and select: **Create file - OneDrive for Business**. Set parameters:
   * **Folder Path:** Select `/PowerAutomateWork/JSONLogs`.
   * **File Name:** `json_receipt.txt` (overwrite is enabled).
   * **File Content:** Type:
     ```text
     Parsed Client ID: [Select Expression fx -> body('ParseCustomerData')?['ClientID']]
     Client Active State: [Select Expression fx -> body('ParseCustomerData')?['Active']]
     
     First Order Item ID: [Select Expression fx -> body('ParseCustomerData')?['Orders']?[0]?['ItemID']]
     First Order Qty: [Select Expression fx -> body('ParseCustomerData')?['Orders']?[0]?['Qty']]
     ```
     *Note:*
     * `body('ParseCustomerData')?['Orders']?[0]?['ItemID']` accesses the **first element** (index 0) inside the `Orders` array, then extracts the value of the `ItemID` key.
3. Click **Save** in the top-right toolbar. Return to the solution explorer.

---

### Step 6: Test and Verify JSON Processing

Perform runs to check parsing validation and index extractions.

1. **Trigger the Run:**
   * Open `JSON_Payload_Sandbox` -> click **Run** (or Test -> Manually).
   * Click **Run flow** -> **Done**.
2. **Review Run Trace:**
   * Open the successful run trace.
   * Expand the **ParseCustomerData** card.
   * Expand the **Create file** card. Under inputs, check the file content parameters.
3. **Verify File Output in OneDrive:**
   * Open OneDrive and open `/PowerAutomateWork/JSONLogs/json_receipt.txt`.
   * Confirm the extracted parameters match:
     ```text
     Parsed Client ID: C_MARKET_99
     Client Active State: true
     
     First Order Item ID: IT_101
     First Order Qty: 5
     ```
   * *This confirms your JSON payload compiled, parsed, and nested arrays were queried successfully using bracket syntax.*

---

### Step 5: Detailed Troubleshooting Reference

| Issue | Root Cause | Detailed Solution |
| :--- | :--- | :--- |
| **JSON syntax parsing error** | Incorrect brackets formatting. | Ensure all key-value entries are enclosed in double quotes and commas separate fields. |
