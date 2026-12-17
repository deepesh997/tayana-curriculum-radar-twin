> [!NOTE]
> **Working Solution & Workflow Reference**:
> This topic is fully implemented and tested in the Power Platform solution package **`Aish_1_0_0_2`**.
> * Solution Archive: [Aish_1_0_0_2.zip](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Power_Automate_Hands_on%20Level%202/Aish_1_0_0_2.zip)
> * Workflow JSON: [Solution/Workflows/ECommerceOrderProcessor*.json](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Power_Automate_Hands_on%20Level%202/Solution/Workflows)
> * Publisher Prefix: `crd6a_`

# Implementation Plan: Microsoft Power Automate Hands-On Course
## Level 2 - Topic 3: E-Commerce Order & Fulfillment Platform

This guide walks you through building an enterprise-grade E-Commerce Order & Fulfillment Platform. You will configure tables in Microsoft Dataverse and Dataverse, create an HTTP Webhook trigger, parse JSON order streams, execute stock level lookups, call external REST APIs to verify payment status, branch logical paths, process Dataverse transactions, log audit rows to Dataverse, and handle exceptions.

---

### Step 1: Pre-Create the Directories in OneDrive for Business

1.  Open your web browser, navigate to the Microsoft 365 Portal (`https://portal.office.com/`), and sign in with your developer account credentials.
2.  Navigate to **OneDrive** via the App Launcher icon.
3.  Go to: **My files > PowerAutomateWork**.
4.  Inside `PowerAutomateWork`, create a new folder structure: `Orders` -> `SyncLogs`.
5.  Confirm your target relative path directory is `/PowerAutomateWork/Orders/SyncLogs`.

---

### Step 2: Provision Dataverse Inventory & Fulfillment Tables

Create the Dataverse tables to manage warehouse inventory counts and track order fulfillments.

1.  Navigate to the Power Apps Maker Portal: `https://make.powerapps.com/`.
2.  Click **Tables** in the sidebar -> click **+ New table** -> select **New table**.
3.  **Table 1: Product Inventory (`crd6a_productinventory`):**
    *   **Display name:** `ProductInventory`
    *   **Schema name:** `crd6a_productinventory`
    *   Click **Save**.
    *   Add custom columns:

| Column Display Name | Schema / Logical Name | Data Type | Notes |
| :--- | :--- | :--- | :--- |
| **ProductID** | `crd6a_productid` | Single Line of Text | Product SKU / ID |
| **ProductName** | `crd6a_productname` | Single Line of Text | Product title |
| **StockQuantity** | `crd6a_stockquantity` | Whole Number | Available stock count |
| **UnitPrice** | `crd6a_unitprice` | Currency / Decimal | Unit selling price |

    *   Click **Save Table**.

4.  **Table 2: Fulfillments (`crd6a_fulfillments`):**
    *   Click **+ New table** -> select **New table**.
    *   **Display name:** `Fulfillments`
    *   **Schema name:** `crd6a_fulfillments`
    *   Click **Save**.
    *   Add custom columns:

| Column Display Name | Schema / Logical Name | Data Type | Notes |
| :--- | :--- | :--- | :--- |
| **FulfillmentID** | `crd6a_fulfillmentid` | Single Line of Text | Fulfillment record ID |
| **OrderID** | `crd6a_orderid` | Single Line of Text | Associated order number |
| **ProductID** | `crd6a_productid` | Single Line of Text | Product identifier |
| **Quantity** | `crd6a_quantity` | Whole Number | Units fulfilled |
| **ShippingStatus** | `crd6a_shippingstatus` | Choice | `Pending`, `Shipped`, `Delivered`, `Cancelled` |
| **ProcessedDate** | `crd6a_processeddate` | Date and Time | Processing timestamp |

    *   Click **Save Table**.

5.  **Seed Product Inventory:**
    *   In the table view for `ProductInventory`, add initial inventory rows:

| ProductID | ProductName | StockQuantity | UnitPrice |
| :--- | :--- | :--- | :--- |
| `PROD-101` | Ergonomic Office Chair | 50 | $199.99 |
| `PROD-102` | Wireless Mechanical Keyboard | 120 | $89.99 |
| `PROD-103` | Ultra HD 27-inch Monitor | 30 | $349.99 |

---

### Step 3: Provision the Dataverse Audit Entity

Set up the Dataverse table to track transactions.

1.  Navigate to the Power Apps Maker Portal: `https://make.powerapps.com/`.
2.  Click **Tables** in the left sidebar -> click **+ New table** -> select **New table**.
3.  Configure parameters:
    *   **Display name:** `OrderAudit`
    *   **Schema name:** `crd6a_orderaudit`
4.  Click **Save**.
5.  Add the custom columns below:
    *   **CustomerID Column:** Click **+ New column** -> Name: `CustomerEmail` -> Type: **Single line of text** -> click **Save**.
    *   **Total Column:** Click **+ New column** -> Name: `Total` -> Type: **Currency** -> click **Save**.
    *   **FulfillmentStatus Column:** Click **+ New column** -> Name: `FulfillmentStatus` -> Type: **Choice**.
        *   Create choices: `Success`, `OutOfStock`, `PaymentFailed`, `SystemError`.
        *   Default value: `Success`.
        *   Click **Save**.
6.  Click **Save Table** in the bottom-right corner.

---

### Step 4: Initialize Flow and HTTP Request Webhook Trigger

1.  Navigate to the Power Automate Portal: `https://make.powerautomate.com/`.
2.  Click **Solutions** in the sidebar -> open your custom developer Solution.
3.  Click **+ New** -> select **Automation** -> **Cloud flow** -> choose **Instant**.
4.  Configure flow parameters:
    *   **Flow name:** `ECommerceOrderProcessor`
    *   **Trigger:** Search and select **When an HTTP request is received - Request**.
5.  Click **Create**.
6.  Rename the trigger card to: `ReceiveOrderWebhook`.
7.  **Request Body JSON Schema:** Paste the schema below:
    ```json
    {
        "type": "object",
        "properties": {
            "OrderID": { "type": "string" },
            "ProductID": { "type": "string" },
            "Quantity": { "type": "integer" },
            "CustomerEmail": { "type": "string" },
            "TotalPrice": { "type": "number" }
        },
        "required": ["OrderID", "ProductID", "Quantity", "CustomerEmail", "TotalPrice"]
    }
    ```
8.  Click **Save** to generate the unique HTTP POST URL parameter.

---

### Step 5: Configure JSON Parsing

1.  Click **+ New step** -> search for and select **Parse JSON - Data Operations**.
2.  Rename the action card to: `ParseOrderJSON`.
3.  **Content:** Click the dynamic content input -> select **Body** from the `ReceiveOrderWebhook` trigger.
4.  **Schema:** Click **Use sample payload to generate schema** -> paste the JSON below and click **Done**:
    ```json
    {
        "OrderID": "ORD-90210",
        "ProductID": "PROD-102",
        "Quantity": 5,
        "CustomerEmail": "buyer@example.com",
        "TotalPrice": 747.50
    }
    ```

---

### Step 6: Query Warehouse Stock in Microsoft Dataverse

1.  Click **+ New step** -> search for and select **List rows - Microsoft Dataverse**.
2.  Rename the action card to: `QueryInventoryStock`.
3.  Specify Server, Database, and Table as `crd6a_productinventory`.
4.  Expand **Advanced options**.
5.  **Filter Query:** Type the OData query expression below:
    ```text
    ProductID eq '@{body('ParseOrderJSON')?['ProductID']}'
    ```

---

### Step 7: Evaluate Inventory Capacity

1.  Click **+ New step** -> search for and select **Condition - Control**.
2.  Rename the card to: `EvaluateInventoryStatus`.
3.  **Left Value (Expression):** Type the expression below to extract the stock amount:
    ```text
    first(outputs('QueryInventoryStock')?['body/value'])?['StockQuantity']
    ```
4.  **Operator:** Select **is greater than or equal to**.
5.  **Right Value:** Click input -> select **Quantity** dynamic content token from `ParseOrderJSON`.

#### Branch 7.1: [If No (Out of Stock Path)]
1.  Inside the **If no** container, click **Add an action** -> select **Add a new row - Microsoft Dataverse**. Rename to: `RegisterOutOfStockAudit`.
    *   **Table name:** Select `OrderAudits` (`crd6a_orderaudit`).
    *   **OrderID:** Map to `OrderID` dynamic token from `ParseOrderJSON`.
    *   **CustomerEmail:** Map to `CustomerEmail` dynamic token from `ParseOrderJSON`.
    *   **Total:** Map to `TotalPrice` dynamic token from `ParseOrderJSON`.
    *   **FulfillmentStatus:** Select **OutOfStock**.
2.  Click **Add an action** -> select **Send an email (V2) - Office 365 Outlook**. Rename to: `SendOutOfStockEmail`.
    *   **To:** Map to `CustomerEmail` dynamic token from `ParseOrderJSON`.
    *   **Subject:** Type: `Inventory Shortage Notice - Order @{body('ParseOrderJSON')?['OrderID']}`.
    *   **Body:** Type: `We apologize. The item ID @{body('ParseOrderJSON')?['ProductID']} is out of stock. We have cancelled this transaction.`

#### Branch 7.2: [If Yes (In Stock Path)]
Inside the **If yes** container, click **Add an action** -> select **HTTP - HTTP**. Rename to: `ValidateCustomerPayment`.
*   **Method:** Select **GET**.
*   **URI:** Type: `https://jsonplaceholder.typicode.com/posts/@{body('ParseOrderJSON')?['OrderID']}`. (Simulates payment lookup endpoint).

Below the `ValidateCustomerPayment` HTTP card, click **Add an action** -> select **Condition - Control**. Rename to: `EvaluatePaymentResponse`.
*   **Left Value:** Click dynamic expression box -> type: `outputs('ValidateCustomerPayment')?['statusCode']`.
*   **Operator:** Select **is equal to**.
*   **Right Value:** Type `200`.

##### Sub-Branch 7.2.1: [If No (Payment Failed Path)]
1.  Inside **If no** of payment condition, click **Add an action** -> select **Add a new row - Microsoft Dataverse**. Rename to: `RegisterPaymentFailedAudit`.
    *   Set Table to `OrderAudits`. Map OrderID, CustomerEmail, TotalPrice. Set FulfillmentStatus to **PaymentFailed**.
2.  Click **Add an action** -> select **Send an email (V2) - Office 365 Outlook**. Rename to: `SendPaymentFailedEmail`.
    *   **To:** `CustomerEmail`.
    *   **Subject:** `Payment Transaction Failed - Order @{body('ParseOrderJSON')?['OrderID']}`.
    *   **Body:** `Your payment transaction check failed. We cannot release this order.`

##### Sub-Branch 7.2.2: [If Yes (Success Path)]
1.  Inside **If yes** of payment condition, click **Add an action** -> select **Add a new row - Microsoft Dataverse**. Rename to: `CreateFulfillmentEntry`.
    *   Select Server, Database, Table `Tbl_Fulfillments`.
    *   **FulfillmentID:** Expression: `concat('FUL-', guid())`.
    *   **OrderID:** `OrderID` dynamic token.
    *   **ProductID:** `ProductID` dynamic token.
    *   **Quantity:** `Quantity` dynamic token.
    *   **ShippingStatus:** Type `AwaitingShipment`.
2.  Click **Add an action** -> select **Update a row - Microsoft Dataverse**. Rename to: `DeductInventoryStock`.
    *   Select Server, Database, Table `crd6a_productinventory`.
    *   **Row ID:**
        > **Critical Rule:** In Dataverse, Row ID must be the record primary GUID, NOT the string ProductID:
        Expression: `first(outputs('QueryInventoryStock')?['body/value'])?['crd6a_productinventoryid']`
        *(or select the ProductInventory unique identifier from `QueryInventoryStock` dynamic content)*.
    *   **StockQuantity (Expression):** Subtract stock in-memory:
        ```text
        sub(first(outputs('QueryInventoryStock')?['body/value'])?['StockQuantity'], body('ParseOrderJSON')?['Quantity'])
        ```
3.  Click **Add an action** -> select **Add a new row - Microsoft Dataverse**. Rename to: `RegisterSuccessAudit`.
    *   Set Table `OrderAudits`. Map OrderID, CustomerEmail, TotalPrice. Set FulfillmentStatus to **Success**.
4.  Click **Add an action** -> select **Send an email (V2) - Office 365 Outlook**. Rename to: `SendConfirmationEmail`.
    *   **To:** `CustomerEmail`.
    *   **Subject:** `Order Confirmed & Shipping - @{body('ParseOrderJSON')?['OrderID']}`.
    *   **Body:** `Thank you for your purchase. Your tracking ID is @{outputs('CreateFulfillmentEntry')?['body/FulfillmentID']}.`

---

### Step 8: Configure Try-Catch Exception Scope Logging

1.  At the very bottom of the designer, below the outer `EvaluateInventoryStatus` condition block, click **+ New step** -> select **Scope - Control**. Rename to: `Catch_Exception_Scope`.
2.  Inside `Catch_Exception_Scope`, add action: **Append to text file - OneDrive for Business**. Rename to: `LogPipelineException`.
    *   **File Path:** Specify `/PowerAutomateWork/Orders/SyncLogs/order_failures.txt`.
    *   **File Content:** Copy-paste the expression below:
        ```text
        concat('Pipeline Crash - OrderID: ', body('ParseOrderJSON')?['OrderID'], ' - Error Timestamp: ', utcNow(), ' - Action Run Exception Details logged.', decodeUriComponent('%0A'))
        ```
3.  Add action: **Add a new row - Microsoft Dataverse**. Rename to: `RegisterSystemErrorAudit`.
    *   Set Table `OrderAudits`. Map OrderID, CustomerEmail, TotalPrice. Set FulfillmentStatus to **SystemError**.
4.  **Configure Run After:**
    *   Click the three dots (`...`) on `Catch_Exception_Scope` header -> select **Configure run after**.
    *   Select: **has failed**, **is skipped**, and **has timed out** on the preceding `EvaluateInventoryStatus` condition block.
    *   Uncheck **is successful** -> click **Done**.

---

### Step 9: Test and Verify the Workflow

1.  Click **Save** in the top-right corner.
2.  Click **Test** -> select **Manually** -> click **Test**.
3.  Use an API client (like Postman or curl) to POST an order payload to the HTTP Post URL generated in trigger `ReceiveOrderWebhook`:
    ```bash
    curl -X POST -H "Content-Type: application/json" -d '{"OrderID":"ORD-90210","ProductID":"PROD-102","Quantity":5,"CustomerEmail":"buyer@example.com","TotalPrice":747.50}' "YOUR_HTTP_POST_URL"
    ```
4.  Confirm the flow triggers successfully. Verify the **If yes** branches execute, Dataverse records write to `Tbl_Fulfillments`, stock level drops from `12` to `7` in `crd6a_productinventory`, and Outlook confirmation is delivered.
5.  **Verify Inventory Shortage:** Trigger the flow again with a quantity of `10` for `PROD-102` (which now has only 7 items left). Verify that the flow executes the `OutOfStock` branch.

---

### Step 10: Detailed Troubleshooting Reference

| Issue | Root Cause | Detailed Solution |
| :--- | :--- | :--- |
| **HTTP Webhook fails: 400 Bad Request** | Missing fields in the post payload. | Verify that the JSON keys matches exactly: `OrderID`, `ProductID`, `Quantity`, `CustomerEmail`, `TotalPrice`. |
| **Dataverse Deduction fails: Column constraint** | stock quantity deduction calculation resulted in a negative number, but table requires non-negative value. | Implement a logical check (Condition card) in your flow beforehand to check that stock value is greater than or equal to request quantity. |
| **Dataverse fails: ResourceNotFound** | Connection references to Dataverse entities are pointing to a sandbox environment that does not contain table `crd6a_orderaudit`. | Export the solution as a managed file and import it, configuring the new environment connection configurations manually. |

*For more assistance, review [Microsoft Learn: Power Automate Troubleshooting](https://learn.microsoft.com/en-us/power-automate/fix-flow-failures).*



---

### 🧮 Complete Power Automate WDL Formula Expressions Reference Guide

Every action, condition, and Dataverse mapping in **Topic 3: E-Commerce Order & Fulfillment Platform** utilizes Power Automate Workflow Definition Language (WDL) expressions. Use this reference table to configure the **Expression Editor (`fx`)** in Power Automate:

| Action & Card Name | Target Parameter / Column | Exact Formula Expression (WDL) | Technical Purpose & Function Breakdown |
| :--- | :--- | :--- | :--- |
| **QueryInventoryStock (Dataverse)** | `Filter rows ($filter)` | `crd6a_productid eq '@{body('ParseOrderJSON')?['ProductID']}'` | OData filter query finding matching product inventory record by SKU/ProductID. |
| **EvaluateInventoryStatus (Condition)** | `Condition Expression` | `greaterOrEquals(first(outputs('QueryInventoryStock')?['body/value'])?['crd6a_stockquantity'], body('ParseOrderJSON')?['Quantity'])` | Validates that current warehouse inventory stock is greater than or equal to requested order quantity. |
| **DeductStock (Dataverse Update row)** | `crd6a_stockquantity` | `sub(first(outputs('QueryInventoryStock')?['body/value'])?['crd6a_stockquantity'], body('ParseOrderJSON')?['Quantity'])` | Atomically decrements stock count by subtracting ordered quantity from current inventory. |
| **RegisterFulfillment (Dataverse Insert row)** | `crd6a_fulfillmentid` | `concat('FUL-', substring(guid(), 0, 8))` | Generates unique tracking fulfillment identifier using substring(guid(), 0, 8). |
| **RegisterFulfillment (Dataverse Insert row)** | `crd6a_processeddate` | `utcNow()` | Generates current UTC timestamp for shipping fulfillment processing date. |

#### 💡 How to Enter Expressions in Power Automate Maker Portal
1. Click on the action input field or parameter where the expression is required.
2. In the dynamic content popup menu that appears on the right side, switch from **Dynamic content** to the **Expression** tab (`fx`).
3. Type or paste the exact formula string shown in the table above **WITHOUT** typing an `@` sign at the beginning (Power Automate automatically handles the `@` prefix).
4. Click **OK** or **Add** to insert the pink expression token into the input parameter.
5. For text fields combining plain text and expressions (e.g. email bodies or subject lines), type your text directly in the box and insert dynamic tokens inline using the syntax `@Ellipsis`.

#### ⚠️ Critical Expression Gotchas & Rules
* **OData Filter String Literals:** In Dataverse `$filter` expressions, string comparisons **must be enclosed in single quotes** (e.g. `crd6a_category eq '@Ellipsis'`). Numeric comparisons (such as status codes or integer counts) must **never** be quoted (e.g. `crd6a_ticketstatus eq 878550000`).
* **Lowercased Schema Names:** Always use the lowercase schema name (e.g. `crd6a_category`), never user-facing display names (`Category`).
* **Safe Navigation Operator (`?`):** Always include `?` before indexing JSON keys (e.g. `body('ParseJSON')?['Field']`) to prevent flow crashes when an optional property is null.
* **Timestamp Comparisons:** For date calculations, convert date strings to integer ticks using `ticks(timestamp_string)`. One tick equals 100 nanoseconds (10,000,000 ticks = 1 second; 36,000,000,000 ticks = 1 hour).
