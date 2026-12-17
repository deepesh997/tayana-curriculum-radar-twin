# SAP & n8n Hands-On Assessment: Agentic Enterprise Automation
## Topic 3: Accounts Receivable Orchestration Agent
### *Concept Guide • Official SAP Discovery Center Specification (Process Code: AD.1.5)*

---

### 🏛️ Official SAP Reference & Discovery Center Attribution

> [!NOTE]
> **Official SAP Discovery Center Specification**
> * **Catalog Reference:** [SAP Discovery Center AI Agents & Assistants](https://discovery-center.cloud.sap/ai-assistants/)
> * **Official Agent Name:** **Accounts Receivable Orchestration Agent**
> * **Domain:** **Autonomous Finance**
> * **Process Code:** **AD.1.5**
> * **Type / Publisher:** SAP agent / **SAP SE**
> * **Works with / SAP Products:** SAP S/4HANA Cloud Public Edition, SAP S/4HANA Cloud Private Edition, SAP S/4HANA
> * **Official Catalog Purpose:** Coordinates specialized Accounts Receivable sub-agents—specifically an **AR Dispute Management Agent** (identifying customer deductions and pricing disputes) and a **Cash Collection & Open Item Agent** (automating payment reminders, overdue aging analysis, and dunning workflows).

---

### 1. Executive Summary & Architecture Context

In enterprise credit and collections management, Accounts Receivable (AR) specialists manage thousands of outstanding customer invoices. When customers withhold payment, it is typically due to:
* Pricing discrepancies or unapplied discounts.
* Missing delivery documentation (Proof of Delivery - POD).
* Short-shipments or damaged freight claims.
* Confusion regarding credit memos or partial payments.

Manually reviewing customer line items (`FBL5N`), checking dunning levels (`F150`), calculating aging buckets ($0-30$, $31-60$, $61-90$, $>90$ days), and drafting collection notices slows cash flow and inflates **Days Sales Outstanding (DSO)**.

The **Accounts Receivable Orchestration Agent (AD.1.5)** pairs **Joule Studio / AI Agent** (the **Brain**) with **n8n** (the **Hands**) to automate customer account reviews, detect short-payments, trigger dispute workflows, and generate customized dunning reminders.

```mermaid
graph TD
    User["Credit Controller / AR Collector"] -->|Prompt: Analyze Customer Overdue Open Items| Joule["Joule Studio / AR Supervisor Agent (Brain)"]
    Joule -->|Customer ID, Company Code, Aging Threshold| Schema["OpenAPI 3.0 Webhook Contract"]
    Schema -->|POST /webhook/sap-ar-orchestration| n8n["n8n Workflow Execution Pipeline (Hands)"]

    subgraph n8n Pipeline ["n8n Deterministic AR Pipeline"]
        n8n --> Validate["Sanitize Customer ID, Company Code, Dunning Level"]
        Validate --> ODataCustomer["S/4HANA OData: Query Customer Master (API_BUSINESS_PARTNER)"]
        ODataCustomer --> ODataOpenItems["S/4HANA OData: Fetch Open Line Items (API_OPERATIONALDOCUMENTITEM_SRV)"]
        ODataOpenItems --> CodeNode["Code Node: Aging Analysis, Deduction Triage & Dunning Calculator"]
        CodeNode --> Decision{"Dispute Case or Overdue Notice?"}
        Decision -->|Active Dispute| DisputeCard["Format Dispute Investigation Card"]
        Decision -->|Overdue Dunning| DunningCard["Generate Payment Reminder & Email Draft"]
        DisputeCard --> ResponseNode["Respond to Webhook (200 OK)"]
        DunningCard --> ResponseNode
    end

    ResponseNode -->|Return JSON Payload + Formatted Card| Joule
    Joule -->|Natural Language Summary + Actionable Card| User
```

---

### 2. Learning Objectives

By completing this hands-on assessment, trainees will be able to:
1. **Understand** the business architecture of the SAP Discovery Center `AD.1.5` Accounts Receivable Orchestration framework.
2. **Design** an n8n webhook workflow exposing an OpenAPI 3.0 interface for customer credit and AR inquiry handling.
3. **Query** SAP S/4HANA OData services (`API_BUSINESS_PARTNER` and `API_OPERATIONALDOCUMENTITEM_SRV`) for customer master data and open accounting items.
4. **Implement** deterministic financial aging classification ($0-30$, $31-60$, $61-90$, $>90$ days) and short-payment deduction triage in an n8n JavaScript Code node.
5. **Construct** automated customer dunning notices and dispute investigation summaries for conversational consumption in Joule Studio.

---

### 3. SAP Financial Data Model for Accounts Receivable

| Technical Object | OData Entity / Field | Description & Purpose |
| :--- | :--- | :--- |
| **Customer Master** | `API_BUSINESS_PARTNER`<br>`A_Customer` | Customer ID (`1000001`), Customer Name, Credit Limit, Payment Terms, Credit Block status. |
| **Open Item Entity** | `API_OPERATIONALDOCUMENTITEM_SRV`<br>`A_OperationalDocumentItem` | Customer line items: Accounting Document, Fiscal Year, Document Date, Net Due Date, Amount in Local Currency, Clearing Status (`Open` vs `Cleared`). |
| **Dunning & Block** | `DunningLevel`, `PaymentBlockingReason` | Indicates whether the customer has received Level 1, 2, or 3 reminders, or if an item is locked under formal dispute. |

---

### 4. n8n Node Topology for AR Orchestration

```text
[Node 1: Webhook Trigger] (POST /webhook/sap-ar-orchestration)
           │
           ▼
[Node 2: Sanitize Input] (Customer ID, Company Code, Include Disputes Flag)
           │
           ▼
[Node 3: Fetch Customer Master] (HTTP Request to S/4HANA API_BUSINESS_PARTNER)
           │
           ▼
[Node 4: Fetch Customer Open Items] (HTTP Request to S/4HANA Open Items OData)
           │
           ▼
[Node 5: Code Node: AR Aging & Dispute Engine] (Compute Overdue Buckets & Variances)
           │
           ▼
[Node 6: IF Node: Overdue Balance Detected?]
     ├── True  ──> [Node 7A: Generate Dunning & Action Notice Card] ──┐
     └── False ──> [Node 7B: Format Healthy Account Card] ───────────┤
                                                                     │
                                                                     ▼
                                                   [Node 8: Respond to Webhook]
```

---

### 5. Enterprise Guardrails & Zero-Hallucination Constraints

1. **Strict Balance Reconciliation:** Total customer open balance must equal the exact mathematical sum of all unpaid line items extracted from S/4HANA:
   $$\text{Total Open Balance} = \sum (\text{Unpaid Debit Invoices}) - \sum (\text{Unapplied Credit Memos})$$
2. **Dunning Legal Compliance:** Dunning notices are strictly generated according to SAP standard payment terms and grace periods without arbitrary model alterations.
3. **Role-Based Tenant Isolation:** Access to customer financial aging is guarded by BTP Destination authorizations to prevent unauthorized visibility into credit exposure.
