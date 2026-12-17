# Implementation Plan: N8N Hands-On Intermediate Assessment
## Topic 10: Operational Data Management with Google Sheets

### 🗺️ Document Navigation
[Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_10/concept_guide.md) | [Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_10/requirement_document.md) | **Step-by-Step Implementation Plan** | [Test Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_10/test_plan.md)

---

### 1. Objective
Build an operational inventory and order tracking workflow in n8n. The pipeline receives order submissions, reads current stock from a mock Google Sheets inventory table, validates stock availability, deducts purchased quantities, appends new rows to an orders ledger, detects when inventory breaches low-stock reorder thresholds, and triggers vendor procurement alerts.

---

### 2. Canvas Architecture Overview

```mermaid
graph TD
    A["Node 1: Manual_Trigger<br/>(Initiate Order Batch)"] --> B["Node 2: Code_SimulateOrders<br/>(Order 1: In Stock, Order 2: Low Stock Alert, Order 3: Out of Stock)"]
    B --> C["Node 3: HTTP_GetInventoryRows<br/>(GET /mock/sheets/inventory)"]
    C --> D["Node 4: Code_ReconcileStock<br/>(Match SKU, Compute Balances, Flag Reorder)"]
    D --> E{"Node 5: IF_HasSufficientStock<br/>(isAvailable == true?)"}
    
    E -->|No: Stockout| F["Node 6: Log_StockoutRejection<br/>(Log Backorder Incident)"]
    E -->|Yes: In Stock| G["Node 7: HTTP_UpdateInventoryRow<br/>(PUT /mock/sheets/inventory/:sku)"]
    
    G --> H["Node 8: HTTP_AppendOrderLedger<br/>(POST /mock/sheets/orders)"]
    H --> I{"Node 9: IF_IsLowStockTrigger<br/>(needsReorder == true?)"}
    
    I -->|Yes: Low Stock| J["Node 10: Code_BuildReorderAlert<br/>(Generate Procurement PO Alert)"]
    I -->|No: Normal Stock| K["Node 11: Code_AuditSummary<br/>(Record Order Fulfillment)"]
    J --> K
```

---

### 3. Prerequisites & Environment Setup

- [ ] n8n instance version 1.0.0 or higher.
- [ ] No Google Cloud Service Account required (includes in-n8n mock spreadsheet server).

---

### 4. Step-by-Step Practical Build Guide

#### Step 1: Create the In-n8n Mock Google Sheets Server (Zero-Blocker Setup)
1. Create a new workflow named `Mock Google Sheets Server`.
2. Add a **Webhook Node** named `Mock_Sheets_Inventory_GET`:
   * **HTTP Method**: `GET`
   * **Path**: `mock/sheets/inventory`
   * **Response Mode**: `Using 'Respond to Webhook' Node`
3. Connect a **Code Node** returning current inventory rows:
   ```javascript
   const staticData = $getWorkflowStaticData('global');
   // Initialize warehouse inventory if not yet set
   if (!staticData.inventory) {
     staticData.inventory = [
       { sku: "SKU-KB-01", itemName: "Wireless Mechanical Keyboard", stockOnHand: 25, reorderPoint: 5, unitPrice: 89.99 },
       { sku: "SKU-MO-02", itemName: "Ergonomic Optical Mouse", stockOnHand: 6, reorderPoint: 5, unitPrice: 49.99 },
       { sku: "SKU-DS-03", itemName: "Thunderbolt 4 Docking Station", stockOnHand: 1, reorderPoint: 2, unitPrice: 199.99 }
     ];
   }
   return { json: { rows: staticData.inventory } };
   ```
4. Connect to a **Respond to Webhook Node** (Response Body: `={{ $json.rows }}`).
5. Add a **Webhook Node** named `Mock_Sheets_Inventory_PUT`:
   * **HTTP Method**: `PUT`
   * **Path**: `mock/sheets/inventory`
   * **Response Mode**: `Using 'Respond to Webhook' Node`
6. Connect a **Code Node** updating the matching SKU:
   ```javascript
   const staticData = $getWorkflowStaticData('global');
   const update = $input.first().json.body || {};
   const sku = update.sku;
   const newStock = update.newStock;

   if (staticData.inventory) {
     const idx = staticData.inventory.findIndex(r => r.sku === sku);
     if (idx !== -1) {
       staticData.inventory[idx].stockOnHand = newStock;
     }
   }
   return { json: { status: "ROW_UPDATED", sku: sku, stockOnHand: newStock } };
   ```
7. Connect to a Respond node returning the update confirmation.
8. Add a **Webhook Node** named `Mock_Sheets_Orders_POST`:
   * **HTTP Method**: `POST`
   * **Path**: `mock/sheets/orders`
   * **Response Mode**: `Using 'Respond to Webhook' Node`
9. Connect a Respond node: Code `201`, body `{"status": "ROW_APPENDED", "orderId": $json.body.orderId}`.
10. Save and activate the mock server workflow.

---

#### Step 2: Configure Main Workflow Trigger & Simulated Orders

1. **Create Workflow & Manual Trigger:**
   * In your n8n dashboard, click **+ Add workflow** in the top-right corner.
   * Rename to: `Topic 10 - Operational Data Management with Google Sheets & Tabular Stores`.
   * Click **+ Add first step...**, search for **`Manual Trigger`**, and place it. Rename to: `Manual_Trigger`.
2. **Add Simulated Orders Node:**
   * Hover over the right connector handle of `Manual_Trigger`, click **`+`**, search for **`Code`**, and add the node.
   * Rename to: `Code_SimulateOrders`.
3. **Configure Parameters (Parameters Tab):**
   * **Language:** Select **`JavaScript`**.
   * **Mode:** Select **`Run Once for All Items`**.
   * **JavaScript Code:** Paste the 3 order scenarios (ample stock, low-stock reorder trigger, out-of-stock):
     ```javascript
     return [
       {
         json: {
           orderId: "ORD-7001",
           customerEmail: "david@enterprise.com",
           sku: "SKU-KB-01",
           quantity: 2,
           notes: "Standard order - ample stock available"
         }
       },
       {
         json: {
           orderId: "ORD-7002",
           customerEmail: "elena@startup.io",
           sku: "SKU-MO-02",
           quantity: 2,
           notes: "Will breach reorder point (6 - 2 = 4 <= 5)"
         }
       },
       {
         json: {
           orderId: "ORD-7003",
           customerEmail: "frank@consulting.org",
           sku: "SKU-DS-03",
           quantity: 5,
           notes: "Stockout scenario (requested 5, only 1 on hand)"
         }
       }
     ];
     ```
4. **Test Node Checkpoint:**
   * Click **Test step**. Verify 3 simulated order items appear in Output.

---

#### Step 3: Fetch Current Inventory Rows (Native Google Sheets Node or Zero-Blocker HTTP Mock)

You can configure this step using either n8n's **Native Google Sheets Node** (if you have connected Google OAuth credentials) or the **Zero-Blocker HTTP Mock** (zero setup required):

##### 🟢 Approach A: Native Google Sheets Node (`GoogleSheets_ReadInventory`)
1. From `Code_SimulateOrders`, click **`+`**, search for **`Google Sheets`**, and select the **Google Sheets** node (`n8n-nodes-base.googleSheets`).
2. Rename to: `GoogleSheets_ReadInventory`.
3. **Parameters Tab:**
   * **Credential to connect with:** Select your configured Google Sheets OAuth2 / Service Account credential.
   * **Resource:** Select **`Document`** (or `Sheet within Document`).
   * **Operation:** Select **`Get Many`** (or `Read Rows`).
   * **Document:** Select **`By URL`** or **`From List`** $ightarrow$ choose your `Enterprise_Inventory` spreadsheet.
   * **Sheet:** Select `Inventory`.
   * **Return All:** Toggle to **`ON`**.

##### ⚡ Approach B: Zero-Blocker HTTP Mock (`HTTP_GetInventoryRows`)
1. From `Code_SimulateOrders`, click **`+`**, search for **`HTTP Request`**, and rename to: `HTTP_GetInventoryRows`.
2. **Parameters Tab:**
   * **Method:** Select **`GET`**.
   * **URL:** Toggle to **Expression (`fx`)**, enter:
     * *DummyJSON Option A:* `https://dummyjson.com/c/<your-id>`
     * *Postman Option B:* `https://{{mock-id}}.mock.pstmn.io/sheets/inventory`
     * *Local Webhook Option C:* `http://localhost:5678/webhook/mock/sheets/inventory`
   * **Authentication:** Select **`None`**.
3. **Test Node Checkpoint:**
   * Click **Test step**. Verify current inventory rows (with `sku`, `stockOnHand`, `reorderPoint`, `unitPrice`) are returned.

---

#### Step 4: Reconcile Stock & Compute Balances (`Code_ReconcileStock`)

1. **Add Node to Canvas:**
   * From `HTTP_GetInventoryRows` (or `GoogleSheets_ReadInventory`), click **`+`**, search for **`Code`**, and add the node.
   * Rename to: `Code_ReconcileStock`.
2. **Configure Parameters (Parameters Tab):**
   * **Language:** Select **`JavaScript`**.
   * **Mode:** Select **`Run Once for Each Item`**.
   * **JavaScript Code:** Paste the stock reconciliation engine:
     ```javascript
     const order = $node['Code_SimulateOrders'].json;
     const inventoryRows = $input.item.json;

     // Find matching row by SKU
     const matchedItem = (Array.isArray(inventoryRows) ? inventoryRows : [inventoryRows]).find(r => r.sku === order.sku);

     if (!matchedItem) {
       return {
         json: {
           orderId: order.orderId,
           sku: order.sku,
           isAvailable: false,
           reason: "SKU_NOT_FOUND_IN_INVENTORY"
         }
       };
     }

     const currentStock = Number(matchedItem.stockOnHand || 0);
     const orderQty = Number(order.quantity || 0);
     const reorderPoint = Number(matchedItem.reorderPoint || 0);
     const unitPrice = Number(matchedItem.unitPrice || 0);

     const isAvailable = currentStock >= orderQty;
     const newStock = isAvailable ? currentStock - orderQty : currentStock;
     const needsReorder = isAvailable && (newStock <= reorderPoint);
     const totalPrice = Number((orderQty * unitPrice).toFixed(2));

     return {
       json: {
         orderId: order.orderId,
         customerEmail: order.customerEmail,
         sku: order.sku,
         itemName: matchedItem.itemName,
         quantityOrdered: orderQty,
         unitPrice: unitPrice,
         totalPrice: totalPrice,
         previousStock: currentStock,
         newStock: newStock,
         reorderPoint: reorderPoint,
         isAvailable: isAvailable,
         needsReorder: needsReorder,
         timestamp: new Date().toISOString()
       }
     };
     ```
3. **Test Node Checkpoint:**
   * Click **Test step**. Verify that ORD-7001 and ORD-7002 evaluate `isAvailable: true`, while ORD-7003 evaluates `isAvailable: false`.

---

#### Step 5: Evaluate Stock Availability (`IF_HasSufficientStock`)

1. **Add Node to Canvas:**
   * From `Code_ReconcileStock`, click **`+`**, search for **`If`**, and select the **If** node.
   * Rename to: `IF_HasSufficientStock`.
2. **Configure Parameters (Parameters Tab):**
   * Click **Add Condition**.
   * **Value 1:** Switch toggle to **Expression (`fx`)** and enter:
     ```javascript
     ={{ $json.isAvailable }}
     ```
   * **Operation:** Select **`Boolean`** $ightarrow$ **`Equal`**.
   * **Value 2:** Switch to **Expression (`fx`)** and enter `{{ true }}`.
3. **Connect False Branch (Out-of-Stock Quarantine):**
   * From the **false (bottom) output handle**, add a **Code** node named `Log_StockoutRejection`.
   * Set **Mode** to `Run Once for Each Item`, and paste:
     ```javascript
     return {
       json: {
         event: "ORDER_REJECTED_STOCKOUT",
         orderId: $json.orderId,
         sku: $json.sku,
         requestedQuantity: $json.quantityOrdered,
         availableStock: $json.previousStock,
         rejectedAt: new Date().toISOString()
       }
     };
     ```
   * Click **Test step** to verify.

---

#### Step 6: Update Inventory Row (Native Google Sheets or Zero-Blocker Mock)

##### 🟢 Approach A: Native Google Sheets Node (`GoogleSheets_UpdateStock`)
* Hover over **true (top) output handle** of `IF_HasSufficientStock`, add **Google Sheets** node.
* **Operation:** `Update Row`.
* **Document:** `Enterprise_Inventory` $ightarrow$ Sheet: `Inventory`.
* **Match Column:** `sku` = `={{ $json.sku }}`.
* **Update Fields:** `stockOnHand` = `={{ $json.newStock }}`.

##### ⚡ Approach B: Zero-Blocker HTTP Mock (`HTTP_UpdateInventoryRow`)
1. From the **true (top) output handle** of `IF_HasSufficientStock`, add an **HTTP Request** node named `HTTP_UpdateInventoryRow`.
2. **Parameters Tab:**
   * **Method:** Select **`PATCH`** (or `POST`).
   * **URL:** Toggle to **Expression (`fx`)**, enter: `https://dummyjson.com/c/<your-id>` (or mock server URL).
   * **Send Body:** Switch toggle to **`ON`**.
   * **Body Content Type:** Select **`JSON`**.
   * **Specify Body:** Select **`Using JSON`**.
   * **JSON:** Switch to **Expression (`fx`)** and enter:
     ```json
     {{ { "sku": $json.sku, "updatedStock": $json.newStock, "updatedAt": $now.toISO() } }}
     ```
3. **Test Node Checkpoint:**
   * Click **Test step**. Verify row update confirmation.

---

#### Step 7: Append Order to Ledger Sheet (Native Google Sheets or Zero-Blocker Mock)

##### 🟢 Approach A: Native Google Sheets Node (`GoogleSheets_AppendOrder`)
* Connect from `HTTP_UpdateInventoryRow` (or `GoogleSheets_UpdateStock`), add **Google Sheets** node.
* **Operation:** `Append Row`.
* **Document:** `Enterprise_Inventory` $ightarrow$ Sheet: `Orders_Ledger`.
* **Columns to Append:** Map `orderId`, `customerEmail`, `sku`, `quantityOrdered`, `totalPrice`, `timestamp`.

##### ⚡ Approach B: Zero-Blocker HTTP Mock (`HTTP_AppendOrderLedger`)
1. From `HTTP_UpdateInventoryRow`, click **`+`**, search for **`HTTP Request`**, and rename to: `HTTP_AppendOrderLedger`.
2. **Parameters Tab:**
   * **Method:** Select **`POST`**.
   * **URL:** Toggle to **Expression (`fx`)**, enter mock orders ledger endpoint.
   * **Send Body:** Switch toggle to **`ON`**.
   * **Body Content Type:** Select **`JSON`**.
   * **Specify Body:** Select **`Using JSON`**.
   * **JSON:** Switch to **Expression (`fx`)** and enter:
     ```json
     {{
       {
         "orderId": $json.orderId,
         "customerEmail": $json.customerEmail,
         "sku": $json.sku,
         "quantity": $json.quantityOrdered,
         "totalPrice": $json.totalPrice,
         "status": "FULFILLED",
         "timestamp": new Date().toISOString()
       }
     }}
     ```
3. **Test Node Checkpoint:**
   * Click **Test step**. Verify HTTP status `201 Created`.

---

#### Step 8: Low-Stock Threshold Branching (`IF_IsLowStockTrigger`)

1. **Add Node to Canvas:**
   * From `HTTP_AppendOrderLedger`, click **`+`**, search for **`If`**, and select the **If** node.
   * Rename to: `IF_IsLowStockTrigger`.
2. **Configure Parameters (Parameters Tab):**
   * Click **Add Condition**.
   * **Value 1:** Switch toggle to **Expression (`fx`)** and enter:
     ```javascript
     ={{ $json.needsReorder }}
     ```
   * **Operation:** Select **`Boolean`** $ightarrow$ **`Equal`**.
   * **Value 2:** Switch to **Expression (`fx`)** and enter `{{ true }}`.
3. **True Branch (Procurement Reorder Alert):**
   * Hover over the **true (top) output handle**, click **`+`**, search for **`Code`**, and rename to: `Code_BuildReorderAlert`.
   * Set **Mode** to `Run Once for Each Item`, and paste:
     ```javascript
     return {
       json: {
         alertType: "PROCUREMENT_LOW_STOCK_WARNING",
         sku: $json.sku,
         itemName: $json.itemName,
         remainingStock: $json.newStock,
         reorderPoint: $json.reorderPoint,
         suggestedReorderQuantity: 25,
         priority: "HIGH",
         timestamp: new Date().toISOString()
       }
     };
     ```
   * Click **Test step** to verify.

---

#### Step 9: Build Fulfillment Audit Summary (`Code_AuditSummary`)

1. **Add Node & Converge Branches:**
   * Connect both `Code_BuildReorderAlert` and the **false (bottom) output handle** of `IF_IsLowStockTrigger` into a **Code** node named `Code_AuditSummary`.
2. **Configure Parameters (Parameters Tab):**
   * **Language:** Select **`JavaScript`**.
   * **Mode:** Select **`Run Once for All Items`**.
   * **JavaScript Code:** Paste:
     ```javascript
     const items = $input.all();
     return [{
       json: {
         batchStatus: "INVENTORY_SYNC_COMPLETED",
         totalOrdersProcessed: items.length,
         synchronizedAt: new Date().toISOString()
       }
     }];
     ```
3. **Test Node Checkpoint:**
   * Click **Test step**. Verify the consolidated audit card.

---
### 5. Node-by-Node Settings Blueprint

| Node ID | Node Name | Node Type | Critical Settings | Custom Expressions / Code |
| :--- | :--- | :--- | :--- | :--- |
| **N10-01** | `Manual_Trigger` | Manual Trigger | Trigger execution on demand | N/A |
| **N10-02** | `Code_SimulateOrders` | Code | Run Once for All Items | Emits 3 order test cases (Normal, Low Stock, Stockout) |
| **N10-03** | `HTTP_GetInventoryRows` | HTTP Request | GET `/mock/sheets/inventory` | Reads tabular stock rows |
| **N10-04** | `Code_ReconcileStock` | Code | Match by SKU, check availability, compute balances | Stock reconciliation logic |
| **N10-05** | `IF_HasSufficientStock` | IF | Mode: Basic, Condition: `isAvailable == true` | `{{ $json.isAvailable }} == true` |
| **N10-06** | `Log_StockoutRejection` | Code | Format audit log for stockout rejection | Rejection log formatter |
| **N10-07** | `HTTP_UpdateInventoryRow`| HTTP Request | PUT `/mock/sheets/inventory`, body: `sku, newStock` | Row update payload |
| **N10-08** | `HTTP_AppendOrderLedger` | HTTP Request | POST `/mock/sheets/orders` | Row append payload |
| **N10-09** | `IF_IsLowStockTrigger` | IF | Mode: Basic, Condition: `needsReorder == true` | `{{ $node[...].needsReorder }} == true` |
| **N10-10** | `Code_BuildReorderAlert` | Code | Format procurement reorder PO alert | Alert formatter |
| **N10-11** | `Code_AuditSummary` | Code | Consolidate fulfillment audit entry | Master audit log entry |

---

### 6. Verification Checkpoints & Testing Guide

#### Test 1: Full Three-Scenario Execution
1. Ensure the `Mock Google Sheets Server` workflow is active.
2. In the `Topic 10` canvas, click **Test Workflow**.
3. Inspect outcomes across all 3 orders:
   * **`ORD-7001` (Normal Fulfillment)**:
     * SKU `SKU-KB-01`: Stock `25 - 2 = 23`.
     * `isAvailable: true`, `needsReorder: false`.
     * Row updated to 23, order appended, no reorder alert.
   * **`ORD-7002` (Low Stock Alert Trigger)**:
     * SKU `SKU-MO-02`: Stock `6 - 2 = 4`.
     * `isAvailable: true`, `needsReorder: true` (since $4 \le 5$).
     * Row updated to 4, order appended, `Code_BuildReorderAlert` generates procurement alert.
   * **`ORD-7003` (Stockout Rejection)**:
     * SKU `SKU-DS-03`: Requested 5, on hand 1.
     * `isAvailable: false`.
     * Diverts to `Log_StockoutRejection`; no inventory deducted and no order appended.
4. Confirm `Code_AuditSummary` logs fulfilled orders accurately.

---

### 7. Production Risks & Mitigation Strategies

| Risk | Impact | Mitigation |
| :--- | :--- | :--- |
| **Simultaneous Order Race Conditions** | Two orders for the last item read stock simultaneously and both proceed, overselling inventory. | Use a queue worker (`EXECUTIONS_MODE=queue`) to serialize inventory-modifying transactions. |
| **Google Sheets 60 req/min Rate Limit** | High order volume triggers HTTP 429 quota exhaustion. | Aggregate updates into batches of 20+ rows using Google Sheets append-all endpoints. |
| **Column Header Name Drift** | Business user renames column in spreadsheet, breaking property lookups. | Map fields using column indices or add dynamic header alias matching in Code nodes. |
