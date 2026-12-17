# Implementation Plan: Microsoft Copilot Studio Hands-On Course (Level 2)
## Topic 4: Intelligent Sales Assistant Copilot (Step-by-Step Guide)

This comprehensive, step-by-step implementation guide walks you through designing, building, configuring, and verifying an **Intelligent Sales Assistant Copilot** in **Microsoft Copilot Studio**. 

Learners will build an enterprise revenue enablement agent capable of:
1. Conducting conversational **BANT (Budget, Authority, Need, Timeline)** qualification on inbound commercial leads.
2. Querying a relational enterprise catalog in **Microsoft Dataverse** for SKU pricing and inventory rules.
3. Calculating dynamic, tiered volume discounts using **Power Automate Workflow Definition Language (WDL)** mathematical functions (`mul`, `sub`, `div`, `if`).
4. Programmatically reserving calendar slots and dispatching online **Microsoft Teams** demo invitations via **Office 365 Outlook**.

---

### Architecture & Orchestration Flow

```mermaid
sequenceDiagram
    autonumber
    actor Lead as Commercial Prospect
    participant Copilot as Copilot Studio (Sales Assistant)
    participant Flow as Power Automate (Sales_Pricing_Meeting_Flow)
    participant Dataverse as Microsoft Dataverse (Sales Product Catalog)
    participant Outlook as Office 365 Outlook (Calendar API)

    Lead->>Copilot: "I want a quote for 250 enterprise AI licenses and need a demo."
    Copilot->>Lead: "Excellent! Let's build your tailored quote. Which product tier are you evaluating?"
    Lead->>Copilot: Selects "Contoso AI Assistant Enterprise (PRD-COP-01)"
    Copilot->>Lead: "Understood: 250 units. Would you like to reserve a 30-minute architecture demo with our engineering team?"
    Lead->>Copilot: "Yes, please schedule it."
    
    Copilot->>Flow: Call Sales_Pricing_Meeting_Flow(SKU="PRD-COP-01", Quantity=250, Email="lead@prospect.com", Meeting=true)
    Flow->>Dataverse: List rows (contoso_sku eq 'PRD-COP-01')
    Dataverse-->>Flow: BasePrice: $120.00, Tier1: 50 units (10%), Tier2: 200 units (20%)
    
    Note over Flow: WDL Math Calculation<br/>Quantity (250) >= Tier2 (200) -> Apply 20% Discount<br/>Subtotal = 250 * $120 * (1.0 - 0.20) = $24,000 USD
    
    alt MeetingRequested == true
        Flow->>Outlook: Create event (V4) (Tomorrow 2:00 PM UTC, Online Teams Meeting)
        Outlook-->>Flow: Event Confirmed (Teams Join Link)
    end

    Flow-->>Copilot: Return { SubtotalUSD: 24000, DiscountAppliedPct: 20, MeetingScheduled: true }
    Copilot->>Lead: "Here is your quote: $24,000 USD (20% volume savings applied). A Microsoft Teams demo has been scheduled on your calendar!"
```

---

### Prerequisites & Lab Environment Checklist

Before beginning this module, verify that you have:
* Access to **Microsoft Copilot Studio** ([https://copilotstudio.microsoft.com/](https://copilotstudio.microsoft.com/)).
* Access to **Power Apps / Power Automate** ([https://make.powerapps.com/](https://make.powerapps.com/)).
* The solution `Copilot_Studio_HandsOn_L2` created in your assigned training environment.
* Access to `sample_data/sample_product_pricing.csv` in your repository.
* An active **Office 365 Outlook** mailbox connection with permissions to create calendar events.

---

### Phase 1: Dataverse Products Catalog Setup

In this phase, you will create the product pricing table in Dataverse and import the enterprise pricing tiers.

#### 1.1 Create the Sales Product Catalog Table

1. Open [`https://make.powerapps.com/`](https://make.powerapps.com/) and verify your sandbox environment.
2. In the left navigation, click **Solutions** -> open `Copilot_Studio_HandsOn_L2`.
3. Click **+ New** -> **Table** -> **Table**.
4. In the properties pane on the right:
   * **Display name:** `Sales Product Catalog`
   * **Plural display name:** `Sales Product Catalogs`
   * **Schema name:** `contoso_salesproductcatalog`
   * **Primary Column:**
     * **Display name:** `SKU`
     * **Schema name:** `contoso_sku`
     * **Data type:** Single line of text (Max length: 50)
     * **Required:** Business required
5. Click **Save**.

#### 1.2 Add Pricing and Tier Columns

Click **+ New** -> **Column** to add each of the following fields:

| Display Name | Schema Name | Data Type | Requirement / Configuration |
| :--- | :--- | :--- | :--- |
| **Product Name** | `contoso_productname` | **Text** | Single line of text (Max length: 150), Required |
| **Product Category**| `contoso_productcategory` | **Text** | Single line of text (Max length: 100) |
| **Base Price USD** | `contoso_basepriceusd` | **Currency** | Currency (Precision: 2 decimals, Min: 0) |
| **Tier 1 Threshold**| `contoso_tier1threshold` | **Whole Number** | Whole Number (Minimum quantity for tier 1 discount) |
| **Tier 1 Discount %**| `contoso_tier1discountpct`| **Decimal Number**| Decimal (Format: 0.00, e.g., 0.10 for 10%) |
| **Tier 2 Threshold**| `contoso_tier2threshold` | **Whole Number** | Whole Number (Minimum quantity for tier 2 discount) |
| **Tier 2 Discount %**| `contoso_tier2discountpct`| **Decimal Number**| Decimal (Format: 0.00, e.g., 0.20 for 20%) |

6. Click **Save Table** in the bottom-right corner.

#### 1.3 Import Product Catalog Data from CSV

1. Inside your solution, open the `Sales Product Catalog` table view.
2. Click **Import** -> **Import data from Excel** (or **Data** -> **Get data**).
3. Select `sample_data/sample_product_pricing.csv`.
4. Map the columns:
   * `SKU` -> `contoso_sku`
   * `ProductName` -> `contoso_productname`
   * `ProductCategory` -> `contoso_productcategory`
   * `BasePriceUSD` -> `contoso_basepriceusd`
   * `Tier1Threshold` -> `contoso_tier1threshold`
   * `Tier1DiscountPct` -> `contoso_tier1discountpct`
   * `Tier2Threshold` -> `contoso_tier2threshold`
   * `Tier2DiscountPct` -> `contoso_tier2discountpct`
5. Click **Import** and verify that records such as `PRD-COP-01`, `PRD-DAT-02`, and `PRD-SEC-03` appear in the table.

---

### Phase 2: Build the Sales Pricing & Meeting Cloud Flow

In this phase, you will build an Instant Cloud Flow in Power Automate that handles OData SKU lookups, mathematical discount calculations, and automated Teams meeting booking.

#### 2.1 Create the Instant Flow

1. In [`https://make.powerapps.com/`](https://make.powerapps.com/), inside solution `Copilot_Studio_HandsOn_L2`:
2. Click **+ New** -> **Automation** -> **Cloud flow** -> **Instant**.
3. Name: `Sales_Pricing_Meeting_Flow`.
4. Trigger: Select **When Copilot Studio calls a flow** -> click **Create**.

#### 2.2 Configure Trigger Inputs

Click the trigger card and add 5 input parameters:

| Type | Input Name | Description / Helper Text |
| :---: | :--- | :--- |
| **Text** | `SKU` | Product SKU (e.g., PRD-COP-01) |
| **Number** | `Quantity` | Requested order units or license count |
| **Text** | `CustomerEmail` | Prospect corporate email address |
| **Text** | `CustomerName` | Prospect full name |
| **Boolean**| `MeetingRequested`| True if prospect requests architecture demo |

#### 2.3 Query Dataverse for SKU Pricing

1. Below the trigger, click **+** -> search for **Microsoft Dataverse** -> select **List rows**.
2. Parameters:
   * **Table name:** Select `Sales Product Catalogs` (`contoso_salesproductcatalogs`).
   * **Filter rows:**
     ```text
     contoso_sku eq '@{triggerBody()?['SKU']}'
     ```
   * **Row count:** `1`

#### 2.4 Compute Volume Discount & Total Amount via WDL

1. Below the List rows action, click **+** -> search for **Compose** (Data Operation).
2. Rename to: `Compose_DiscountPct`.
3. In **Inputs**, switch to Expression (fx) tab and enter the following nested threshold formula:
   ```text
   if(greaterOrEquals(triggerBody()?['Quantity'], first(body('List_rows')?['value'])?['contoso_tier2threshold']), first(body('List_rows')?['value'])?['contoso_tier2discountpct'], if(greaterOrEquals(triggerBody()?['Quantity'], first(body('List_rows')?['value'])?['contoso_tier1threshold']), first(body('List_rows')?['value'])?['contoso_tier1discountpct'], 0.0))
   ```
   Click **Add**.

4. Click **+** -> search for **Compose** (Data Operation).
5. Rename to: `Compose_TotalAmount`.
6. In **Inputs**, switch to Expression (fx) tab and enter the mathematical total calculation:
   ```text
   mul(mul(first(body('List_rows')?['value'])?['contoso_basepriceusd'], triggerBody()?['Quantity']), sub(1.0, outputs('Compose_DiscountPct')))
   ```
   Click **Add**.
   *(Note: This formula calculates: `[Base Price] * [Quantity] * (1 - Discount Rate)`).*

#### 2.5 Provision Outlook Calendar Demo

1. Below the Compose actions, click **+** -> search for **Condition** (Control).
2. Condition:
   * Left: `triggerBody()?['MeetingRequested']`
   * Operator: `is equal to`
   * Right: `true`

##### Inside the "If yes" Branch:
1. Click **Add an action** -> search for **Office 365 Outlook** -> select **Create event (V4)**.
2. Configure event details:
   * **Calendar id:** Select `Calendar` (Default).
   * **Subject:** `Contoso Solution Architecture Demo: @{first(body('List_rows')?['value'])?['contoso_productname']}`
   * **Start time:** Expression: `addHours(addDays(utcNow(), 1), 5)` *(Tomorrow at 2:00 PM UTC)*
   * **End time:** Expression: `addMinutes(addHours(addDays(utcNow(), 1), 5), 30)` *(30-minute duration)*
   * **Required attendees:** `triggerBody()?['CustomerEmail']`
   * **Body:**
     ```html
     <p>Dear @{triggerBody()?['CustomerName']},</p>
     <p>Thank you for inquiring about <strong>@{first(body('List_rows')?['value'])?['contoso_productname']}</strong>.</p>
     <p>Our solution engineering team looks forward to demonstrating the architecture and reviewing your tailored quote.</p>
     ```
   * **Is online meeting:** Select `Yes`
   * **Online meeting provider:** Select `Teams for Business`

#### 2.6 Return Outputs to Copilot Studio

1. Outside the condition, click **+** -> select **Return value(s) to Copilot Studio**.
2. Configure 4 outputs:

| Output Type | Parameter Name | Expression / Value |
| :--- | :--- | :--- |
| **Number** | `SubtotalUSD` | `outputs('Compose_TotalAmount')` |
| **Number** | `DiscountAppliedPct` | `mul(outputs('Compose_DiscountPct'), 100)` |
| **Boolean**| `MeetingScheduled` | `triggerBody()?['MeetingRequested']` |
| **Text** | `ProductName` | `first(body('List_rows')?['value'])?['contoso_productname']` |

3. Click **Save** and verify status is **On**.

---

### Phase 3: Configure Copilot Studio Sales Agent Topics

In this phase, you will build the conversational sales topic that collects qualification requirements, invokes the pricing engine, and displays the quote.

#### 3.1 Create Topic: Sales Lead & Pricing Concierge

1. Open Copilot Studio: [`https://copilotstudio.microsoft.com/`](https://copilotstudio.microsoft.com/).
2. Open `Contoso Enterprise Operations Agent`.
3. In the left menu, click **Topics** -> **+ Add a topic** -> **From blank**.
4. Rename topic to: `Sales Lead & Pricing Concierge`.
5. Add **Trigger phrases**:
   * `I want to buy software`
   * `Get a price quote`
   * `Schedule sales demo`
   * `Pricing for enterprise copilot`
   * `Volume license pricing`

#### 3.2 Collect Product SKU Selection

1. Below Trigger node, click **+** -> select **Ask a question**.
2. **Question text:**
   ```text
   Welcome to Contoso Commercial Sales! Which enterprise solution are you looking to license?
   ```
3. **Identify:** Select **Multiple choice options**.
4. Add choices:
   * `PRD-COP-01 : Contoso AI Assistant Enterprise`
   * `PRD-DAT-02 : Contoso Dataverse Cloud Capacity`
   * `PRD-SEC-03 : Contoso Identity Defense Suite`
5. **Save response as:** Rename variable to `Topic.SelectedProduct`.
6. Add a **Set variable value** node:
   * Set `Topic.SelectedSKU` to: Switch to formula and extract SKU code:
     ```text
     If(Find("PRD-COP-01", Topic.SelectedProduct), "PRD-COP-01", If(Find("PRD-DAT-02", Topic.SelectedProduct), "PRD-DAT-02", "PRD-SEC-03"))
     ```

#### 3.3 Collect Quantity & Demo Preference

1. Below variable node, click **+** -> select **Ask a question**.
   * **Question text:** *"How many user licenses or units will your organization require?"*
   * **Identify:** Select **Number**.
   * **Save response as:** `Topic.OrderQty`.
2. Click **+** -> select **Ask a question**.
   * **Question text:** *"Would you like to schedule a 30-minute technical demo with our architecture team?"*
   * **Identify:** Select **Boolean (Yes/No)**.
   * **Save response as:** `Topic.WantDemo`.

#### 3.4 Call Sales Pricing Flow & Output Tailored Quote

1. Click **+** -> select **Call an action** -> choose `Sales_Pricing_Meeting_Flow`.
2. Map the inputs:
   * `SKU` <- `Topic.SelectedSKU`
   * `Quantity` <- `Topic.OrderQty`
   * `CustomerEmail` <- `System.User.Email` *(or `lead@contoso.com`)*
   * `CustomerName` <- `System.User.DisplayName` *(or `Commercial Lead`)*
   * `MeetingRequested` <- `Topic.WantDemo`
3. Below the action node, click **+** -> select **Send a message**.
4. Enter the formatted quote card message:

```text
📋 **Your Tailored Enterprise Quote**

* **Product:** {Topic.ProductName} ({Topic.SelectedSKU})
* **Order Volume:** {Topic.OrderQty} units
* **Volume Discount Applied:** {Topic.DiscountAppliedPct}% savings
* **Estimated Subtotal:** ${Topic.SubtotalUSD} USD

{If(Topic.MeetingScheduled, "📅 A calendar invitation with Microsoft Teams video details has been dispatched to your email address!", "If you decide you would like a live demo later, simply ask!")}
```

5. Click **Save** in the top-right corner.

---

### Phase 4: Hands-On Verification & Testing

#### 4.1 Test Case 1: Tier 2 Volume Discount Calculation
1. Open the **Test your agent** canvas.
2. Enter: `Get a price quote`
3. Select `PRD-COP-01 : Contoso AI Assistant Enterprise`.
4. When prompted for units, enter: `250`.
5. When asked for a demo, select: `Yes`.
6. **Execution Observation:**
   * 250 units exceeds the Tier 2 threshold (200 units), qualifying for a 20% discount.
   * Base Price: $120.00 * 250 = $30,000. 20% discount = $6,000 off -> Subtotal: $24,000 USD.
   * **Expected Output:**
     > "Estimated Subtotal: $24000 USD (20% savings). A calendar invitation with Microsoft Teams video details has been dispatched to your email address!"
   * Check your Outlook calendar -> verify the meeting appears tomorrow at 2:00 PM UTC with the Teams link.

---

### Phase 5: Troubleshooting Reference

| Issue | Root Cause | Fix |
| :--- | :--- | :--- |
| **WDL math error in Compose_TotalAmount** | Null returned from Dataverse for base price or quantity. | Ensure `first(body('List_rows')?['value'])?['contoso_basepriceusd']` is populated. Verify the OData filter matches an existing SKU. |
| **Meeting creation fails with "Invalid attendees"** | Email string is invalid or empty. | Provide a fallback email expression: `coalesce(triggerBody()?['CustomerEmail'], 'prospect@contoso.com')`. |
| **Discount rate displays as 0.2 instead of 20%** | Percentage multiplication missing in flow return. | In flow return action, multiply the decimal by 100: `mul(outputs('Compose_DiscountPct'), 100)`. |
