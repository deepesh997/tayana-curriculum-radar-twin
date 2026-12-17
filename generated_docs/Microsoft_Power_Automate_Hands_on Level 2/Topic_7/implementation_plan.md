> [!NOTE]
> **Working Solution & Workflow Reference**:
> This topic is fully implemented and tested in the Power Platform solution package **`Aish_1_0_0_2`**.
> * Solution Archive: [Aish_1_0_0_2.zip](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Power_Automate_Hands_on%20Level%202/Aish_1_0_0_2.zip)
> * Workflow JSON: [Solution/Workflows/LogisticsTrackingPipeline*.json](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Power_Automate_Hands_on%20Level%202/Solution/Workflows)
> * Publisher Prefix: `crd6a_`

# Implementation Plan: Microsoft Power Automate Hands-On Course
## Level 2 - Topic 7: Real-Time Logistics Shipment Tracking Platform

This guide walks you through building an automated Logistics Shipment Tracking Platform. You will execute database script installations, configure Dataverse audit columns, create an event-driven flow triggered by carrier status webhooks, parse JSON updates, execute date-time comparison calculations in-memory, branch shipment status updates, and configure MS Teams and Outlook alert exception rollbacks.

---

### Step 1: Pre-Create the Directories in OneDrive for Business

1.  Open your browser and navigate to the M365 Portal: `https://portal.office.com/` and sign in.
2.  Navigate to **OneDrive** via the App Launcher.
3.  Go to: **My files > PowerAutomateWork**.
4.  Inside `PowerAutomateWork`, create a new folder structure: `Logistics` -> `SyncLogs`.
5.  Confirm the target relative directory path is `/PowerAutomateWork/Logistics/SyncLogs`.

---

### Step 2: Provision Dataverse Logistics Shipment Table & Seed Active Shipments

Create the Dataverse table to track carrier shipments, delivery timelines, and transit checkpoints.

1.  Navigate to the Power Apps Maker Portal: `https://make.powerapps.com/`.
2.  Click **Tables** in the sidebar -> click **+ New table** -> select **New table**.
3.  Configure table parameters:
    *   **Display name:** `LogisticsShipment`
    *   **Schema name:** `crd6a_logisticsshipment`
    *   Click **Save**.
4.  Add custom columns:

| Column Display Name | Schema / Logical Name | Data Type | Notes |
| :--- | :--- | :--- | :--- |
| **ShipmentID** | `crd6a_shipmentid` | Single Line of Text | Shipment tracking number |
| **OrderID** | `crd6a_orderid` | Single Line of Text | Customer order reference |
| **CarrierName** | `crd6a_carriername` | Single Line of Text | Carrier (e.g. FedEx, DHL, UPS) |
| **EstimatedDeliveryDate** | `crd6a_estimateddeliverydate` | Date and Time | Target delivery date |
| **CurrentStatus** | `crd6a_currentstatus` | Choice | `In Transit`, `Delayed`, `Out for Delivery`, `Delivered` |
| **TrackingLocation** | `crd6a_trackinglocation` | Single Line of Text | Last reported transit checkpoint |
| **CustomerEmail** | `crd6a_customeremail` | Single Line of Text | Recipient customer email |
| **LastChecked** | `crd6a_lastchecked` | Date and Time | Checkpoint timestamp |

5.  Click **Save Table**.
6.  **Seed Active Shipments:**
    *   Add two active test shipments to `LogisticsShipment`:

| ShipmentID | OrderID | CarrierName | EstimatedDeliveryDate | CurrentStatus | TrackingLocation | CustomerEmail |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `SHIP-901` | ORD-4011 | FedEx Express | `2026-09-01 14:00:00` | In Transit | Chicago Hub | client1@logistics.com |
| `SHIP-902` | ORD-4022 | DHL Global | `2026-09-02 18:00:00` | In Transit | Dallas Terminal | client2@freight.com |

---

### Step 3: Provision the Dataverse Audit Entity

Set up the Dataverse compliance audit ledger.

1.  Navigate to the Power Apps Maker Portal: `https://make.powerapps.com/`.
2.  Click **Tables** in the left sidebar -> click **+ New table** -> select **New table**.
3.  Configure table parameters:
    *   **Display name:** `ShipmentExceptionAudit`
    *   **Schema name:** `crd6a_shipmentexceptionaudit`
4.  Click **Save**.
5.  Add the custom columns below:
    *   **ShipmentID Column:** Click **+ New column** -> Name: `ShipmentID` -> Type: **Single line of text** -> click **Save**.
    *   **DelayDurationHours Column:** Click **+ New column** -> Name: `DelayDurationHours` -> Type: **Whole number** -> click **Save**.
    *   **ExceptionStatus Column:** Click **+ New column** -> Name: `ExceptionStatus` -> Type: **Choice**.
        *   Create choices: `Normal`, `Delayed`, `Escalated`, `Error`.
        *   Default value: `Normal`.
        *   Click **Save**.
6.  Click **Save Table** in the bottom-right corner.

---

### Step 4: Initialize Flow and HTTP Request Webhook Trigger

1.  Navigate to the Power Automate Portal: `https://make.powerautomate.com/`.
2.  Click **Solutions** in the sidebar -> open your Solution.
3.  Click **+ New** -> select **Automation** -> **Cloud flow** -> choose **Instant**.
4.  Configure flow parameters:
    *   **Flow name:** `LogisticsTrackingPipeline`
    *   **Trigger:** Search and select **When an HTTP request is received - Request**.
5.  Click **Create**.
6.  Rename the trigger card to: `ReceiveCarrierWebhook`.
7.  **Request Body JSON Schema:** Paste the schema below:
    ```json
    {
        "type": "object",
        "properties": {
            "ShipmentID": { "type": "string" },
            "Carrier": { "type": "string" },
            "CurrentLocation": { "type": "string" },
            "EventTimestamp": { "type": "string" }
        },
        "required": ["ShipmentID", "Carrier", "CurrentLocation", "EventTimestamp"]
    }
    ```
8.  Click **Save** to generate the unique HTTP POST URL.

---

### Step 5: Configure JSON Parsing & Dataverse Shipment Lookup

1.  Click **+ New step** -> search for and select **Parse JSON - Data Operations**. Rename card to: `ParseCarrierJSON`.
    *   **Content:** Select **Body** dynamic content from `ReceiveCarrierWebhook`.
    *   **Schema:** Click **Use sample payload to generate schema** -> paste the JSON below and click **Done**:
        ```json
        {
            "ShipmentID": "SHIP-901",
            "Carrier": "FedEx",
            "CurrentLocation": "MemphisHub",
            "EventTimestamp": "2026-08-22T19:00:00Z"
        }
        ```
2.  Click **+ New step** -> search for and select **List rows - Microsoft Dataverse**. Rename card to: `QueryDataverseShipment`.
    *   Select Server, Database, Table `crd6a_logisticsshipment`.
    *   Expand **Advanced options**.
    *   **Filter Query:** Type: `ShipmentID eq '@{body('ParseCarrierJSON')?['ShipmentID']}'`.
3.  Click **+ New step** -> search for and select **Compose - Data Operations**. Rename card to: `GetShipmentRow`.
    *   **Inputs:** Expression: `first(outputs('QueryDataverseShipment')?['body/value'])`.

---

### Step 6: Configure In-Memory Date Difference Calculations

To evaluate delay hours, convert both date strings into ticks (nanosecond intervals), subtract, and divide by 10,000,000 (seconds conversion) and 3600 (hours conversion).

1.  Click **+ New step** -> search for and select **Compose - Data Operations**. Rename card to: `CalculateDelayDifference`.
2.  **Inputs:** Dynamic expression box -> type the calculation formula below:
    ```text
    div(div(sub(ticks(body('ParseCarrierJSON')?['EventTimestamp']), ticks(outputs('GetShipmentRow')?['EstimatedDeliveryDate'])), 10000000), 3600)
    ```
3.  Click **+ New step** -> search for and select **Condition - Control**. Rename card to: `CheckDelayOccurrence`.
4.  **Condition:**
    *   **Left Value:** **Outputs** of `CalculateDelayDifference`.
    *   **Operator:** Select **is greater than**.
    *   **Right Value:** Type `0`.

#### Branch 6.1: [If No (On-Time / Early Path)]
Inside the **If no** container:
1.  Add action: **Update a row - Microsoft Dataverse**. Rename to: `UpdateShipmentStatusOnTime`.
    *   Select table `crd6a_logisticsshipment`.
    *   **Row ID:**
        > **Critical Rule:** Row ID must be the record primary GUID:
        `outputs('GetShipmentRow')?['crd6a_logisticsshipmentid']` (or select LogisticsShipment unique identifier from `GetShipmentRow`).
    *   **CurrentStatus:** Type `OnTime`.
    *   **TrackingLocation:** Map to `CurrentLocation` dynamic token from `ParseCarrierJSON`.
2.  Add action: **Add a new row - Microsoft Dataverse**. Rename to: `RegisterNormalShipmentAudit`.
    *   Select Table `ShipmentExceptionAudits`. Map ShipmentID, set DelayDurationHours to `0`, and set ExceptionStatus to **Normal**.
3.  Add action: **Send an email (V2) - Office 365 Outlook**. Rename to: `SendOnTimeStatusEmail`.
    *   **To:** `CustomerEmail` dynamic token from `GetShipmentRow`.
    *   **Subject:** `Shipment Update - Order @{outputs('GetShipmentRow')?['OrderID']}`.
    *   **Body:** `Your shipment has arrived at @{body('ParseCarrierJSON')?['CurrentLocation']}. Status: On Time.`

#### Branch 6.2: [If Yes (Delayed Path)]
Inside the **If yes** container:
1.  Add action: **Update a row - Microsoft Dataverse**. Rename to: `UpdateShipmentStatusDelayed`.
    *   Select table `crd6a_logisticsshipment`.
    *   **Row ID:** `outputs('GetShipmentRow')?['crd6a_logisticsshipmentid']`.
    *   Set `CurrentStatus` to `Delayed` and `TrackingLocation` to `CurrentLocation`.
2.  Add action: **Add a new row - Microsoft Dataverse**. Rename to: `RegisterExceptionAudit`.
    *   Select Table `ShipmentExceptionAudits`. Map ShipmentID. Set DelayDurationHours to **Outputs** of `CalculateDelayDifference`. Set ExceptionStatus to **Delayed**.
3.  Add action: **Send an email (V2) - Office 365 Outlook**. Rename to: `SendDelayAlertEmail`.
    *   **To:** `CustomerEmail` from `GetShipmentRow`.
    *   **Subject:** `Delay Notification - Order @{outputs('GetShipmentRow')?['OrderID']}`.
    *   **Body:** `Your package has experienced a delay of @{outputs('CalculateDelayDifference')} hours at location @{body('ParseCarrierJSON')?['CurrentLocation']}.`
4.  Add action: **Condition - Control**. Rename to: `CheckCriticalException`.
    *   **Left Value:** **Outputs** of `CalculateDelayDifference`.
    *   **Operator:** Select **is greater than or equal to**.
    *   **Right Value:** Type `24`.

##### Sub-Branch 6.2.1: [If Yes (Critical Delay >24 Hours Escalation)]
Inside **If yes** of critical delay condition check:
1.  Add action: **Update a row - Microsoft Dataverse**. Rename to: `EscalateCriticalShipment`.
    *   Select table `crd6a_logisticsshipment`.
    *   **Row ID:** `outputs('GetShipmentRow')?['crd6a_logisticsshipmentid']`.
    *   Set `CurrentStatus` to `Escalated`.
2.  Add action: **Add a new row - Microsoft Dataverse**. Rename to: `RegisterCriticalAudit`.
    *   Select Table `ShipmentExceptionAudits`. Map ShipmentID, DelayDurationHours, and set ExceptionStatus to **Escalated**.
3.  Add action: **Post message in a chat or channel - Microsoft Teams**. Rename to: `PostEscalationToLogisticsTeams`.
    *   **Post as:** Select **Flow bot**. **Post in:** Select **Channel**. Specify Team and Channel ID.
    *   **Message:** Type: `LOGISTICS ESCALATION: Shipment @{body('ParseCarrierJSON')?['ShipmentID']} is delayed @{outputs('CalculateDelayDifference')} hours. Location: @{body('ParseCarrierJSON')?['CurrentLocation']}.`

---

### Step 7: Configure Try-Catch Exception Scope

1.  **Below the outer `CheckDelayOccurrence` block**, click **+ New step** -> select **Scope - Control**. Rename to: `Catch_Exception_Scope`.
2.  Inside `Catch_Exception_Scope`, add action: **Append to text file - OneDrive for Business**. Rename to: `LogPipelineException`.
    *   **File Path:** Specify `/PowerAutomateWork/Logistics/SyncLogs/transit_failures.txt`.
    *   **File Content:** Expression:
        `concat('Transit Log Error - Shipment: ', body('ParseCarrierJSON')?['ShipmentID'], ' - Timestamp: ', utcNow(), decodeUriComponent('%0A'))`
3.  **Configure Run After (Critical Configuration):**
    *   Click the three dots (`...`) on `Catch_Exception_Scope` -> select **Configure run after**.
    *   ❌ **UNCHECK "is successful"** *(Ensures exception logger does not run on normal executions)*.
    *   ✅ **CHECK "has failed"**
    *   ✅ **CHECK "is skipped"**
    *   ✅ **CHECK "has timed out"**
    *   Click **Done**.

---

### Step 8: Test and Verify the Workflow

1.  Click **Save** in the top-right corner.
2.  Click **Test** -> select **Manually** -> click **Test**.
3.  **Test Case 1 (On-Time):** Post a payload matching SHIP-901 where event timestamp is earlier than estimated delivery date:
    ```bash
    curl -X POST -H "Content-Type: application/json" -d '{"ShipmentID":"SHIP-901","Carrier":"FedEx","CurrentLocation":"ChicagoHub","EventTimestamp":"2026-08-22T19:00:00Z"}' "YOUR_HTTP_POST_URL"
    ```
    *   Verify that `CalculateDelayDifference` returns a negative number (e.g. -65 hours), the flow routes to `If no`, updates Dataverse to `OnTime` and sends the status email.
4.  **Test Case 2 (Critical Delay):** Post a payload matching SHIP-902 (estimated delivery date was `2026-08-20T12:00:00Z`) with a current timestamp:
    ```bash
    curl -X POST -H "Content-Type: application/json" -d '{"ShipmentID":"SHIP-902","Carrier":"DHL","CurrentLocation":"BerlinHub","EventTimestamp":"2026-08-22T19:00:00Z"}' "YOUR_HTTP_POST_URL"
    ```
    *   Verify that `CalculateDelayDifference` computes a delay of `55` hours.
    *   Verify that the flow executes the delay condition, identifies it is >= 24 hours, updates status to `Escalated`, and posts the warning card to Teams.

---

### Step 9: Detailed Troubleshooting Reference

| Issue | Root Cause | Detailed Solution |
| :--- | :--- | :--- |
| **Delay Calculation returns incorrect float hours** | Integer division truncates the remainder or uses the incorrect nanosecond factor. | Double check that `ticks()` math divides by `10000000` (converts to seconds) and then by `3600` (converts to hours) inside expression: `div(div(sub(ticks(val1), ticks(val2)), 10000000), 3600)`. |
| **Get rows fails: Column naming mismatch** | The Dataverse filter query is checking for `ShipmentID` but database column has a different header. | Confirm database column spelling: run `sp_help crd6a_logisticsshipment` in Microsoft Dataverse and verify columns match filter query spelling exactly. |

*For more assistance, review [Microsoft Learn: Power Automate Troubleshooting](https://learn.microsoft.com/en-us/power-automate/fix-flow-failures).*



---

### 🧮 Complete Power Automate WDL Formula Expressions Reference Guide

Every action, condition, and Dataverse mapping in **Topic 7: Real-Time Logistics Shipment Tracking Platform** utilizes Power Automate Workflow Definition Language (WDL) expressions. Use this reference table to configure the **Expression Editor (`fx`)** in Power Automate:

| Action & Card Name | Target Parameter / Column | Exact Formula Expression (WDL) | Technical Purpose & Function Breakdown |
| :--- | :--- | :--- | :--- |
| **QueryDataverseShipment (Dataverse)** | `Filter rows ($filter)` | `crd6a_shipmentid eq '@{body('ParseCarrierJSON')?['ShipmentID']}'` | OData filter locating master shipment record by carrier tracking identifier. |
| **CalculateDelayDifference (Compose)** | `Inputs` | `div(div(sub(ticks(body('ParseCarrierJSON')?['EventTimestamp']), ticks(outputs('GetShipmentRow')?['crd6a_estimateddeliverydate'])), 10000000), 3600)` | Calculates delivery variance in hours using ticks() difference divided by 10,000,000 (seconds) and 3600 (hours). |
| **CheckDelayOccurrence (Condition)** | `Condition Expression` | `greater(outputs('CalculateDelayDifference'), 0)` | Evaluates if delay difference in hours is greater than zero, confirming a transit delay. |
| **UpdateShipmentStatusDelayed (Dataverse)** | `crd6a_delaydurationhours` | `outputs('CalculateDelayDifference')` | Writes calculated delay duration in hours to the shipment exception record. |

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
