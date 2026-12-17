# SAP & n8n Hands-On Assessment: Agentic Enterprise Automation
## Topic 2: Accounting Accruals Agent (Cloud ERP)
### *Concept Guide • Official SAP Discovery Center Specification (Process Code: AD.1.2)*

---

### 🏛️ Official SAP Reference & Discovery Center Attribution

> [!NOTE]
> **Official SAP Discovery Center Specification**
> * **Catalog Reference:** [SAP Discovery Center AI Agents & Assistants](https://discovery-center.cloud.sap/ai-assistants/)
> * **Official Agent Name:** **Accounting Accruals Agent (Cloud ERP)**
> * **Domain:** **Autonomous Finance**
> * **Process Code:** **AD.1.2**
> * **Type / Publisher:** SAP agent / **SAP SE**
> * **Works with / SAP Products:** SAP S/4HANA Cloud Public Edition, SAP S/4HANA Cloud Private Edition
> * **Official Catalog Value Proposition:** "Accelerate period-end close with the Accounting Accruals Agent that helps your teams post journal entries for accruals twice as fast." Automates journal entry preparation, calculation algorithms, and G/L balance verification for purchase order accruals and manual recurring service accruals.

---

### 1. Executive Summary & Architecture Context

During financial period-end close (month-end, quarter-end, year-end), General Ledger (G/L) accountants face extreme time pressure to identify expenses incurred for which no supplier invoice has yet been received. In accounting practice, these are known as **Accruals**:
* **Purchase Order (PO) Accruals:** Goods or services delivered by a vendor (Goods Receipt posted in `MIGO`), but the invoice has not yet been processed in Accounts Payable (`MIRO`).
* **Manual / Recurring Accruals:** Ongoing expenses like software subscriptions, utility contracts, legal retainers, and consulting services recognized pro-rata over time.

Historically, finance teams spend days running manual reports, downloading Excel spreadsheets, calculating linear daily/monthly allocations, and keying in journal entries via SAP GUI transaction `FB50` or `FBS1` (with reversal on the first day of the subsequent period).

The **Accounting Accruals Agent (AD.1.2)** transforms this process into a supervised autonomous workflow:
1. **The Brain (Joule Studio / AI Agent):** Accepts natural language commands from accountants (*"Calculate and prepare September accruals for Cost Center 10101101"* or *"Show unbilled service accruals for vendor Siemens"*), validates the accounting period, and checks policy thresholds.
2. **The Hands (n8n Execution Engine):** Queries unbilled PO line items and active contract schedules from SAP S/4HANA OData services (`API_PURCHASEORDER_PROCESS_SRV` and `API_JOURNALENTRY_SRV`), computes the exact accrual amount using linear allocation algorithms, validates debit/credit G/L accounts, pauses for supervisor review if the amount exceeds corporate thresholds (e.g., $\ge \$5,000$), and posts or stages the journal entry.

```mermaid
graph TD
    User["G/L Accountant / Finance Manager"] -->|Prompt: Prepare Period-End Accruals| Joule["Joule Studio / Accruals Agent (Brain)"]
    Joule -->|Period, Company Code, Cost Center| Schema["OpenAPI 3.0 Webhook Contract"]
    Schema -->|POST /webhook/sap-accruals-agent| n8n["n8n Workflow Execution Pipeline (Hands)"]

    subgraph n8n Pipeline ["n8n Deterministic Accrual Engine"]
        n8n --> Validate["Sanitize Period, Company Code & Threshold"]
        Validate --> FetchPO["S/4HANA OData: Query Unbilled Goods Receipts"]
        FetchPO --> CalcEngine["Code Node: Calculate Linear Monthly Accrual"]
        CalcEngine --> Threshold{"Accrual Amount >= Threshold?"}
        Threshold -->|>= $5,000: High Value| HITL["Task Center / Teams Approval Card"]
        Threshold -->|< $5,000: Auto-Approved| StagePost["Format S/4HANA Journal Entry"]
        HITL -->|Approved| StagePost
        StagePost --> PostOData["S/4HANA OData: Post via API_JOURNALENTRY_SRV"]
    end

    PostOData -->|Return Journal Doc # + Summary| Joule
    Joule -->|Natural Language Confirmation + Audit Card| User
```

---

### 2. Learning Objectives

By completing this hands-on assessment, trainees will be able to:
1. **Explain** the business mechanics of period-end accruals in SAP S/4HANA (PO Accruals vs. Manual Accruals, Debit Expense vs. Credit Accrued Liabilities).
2. **Design** an n8n webhook workflow exposing an OpenAPI 3.0 contract for period-end accrual calculations.
3. **Execute** authenticated multi-entity queries against SAP S/4HANA OData services (`API_PURCHASEORDER_PROCESS_SRV` and `API_JOURNALENTRY_SRV`).
4. **Implement** deterministic financial calculations (pro-rata daily allocation, GR/IR clearing reconciliation) inside an n8n JavaScript Code node.
5. **Enforce** financial governance using threshold-based Human-in-the-Loop (HITL) approval gates before posting to the general ledger.
6. **Construct** standard S/4HANA Journal Entry payload structures (`Header`, `Item`, `AccountAssignment`, `ReversalDate`).

---

### 3. SAP Financial Data Model for Accruals

In SAP S/4HANA Cloud, accrual accounting touches the following core structures:

| Technical Object | OData Entity / Field | Description & Purpose |
| :--- | :--- | :--- |
| **PO Line Entity** | `API_PURCHASEORDER_PROCESS_SRV`<br>`A_PurchaseOrderItem` | Identifies delivered quantities where `DeliveredQuantity > InvoicedQuantity`. |
| **Journal Entry Header** | `API_JOURNALENTRY_SRV`<br>`A_JournalEntryCreateRequest` | Document Header: Company Code (`1010`), Document Type (`SA` - G/L Account Document), Posting Date, Document Date. |
| **Debit Line (Expense)** | G/L Account `61000000` (e.g., Consulting / Operating Expense) | Records the expense in the current financial period against the responsible Cost Center. |
| **Credit Line (Accrual)** | G/L Account `21100000` (Accrued Liabilities / GR/IR) | Records the offsetting temporary liability account. |
| **Reversal Parameters** | `ReverseDocumentDate`, `ReversalReason` (`01` - Accrual Reversal) | Ensures the entry automatically reverses on the 1st day of the next fiscal period. |

---

### 4. n8n Node Topology for the Accruals Agent

```text
[Node 1: Webhook Trigger] (POST /webhook/sap-accruals-agent)
           │
           ▼
[Node 2: Sanitize Input] (Period, Fiscal Year, Company Code, Max Threshold)
           │
           ▼
[Node 3: Fetch Unbilled Deliveries] (HTTP Request to S/4HANA Purchase Order OData)
           │
           ▼
[Node 4: Accrual Allocation Engine] (JavaScript Code Node: Compute Quantities & Amounts)
           │
           ▼
[Node 5: Threshold Evaluation] (IF Node: Amount >= $5,000?)
     ├── [True: High-Risk]  ──> [Node 6A: Wait for Teams / Task Center Approval] ──┐
     └── [False: Low-Risk]  ──> [Node 6B: Direct Auto-Approval Path] ──────────────┤
                                                                                   │
                                                                                   ▼
[Node 7: Post Journal Entry to S/4HANA] (HTTP Request POST API_JOURNALENTRY_SRV)
           │
           ▼
[Node 8: Format Markdown Card & Respond to Webhook] (Return HTTP 200 OK)
```

---

### 5. Enterprise Governance & Zero-Hallucination Guardrails

1. **Deterministic Financial Math:** The AI Agent never guesses accrual amounts. Every penny is calculated in n8n as:
   $$\text{Accrual Amount} = (\text{Delivered Quantity} - \text{Invoiced Quantity}) \times \text{PO Net Price}$$
2. **Reversal Automation:** Every posted accrual must specify a valid reversal date (1st day of next period) to prevent permanent balance sheet distortion.
3. **Audit Trail:** Each posted document writes the initiating user's email into the document header text field (`BKTXT`).
