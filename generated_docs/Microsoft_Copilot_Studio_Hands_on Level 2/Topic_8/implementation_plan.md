# Implementation Plan: Microsoft Copilot Studio Hands-On Course (Level 2)
## Topic 8: Procurement & Purchase Request Copilot (Step-by-Step Guide)

This comprehensive, step-by-step implementation guide walks you through designing, building, configuring, and verifying a **Procurement & Purchase Request Copilot** in **Microsoft Copilot Studio**. 

Learners will build a transactional enterprise procurement agent capable of:
1. Capturing multi-field requisition requests via **Interactive Adaptive Cards (v1.5)**.
2. Enforcing relational business rules across three **Microsoft Dataverse** tables: Departmental Budgets, Approved Vendor Registry, and Purchase Orders.
3. Conducting real-time budget ledger checks and vendor compliance validation in **Power Automate**.
4. Orchestrating multi-tier managerial approval workflows in **Microsoft Teams** with transactional budget deductions.

---

### Architecture & Orchestration Flow

```mermaid
sequenceDiagram
    autonumber
    actor Employee as Requisitioner
    participant Copilot as Copilot Studio (Procurement Agent)
    participant Card as Adaptive Card (v1.5 PO Form)
    participant Flow as Power Automate (Procurement_Requisition_Flow)
    participant Dataverse as Microsoft Dataverse (Budgets, Vendors, POs)
    participant Approver as Cost Center Director (Microsoft Teams)

    Employee->>Copilot: "I need to buy new datacenter networking switches"
    Copilot->>Employee: Presents Interactive Purchase Order Adaptive Card
    Employee->>Card: Inputs (CostCenter: "CC-IT-101", Vendor: "VND-CISCO-01", Amount: $4,500, Description: "Gigabit Switches") & Submits
    Card->>Copilot: Returns { CostCenterId, VendorId, Amount, Description }
    Copilot->>Flow: Call Procurement_Requisition_Flow(...)
    
    Flow->>Dataverse: Query Budget (contoso_costcenter eq 'CC-IT-101')
    Dataverse-->>Flow: Available Budget = $25,000 USD, Approver = manager@contoso.com
    Flow->>Dataverse: Query Vendor (contoso_vendorid eq 'VND-CISCO-01')
    Dataverse-->>Flow: Compliance Status = "Compliant", Payment Terms = "Net 30"
    
    Note over Flow: Business Validation: Amount ($4,500) <= Available ($25,000) AND Vendor Compliant<br/>Result: VALID
    
    Flow->>Dataverse: Create Row in Purchase Order Requisition (Status: "Pending Approval", PONumber: "PO-20260904-1050")
    Flow->>Approver: Dispatch "Start and wait for an approval" card in Teams
    Approver-->>Flow: Clicks "Approve" with comments: "Approved for Q3 infrastructure upgrade"
    
    Flow->>Dataverse: Update PO Status to "Approved"
    Flow->>Dataverse: Update Budget (AvailableBudget = $25,000 - $4,500 = $20,500)
    Flow-->>Copilot: Return { PONumber, ApprovalStatus: "Approved", RemainingBudget: 20500 }
    
    Copilot->>Employee: "🎉 Purchase Order PO-20260904-1050 Approved! The remaining cost center budget is $20,500 USD."
```

---

### Prerequisites & Lab Environment Checklist

Before beginning this module, verify that you have:
* Access to **Microsoft Copilot Studio** ([https://copilotstudio.microsoft.com/](https://copilotstudio.microsoft.com/)).
* Access to **Power Apps / Power Automate** ([https://make.powerapps.com/](https://make.powerapps.com/)).
* The solution `Copilot_Studio_HandsOn_L2` created in your assigned training environment.
* Access to `sample_data/sample_procurement_budgets.csv`, `sample_data/sample_vendor_registry.csv`, and `sample_data/procurement_purchase_order_card.json`.
* Permission to create and respond to **Microsoft Teams Approvals**.

---

### Phase 1: Dataverse Procurement Relational Schema Setup

In this phase, you will create three relational tables in Dataverse and seed them with sample budget ledgers and approved vendors.

#### 1.1 Create Table 1: Department Budget

1. Sign in to [`https://make.powerapps.com/`](https://make.powerapps.com/) and open solution `Copilot_Studio_HandsOn_L2`.
2. Click **+ New** -> **Table** -> **Table**.
   * **Display name:** `Department Budget`
   * **Plural display name:** `Department Budgets`
   * **Schema name:** `contoso_departmentbudget`
   * **Primary Column:**
     * **Display name:** `Cost Center`
     * **Schema name:** `contoso_costcenter`
     * **Data type:** Single line of text (Max length: 50, Required)
3. Click **Save**.
4. Add columns to `Department Budget`:

| Display Name | Schema Name | Data Type | Configuration |
| :--- | :--- | :--- | :--- |
| **Department Name** | `contoso_departmentname` | **Text** | Single line of text (Max length: 150), Required |
| **Allocated Budget**| `contoso_allocatedbudget` | **Currency** | Currency (Precision: 2 decimals) |
| **Committed Spend** | `contoso_committedspend` | **Currency** | Currency (Precision: 2 decimals) |
| **Available Budget**| `contoso_availablebudget` | **Currency** | Currency (Precision: 2 decimals), Required |
| **Approver Email** | `contoso_approveremail` | **Text** | Single line of text (Email format), Required |

5. Click **Save Table**.
6. Import seed data: Click **Import** -> **Import data from Excel** -> select `sample_data/sample_procurement_budgets.csv`. Map columns and confirm import.

#### 1.2 Create Table 2: Approved Vendor Registry

1. In solution `Copilot_Studio_HandsOn_L2`, click **+ New** -> **Table** -> **Table**.
   * **Display name:** `Approved Vendor Registry`
   * **Plural display name:** `Approved Vendor Registries`
   * **Schema name:** `contoso_approvedvendorregistry`
   * **Primary Column:**
     * **Display name:** `Vendor ID`
     * **Schema name:** `contoso_vendorid`
     * **Data type:** Single line of text (Max length: 50, Required)
2. Click **Save**.
3. Add columns to `Approved Vendor Registry`:

| Display Name | Schema Name | Data Type | Configuration |
| :--- | :--- | :--- | :--- |
| **Vendor Name** | `contoso_vendorname` | **Text** | Single line of text (Max length: 150), Required |
| **Payment Terms** | `contoso_paymentterms` | **Text** | Single line of text (e.g., Net 30, Net 60) |
| **Compliance Status**| `contoso_compliancestatus`| **Choice** | New Choice `contoso_vendorcompliance_choice`: `Compliant`, `Under Review`, `Suspended` |
| **Approver Tier** | `contoso_approvertier` | **Text** | Single line of text (e.g., Tier 1, Tier 2) |

4. Click **Save Table**.
5. Import seed data: Click **Import** -> select `sample_data/sample_vendor_registry.csv`. Confirm import.

#### 1.3 Create Table 3: Purchase Order Requisition

1. In solution `Copilot_Studio_HandsOn_L2`, click **+ New** -> **Table** -> **Table**.
   * **Display name:** `Purchase Order Requisition`
   * **Plural display name:** `Purchase Order Requisitions`
   * **Schema name:** `contoso_purchaseorderrequisition`
   * **Primary Column:**
     * **Display name:** `PO Number`
     * **Schema name:** `contoso_ponumber`
     * **Data type:** Single line of text (Max length: 100, Required)
2. Click **Save**.
3. Add columns to `Purchase Order Requisition`:

| Display Name | Schema Name | Data Type | Configuration |
| :--- | :--- | :--- | :--- |
| **Cost Center** | `contoso_pocostcenter` | **Text** | Single line of text (Max length: 50), Required |
| **Vendor ID** | `contoso_povendorid` | **Text** | Single line of text (Max length: 50), Required |
| **Item Description**| `contoso_itemdescription` | **Text Area** | Multiple lines of text (Max length: 2000), Required |
| **Total Amount** | `contoso_totalamount` | **Currency** | Currency (Precision: 2 decimals), Required |
| **PO Status** | `contoso_postatus` | **Choice** | New Choice `contoso_postatus_choice`: `Pending Approval`, `Approved`, `Rejected`, `Budget Exceeded` |
| **Requester Email** | `contoso_requesteremail` | **Text** | Single line of text (Email format) |
| **Approver Comments**| `contoso_approvercomments`| **Text Area** | Multiple lines of text (Plain text) |

4. Click **Save Table**.

---

### Phase 2: Build the Procurement Orchestration Cloud Flow

In this phase, you will build an Instant Cloud Flow that performs relational validations, submits a Teams Approval, updates the PO status, and reduces the budget balance.

#### 2.1 Create the Instant Flow

1. In [`https://make.powerapps.com/`](https://make.powerapps.com/), inside solution `Copilot_Studio_HandsOn_L2`:
2. Click **+ New** -> **Automation** -> **Cloud flow** -> **Instant**.
3. Name: `Procurement_Requisition_Flow`.
4. Trigger: Select **When Copilot Studio calls a flow** -> click **Create**.

#### 2.2 Configure Trigger Inputs

Click the trigger card and add 5 input parameters:

| Type | Input Name | Description / Helper Text |
| :---: | :--- | :--- |
| **Text** | `CostCenterId` | Cost Center code (e.g., CC-IT-101) |
| **Text** | `VendorId` | Vendor ID from registry (e.g., VND-CISCO-01) |
| **Text** | `Description` | Detailed description of items to purchase |
| **Number** | `TotalAmount` | Total expenditure amount in USD |
| **Text** | `RequesterEmail` | Requester corporate email address |

#### 2.3 Query Dataverse for Budget & Vendor Validation

1. Below trigger, click **+** -> search for **Microsoft Dataverse** -> select **List rows** (rename to `List_Budget_Row`):
   * **Table name:** `Department Budgets` (`contoso_departmentbudgets`).
   * **Filter rows:**
     ```text
     contoso_costcenter eq '@{triggerBody()?['CostCenterId']}'
     ```
   * **Row count:** `1`

2. Click **+** -> search for **Microsoft Dataverse** -> select **List rows** (rename to `List_Vendor_Row`):
   * **Table name:** `Approved Vendor Registries` (`contoso_approvedvendorregistries`).
   * **Filter rows:**
     ```text
     contoso_vendorid eq '@{triggerBody()?['VendorId']}'
     ```
   * **Row count:** `1`

#### 2.4 Validate Budget Sufficiency & Vendor Compliance

1. Click **+** -> search for **Condition** (Control). Rename to: `Validate_Budget_And_Vendor`.
2. Configure dual condition:
   * **Rule 1:**
     * Left: `triggerBody()?['TotalAmount']`
     * Operator: `is less than or equal to`
     * Right: `first(body('List_Budget_Row')?['value'])?['contoso_availablebudget']`
   * **AND Rule 2:**
     * Left: `first(body('List_Vendor_Row')?['value'])?['contoso_compliancestatus@OData.Community.Display.V1.FormattedValue']`
     * Operator: `is equal to`
     * Right: `'Compliant'`

#### 2.5 Approval & Budget Deduction Logic (Inside "If yes" Branch)

1. Inside **If yes**, click **Add an action** -> search for **Compose**. Rename to: `Compose_PONumber`.
   * Inputs: Expression: `concat('PO-', utcNow('yyyyMMdd-HHmmss'))`

2. Click **Add an action** -> search for **Microsoft Dataverse** -> select **Add a new row**.
   * **Table name:** `Purchase Order Requisitions`
   * **PO Number (`contoso_ponumber`):** `outputs('Compose_PONumber')`
   * **Cost Center:** `triggerBody()?['CostCenterId']`
   * **Vendor ID:** `triggerBody()?['VendorId']`
   * **Item Description:** `triggerBody()?['Description']`
   * **Total Amount:** `triggerBody()?['TotalAmount']`
   * **PO Status:** Select `Pending Approval`
   * **Requester Email:** `triggerBody()?['RequesterEmail']`

3. Click **Add an action** -> search for **Approvals** -> select **Start and wait for an approval**.
   * **Approval type:** `Approve/Reject - First to respond`
   * **Title:** `Requisition Approval Request: @{outputs('Compose_PONumber')} ($@{triggerBody()?['TotalAmount']} USD)`
   * **Assigned to:** `coalesce(first(body('List_Budget_Row')?['value'])?['contoso_approveremail'], triggerBody()?['RequesterEmail'])`
   * **Details:**
     ```text
     A new purchase requisition has been submitted via Copilot Studio.
     * Cost Center: @{triggerBody()?['CostCenterId']}
     * Vendor: @{first(body('List_Vendor_Row')?['value'])?['contoso_vendorname']} (@{triggerBody()?['VendorId']})
     * Item Description: @{triggerBody()?['Description']}
     * Total Amount: $@ {triggerBody()?['TotalAmount']} USD
     * Current Available Budget: $@ {first(body('List_Budget_Row')?['value'])?['contoso_availablebudget']} USD
     ```

4. Click **Add an action** -> search for **Condition** to check approval outcome:
   * Left: `body('Start_and_wait_for_an_approval')?['outcome']`
   * Operator: `is equal to`
   * Right: `'Approve'`

##### If Approved:
1. Add action: **Update a row** (Microsoft Dataverse) on `Purchase Order Requisitions`:
   * Update `PO Status` to `Approved`.
   * Update `Approver Comments` to: `body('Start_and_wait_for_an_approval')?['completionDate']`.
2. Add action: **Update a row** (Microsoft Dataverse) on `Department Budgets`:
   * **Row ID:** `first(body('List_Budget_Row')?['value'])?['contoso_departmentbudgetid']`
   * **Available Budget:** Expression:
     ```text
     sub(first(body('List_Budget_Row')?['value'])?['contoso_availablebudget'], triggerBody()?['TotalAmount'])
     ```
   * **Committed Spend:** Expression:
     ```text
     add(coalesce(first(body('List_Budget_Row')?['value'])?['contoso_committedspend'], 0.0), triggerBody()?['TotalAmount'])
     ```

#### 2.6 Configure Return Values to Copilot Studio

1. Outside all conditions at the bottom of the flow, click **+** -> select **Return value(s) to Copilot Studio**.
2. Configure 4 outputs:

| Output Type | Parameter Name | Expression / Value |
| :--- | :--- | :--- |
| **Text** | `PONumber` | `outputs('Compose_PONumber')` |
| **Text** | `ApprovalStatus` | `if(equals(body('Start_and_wait_for_an_approval')?['outcome'], 'Approve'), 'Approved', 'Rejected or Over Budget')` |
| **Number** | `RemainingBudget` | `sub(first(body('List_Budget_Row')?['value'])?['contoso_availablebudget'], triggerBody()?['TotalAmount'])` |
| **Text** | `VendorName` | `first(body('List_Vendor_Row')?['value'])?['contoso_vendorname']` |

3. Click **Save** and verify status is **On**.

---

### Phase 3: Configure Copilot Studio Procurement Agent & Adaptive Card

In this phase, you will build the conversational topic in Copilot Studio and embed the procurement intake Adaptive Card.

#### 3.1 Create Topic: Submit Purchase Requisition

1. Open Copilot Studio: [`https://copilotstudio.microsoft.com/`](https://copilotstudio.microsoft.com/).
2. Open `Contoso Enterprise Operations Agent`.
3. In the left menu, click **Topics** -> **+ Add a topic** -> **From blank**.
4. Rename topic to: `Submit Purchase Requisition`.
5. Add **Trigger phrases**:
   * `I need to buy equipment`
   * `Create purchase order`
   * `Procurement request`
   * `Buy hardware for my team`
   * `Submit PO requisition`

#### 3.2 Embed Adaptive Card for Requisition Intake

1. Below Trigger node, click **+** -> select **Ask with Adaptive Card**.
2. In the properties pane on the right, click **Edit JSON**.
3. Paste `sample_data/procurement_purchase_order_card.json` from your workspace (or paste below):

```json
{
  "$schema": "http://adaptivecards.io/schemas/adaptive-card.json",
  "type": "AdaptiveCard",
  "version": "1.5",
  "body": [
    {
      "type": "TextBlock",
      "text": "Enterprise Purchase Order Requisition",
      "weight": "Bolder",
      "size": "Medium"
    },
    {
      "type": "TextBlock",
      "text": "Please enter your procurement details for real-time budget and vendor validation.",
      "isSubtle": true,
      "wrap": true
    },
    {
      "type": "Input.Text",
      "id": "costCenterId",
      "label": "Cost Center ID",
      "placeholder": "e.g., CC-IT-101 or CC-HR-202",
      "isRequired": true,
      "errorMessage": "Cost Center is required"
    },
    {
      "type": "Input.Text",
      "id": "vendorId",
      "label": "Approved Vendor ID",
      "placeholder": "e.g., VND-CISCO-01 or VND-DELL-02",
      "isRequired": true,
      "errorMessage": "Vendor ID is required"
    },
    {
      "type": "Input.Number",
      "id": "amount",
      "label": "Total Amount (USD)",
      "min": 1,
      "isRequired": true,
      "errorMessage": "Valid total amount is required"
    },
    {
      "type": "Input.Text",
      "id": "description",
      "label": "Itemized Description / Business Justification",
      "isMultiline": true,
      "isRequired": true,
      "placeholder": "Describe equipment, quantities, and business need..."
    }
  ],
  "actions": [
    {
      "type": "Action.Submit",
      "title": "Submit for Budget Validation & Approval"
    }
  ]
}
```

4. Map card outputs to topic variables:
   * `costCenterId` -> `Topic.CostCenter` (String)
   * `vendorId` -> `Topic.Vendor` (String)
   * `amount` -> `Topic.Amount` (Number)
   * `description` -> `Topic.Description` (String)

#### 3.3 Call Procurement Flow & Deliver Confirmation

1. Below the card node, click **+** -> select **Call an action** -> choose `Procurement_Requisition_Flow`.
2. Map the inputs:
   * `CostCenterId` <- `Topic.CostCenter`
   * `VendorId` <- `Topic.Vendor`
   * `Description` <- `Topic.Description`
   * `TotalAmount` <- `Topic.Amount`
   * `RequesterEmail` <- `System.User.Email` *(or `sjenkins@contoso.com`)*
3. Below the action, click **+** -> select **Send a message**:
   ```text
   📦 **Procurement Requisition Status Update**

   * **PO Number:** {Topic.PONumber}
   * **Vendor:** {Topic.VendorName}
   * **Status:** {Topic.ApprovalStatus}
   * **Updated Cost Center Available Budget:** ${Topic.RemainingBudget} USD

   Your cost center director has received an interactive approval request in Microsoft Teams.
   ```
4. Click **Save** in the top-right corner.

---

### Phase 4: Hands-On Verification & Testing

#### 4.1 Test Case 1: Compliant Requisition within Budget
1. In Copilot Studio test canvas, enter: `Create purchase order`.
2. Fill out the Adaptive Card:
   * **Cost Center ID:** `CC-IT-101` (IT Infrastructure, Available Budget: $25,000)
   * **Approved Vendor ID:** `VND-CISCO-01` (Cisco Systems, Compliant)
   * **Total Amount:** `4500`
   * **Description:** `Replacement 48-port PoE Core Switch for Server Room 2`
   * Click **Submit for Budget Validation & Approval**.
3. **Execution Observation:**
   * Power Automate queries Dataverse: $4,500 <= $25,000 (Pass) and Vendor is Compliant (Pass).
   * Open Microsoft Teams -> Notifications -> approve the pending approval request.
   * Flow deducts $4,500 from `CC-IT-101`.
4. **Expected Output:**
   > "PO Number: PO-20260904-... | Status: Approved | Updated Cost Center Available Budget: $20500 USD."

#### 4.2 Test Case 2: Over-Budget Requisition Rejection
1. Submit another request with:
   * **Cost Center ID:** `CC-IT-101`
   * **Amount:** `95000` (Exceeds remaining available budget)
2. **Expected Output:**
   > Status returns: "Rejected or Over Budget" and no funds are deducted.

---

### Phase 5: Troubleshooting Reference

| Issue | Root Cause | Fix |
| :--- | :--- | :--- |
| **Flow hangs indefinitely at "Start and wait for an approval"** | Approver email does not exist in tenant or notification was missed. | For testing, set `Assigned to` to your own email address so the approval card lands in your personal Teams client. |
| **Vendor compliance check fails unexpectedly** | Choice column returns numeric value or string casing mismatch. | Use expression `...['contoso_compliancestatus@OData.Community.Display.V1.FormattedValue']` to compare against string `'Compliant'`. |
| **Currency deduction in Dataverse loses decimal precision** | Decimal places set to 0 in table settings. | In Dataverse column editor for `contoso_availablebudget`, set decimal precision to 2. |
