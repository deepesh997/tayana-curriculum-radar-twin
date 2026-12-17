# Implementation Plan: Microsoft Power Automate Hands-On Course
## Topic 9: Data Operations (Step-by-Step Guide)

This step-by-step guide walks you through mastering **Data Operations** in Power Automate. You will build a hands-on project to process raw JSON arrays in-memory without using loops:
1. Parsing raw JSON schemas.
2. Filtering items dynamically using `Filter Array`.
3. Reshaping properties using `Select`.
4. Converting arrays to HTML tables and sending reports via Outlook.

---

### Step 1: Initialize the Data Operations Flow

Create a new flow inside your solution sandbox.

1. Navigate to the Power Automate Portal: `https://make.powerautomate.com/`.
2. Click **Solutions** -> open `FlowFundamentalsSandbox`.
3. Click **+ New** -> **Automation** -> **Cloud flow** -> **Instant**.
4. Configure parameters:
   * **Flow name:** `Data_Operations_Sandbox`
   * **Trigger:** Select **Manually trigger a flow**.
   * Click **Create**.
5. Click the trigger card **Manually trigger a flow** on the canvas.
6. Click **+ Add an input** -> select **Text**.
   * Label: `RawSalesData`
   * *Note: The user will paste a raw JSON array of sales into this prompt during testing.*
7. Save the flow.

---

### Step 2: Implement Parse JSON (Schema Generation)

Add a card to validate and extract properties from the raw input payload.

1. Click **+** -> **Add an action** below the trigger.
2. Search and select: **Parse JSON - Data Operations** (built-in action).
3. Configure parameters:
   * **Content:** Click the field -> select the **RawSalesData** token from the trigger dynamic content.
   * **Schema:** We must define the JSON structure. Copy and paste the following schema block exactly into the Schema editor box:
     ```json
     {
       "type": "array",
       "items": {
         "type": "object",
         "properties": {
           "ItemName": { "type": "string" },
           "Price": { "type": "integer" },
           "CustomerName": { "type": "string" }
         },
         "required": ["ItemName", "Price", "CustomerName"]
       }
     }
     ```
   * *Tip:* If you do not have a schema, you can click **Use sample payload to generate schema** and paste a sample array to let the engine build it automatically.

---

### Step 3: Implement Filter Array (In-Memory Filtering)

Extract transactions where the price exceeds $100 without using loops.

1. Click **Add an action** below the *Parse JSON* card.
2. Search and select: **Filter array - Data Operations**.
3. Configure parameters:
   * **From:** Select the **Body** token (the array output) from the preceding *Parse JSON* step.
   * **Choose a value (Left):** Click the box, select the **Expression (fx)** tab, and write the item reference:
     `item()?['Price']`
     Click **Add**.
   * **Operator (Center):** Select **is greater than**.
   * **Choose a value (Right):** Type `100`.

---

### Step 4: Implement Select (Array Mapping)

Reshape the output array to contain only Product and Client keys.

1. Click **Add an action** below the *Filter array* card.
2. Search and select: **Select - Data Operations**.
3. Configure parameters:
   * **From:** Select the **Body** (filtered array) from the preceding *Filter array* outputs.
   * **Map (Key/Value Table):** Define custom keys. Enter details:
     * Left Column (**Enter Key**): Type `Product`
     * Right Column (**Enter Value**): Select **Expression (fx)** -> write: `item()?['ItemName']`. Click **Add**.
     * Left Column (**Enter Key**): Type `Client`
     * Right Column (**Enter Value**): Select **Expression (fx)** -> write: `item()?['CustomerName']`. Click **Add**.

---

### Step 5: Convert to HTML Table and Send Email

Generate an HTML report and send it to your inbox.

1. Click **Add an action** below the *Select* card.
2. Search and select: **Create HTML table - Data Operations**.
   * **From:** Select the **Output** array token from the preceding *Select* step.
3. Click **Add an action** below the HTML table card.
4. Search and select: **Send an email (V2) - Office 365 Outlook** (or **Outlook.com**). Set parameters:
   * **To:** Enter your own email address.
   * **Subject:** `High-Value Sales Audit Report`
   * **Body:** Click inside the editor. Select the **Output** token under the **Create HTML table** header in the dynamic content menu.
5. Click **Save** in the top-right toolbar. Return to the solution explorer.

---

### Step 6: Test and Verify Data Operations

Perform a manual test to check the in-memory processing.

1. **Trigger the Run:**
   * Open `Data_Operations_Sandbox` -> click **Run** (or Test -> Manually).
   * In the inputs panel, paste the following raw JSON array exactly into the **RawSalesData** text box:
     ```json
     [
       { "ItemName": "Mechanical Keyboard", "Price": 120, "CustomerName": "Alice" },
       { "ItemName": "Wireless Mouse", "Price": 45, "CustomerName": "Bob" },
       { "ItemName": "HD Monitor 27in", "Price": 250, "CustomerName": "Charlie" }
     ]
     ```
   * Click **Run flow** -> **Done**.
2. **Review Run Trace:**
   * Open the successful run trace.
   * Expand the **Filter array** card. Confirm it evaluated 3 inputs and returned 2 outputs (filtering out Bob's $45 mouse).
   * Expand the **Select** card. Confirm the keys were renamed from `ItemName` to `Product` and `CustomerName` to `Client`.
   * Expand the **Create HTML table** card. Inspect the output HTML string (e.g. `<table>...</table>`).
3. **Verify Email Output:**
   * Go to your Outlook inbox.
   * Confirm you received the "High-Value Sales Audit Report" email containing the formatted table:
     | Product | Client |
     | :--- | :--- |
     | Mechanical Keyboard | Alice |
     | HD Monitor 27in | Charlie |
   * *This confirms all data operations executed in-memory successfully in less than a second.*

---

### Step 7: Detailed Troubleshooting Reference

| Issue | Root Cause | Detailed Solution |
| :--- | :--- | :--- |
| **Parse JSON schema validation fails** | JSON schema mismatch. | Verify that the raw JSON structure matches the schema (e.g. passing null values when property is required). |
| **Filter Array returns empty result** | Incorrect syntax in criteria. | Ensure left-hand query references the correct object list and values match casing. |
