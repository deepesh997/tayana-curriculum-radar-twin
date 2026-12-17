# SAP & n8n Hands-On Assessment: Agentic Enterprise Automation
## Topic 4: AP Exception Agent
### *Concept Guide • Official SAP Discovery Center Specification (Process Code: AD.1.2)*

---

### 🏛️ Official SAP Reference & Discovery Center Attribution

> [!NOTE]
> **Official SAP Discovery Center Specification**
> * **Catalog Reference:** [SAP Discovery Center AI Agents & Assistants](https://discovery-center.cloud.sap/ai-assistants/)
> * **Official Agent Name:** **AP Exception Agent**
> * **Domain:** **Autonomous Finance**
> * **Process Code:** **AD.1.2**
> * **Type / Publisher:** Partner agent / **T-Systems & SAP**
> * **Works with / SAP Products:** SAP S/4HANA Cloud, Financial Management, Accounting and Financial Close
> * **Official Catalog Purpose:** Automates root-cause classification and exception routing for blocked accounts payable invoices. Specializes in detecting early-payment cash discount expiration risks, price/quantity tolerance violations, and missing tax/GR references, autonomously recommending remediation actions before late fees are incurred.

---

### 1. Executive Summary & Architecture Context

In enterprise invoice verification, blocked invoices create two major financial risks:
1. **Lost Early-Payment Discounts:** Invoices offering $2\%$ or $3\%$ cash discounts if paid within 10 days often sit blocked in AP queues until the discount window expires, costing corporations millions annually.
2. **Operational Backlogs:** Accounts Payable clerks spend hours investigating why an invoice failed automated verification (`MRBR`), navigating between Purchase Orders, Goods Receipts, and Quality Inspection holds.

The **AP Exception Agent (AD.1.2)** resolves this by combining an AI supervisor with a high-throughput n8n execution pipeline:
* **The Brain (Joule Studio / AI Agent):** Interprets exception alerts, prioritizes invoices by cash discount urgency and dollar value, and provides clerks with natural-language triage summaries.
* **The Hands (n8n Execution Engine):** Continuously scans S/4HANA for blocked supplier invoices (`API_SUPPLIERINVOICE_PROCESS_SRV`), classifies the exact exception category (e.g., Price Variance, Missing GR, Tax Discrepancy), calculates days remaining until cash discount expiration, and dispatches automated Slack/Teams alerts or prepares one-click release proposals.

```mermaid
graph TD
    Trigger["Cron Schedule / Event Mesh: Blocked Invoice Detected"] --> n8n["n8n Workflow Execution Pipeline (Hands)"]
    
    subgraph n8n Pipeline ["n8n AP Exception Triage Engine"]
        n8n --> FetchBlocked["S/4HANA OData: Fetch Blocked Invoices (PaymentBlockingReason != '')"]
        FetchBlocked --> RootCause["Code Node: Analyze Tolerance, Tax, Cash Discount Window"]
        RootCause --> Priority{"Expiring Cash Discount (< 48 hrs)?"}
        Priority -->|Urgent: Expiring Discount| Escalation["Urgent Teams / Slack Notification Card"]
        Priority -->|Standard Variance| AutoProposal["Prepare S/4HANA MRBR Release Proposal"]
        Escalation --> FormatCard["Format Actionable Exception Card"]
        AutoProposal --> FormatCard
    end

    FormatCard -->|Webhook / Joule Studio Response| Joule["Joule Studio / AP Assistant (Brain)"]
    Joule -->|Actionable Summary + One-Click Release Options| APClerk["AP Clerk / Finance Supervisor"]
```

---

### 2. Learning Objectives

By completing this hands-on assessment, trainees will be able to:
1. **Understand** the business impact of AP exceptions, payment blocking reasons (`R`, `P`, `Q`), and cash discount optimization in SAP S/4HANA.
2. **Design** an event-driven and scheduled n8n workflow monitoring blocked invoice queues.
3. **Execute** multi-parameter OData queries against `API_SUPPLIERINVOICE_PROCESS_SRV` filtering for payment blocks.
4. **Implement** automated cash discount expiration tracking and root-cause classification in JavaScript.
5. **Construct** interactive Slack / Teams / Joule Studio escalation cards with actionable resolution buttons (e.g., Request Credit Memo, Release Invoice, Remind Warehouse for GR).

---

### 3. SAP Financial Data Model for AP Exceptions

| Technical Field | Business Significance | Exception Triage Rule |
| :--- | :--- | :--- |
| `PaymentBlockingReason` | Technical block code (`R`, `ZL`, `P`, `Q`) | `R` = Tolerance Variance, `P` = Price Hold, `Q` = Quantity Hold |
| `DueCalculationBaseDate` | Baseline date for payment term calculations | Used to compute cash discount windows: `CashDiscount1Days`, `CashDiscount2Days` |
| `CashDiscount1Percent` | Early-payment discount percentage | e.g. $2.0\%$ discount if paid within 10 days |
| `InvoiceGrossAmount` | Total invoice value | Used with discount percentage to calculate potential cash savings at risk |

---

### 4. n8n Node Topology for AP Exception Agent

```text
[Node 1: Webhook / Schedule Trigger]
           │
           ▼
[Node 2: Sanitize Scope] (Company Code, Max Lookback Days, Discount Urgency Filter)
           │
           ▼
[Node 3: Fetch Blocked Invoices] (HTTP Request to S/4HANA API_SUPPLIERINVOICE_PROCESS_SRV)
           │
           ▼
[Node 4: Code Node: Exception Triage & Discount Calculator]
           │
           ▼
[Node 5: IF Node: Urgent Discount at Risk (< 48 Hours)?]
     ├── True: Urgent Alert ──> [Node 6A: Format Urgent Escalation Card] ──┐
     └── False: Standard    ──> [Node 6B: Format Exception Digest Card] ────┤
                                                                            │
                                                                            ▼
                                                           [Node 7: Respond to Webhook]
```

---

### 5. Enterprise Governance & Cash Optimization Guardrails

1. **Discount Loss Prevention:** Invoices with cash discount values $> €500$ expiring within 48 hours are automatically elevated to Critical severity.
2. **Zero-Hallucination Root Cause:** The agent cites the exact SAP field discrepancy (e.g., *"Line 10 unit price €750.00 vs PO price €725.00 exceeds Company Code tolerance €10.00"*).
3. **Role-Based Release Limits:** While the agent can recommend unblocking an invoice, execution of `MRBR` release transactions requires supervisor authentication.
