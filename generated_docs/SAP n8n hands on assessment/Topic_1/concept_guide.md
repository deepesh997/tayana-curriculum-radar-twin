# SAP & n8n Hands-On Assessment: Agentic Enterprise Automation
## Topic 1: Accounts Payable Orchestration Agent (Cloud ERP)
### *Concept Guide • Official SAP Discovery Center Specification (Process Code: AD.1.4)*

---

### 🏛️ Official SAP Reference & Discovery Center Attribution

> [!NOTE]
> **Official SAP Discovery Center Specification**
> * **Catalog Reference:** [SAP Discovery Center AI Agents & Assistants](https://discovery-center.cloud.sap/ai-assistants/)
> * **Official Agent Name:** **Accounts Payable Orchestration Agent (Cloud ERP)**
> * **Domain:** **Autonomous Finance**
> * **Process Code:** **AD.1.4**
> * **Type / Publisher:** SAP agent / **SAP SE**
> * **Works with / SAP Products:** SAP S/4HANA Cloud Public Edition, SAP S/4HANA Cloud Private Edition
> * **Official Catalog Purpose:** Coordinates specialized sub-agents within the Accounts Payable Assistant—specifically a **Payment Inquiry Handling Agent** (for internal/external supplier inquiries) and an **Invoice Discrepancy Matching Agent** (for 3-way matching and payment block triage).

---

### 1. Executive Summary & Architecture Context

In modern enterprise finance, Accounts Payable (AP) departments are overwhelmed by routine inquiries from suppliers and internal budget owners:
* *"Has invoice 5105600123 been scheduled for payment?"*
* *"Why is our invoice on payment block?"*
* *"Is there a price or quantity variance between PO 4500010928 and the supplier invoice?"*

Traditionally, AP clerks must manually open transactions like `MIR4`, `FB03`, or `FBL1N`, check payment block codes (`R`, `ZL`), inspect Goods Receipt postings (`MIGO`), and draft email responses.

The **Accounts Payable Orchestration Agent (AD.1.4)** automates this end-to-end. By combining **Joule Studio / AI Agent** as the conversational supervisor with **n8n** as the deterministic SAP execution pipeline, inquiries are resolved in sub-seconds with zero hallucination.

```mermaid
graph TD
    User["Supplier / Internal Buyer"] -->|Natural Language Inquiry| Joule["Joule Studio / AP Supervisor Agent (Brain)"]
    Joule -->|Intent: Payment Inquiry / Discrepancy| Schema["OpenAPI 3.0 Webhook Contract"]
    Schema -->|POST /webhook/sap-ap-orchestration| n8n["n8n Workflow Automation Canvas (Hands)"]
    
    subgraph n8n Pipeline ["n8n Deterministic AP Pipeline"]
        n8n --> Validate["Input Validator (Sanitize Invoice #, Vendor ID, Year)"]
        Validate --> ODataInvoice["S/4HANA OData: Query A_SupplierInvoice"]
        ODataInvoice --> ODataPO["S/4HANA OData: Query Linked A_PurchaseOrder & GR"]
        ODataPO --> CodeNode["Code Node: 3-Way Match & Payment Block Evaluator"]
        CodeNode --> Decision{"Discrepancy / Block?"}
        Decision -->|Clean / Paid| CardGen["Format Settlement Schedule Card"]
        Decision -->|Blocked / Variance| Escalation["HITL Alert (Teams / Task Center Card)"]
        Escalation --> CardGen
    end

    CardGen -->|Return 200 OK + JSON Payload| Joule
    Joule -->|Natural Language Response + Actionable Card| User
```

---

### 2. Learning Objectives

By completing this hands-on assessment, trainees will be able to:
1. **Understand** the functional scope of the SAP Discovery Center `AD.1.4` Accounts Payable Orchestration architecture.
2. **Design** an n8n webhook workflow that accepts conversational parameters (Invoice Number, Fiscal Year, Supplier ID).
3. **Execute** authenticated OData queries against SAP S/4HANA service `API_SUPPLIERINVOICE_PROCESS_SRV`.
4. **Implement** deterministic 3-way matching logic (comparing Invoiced Quantity/Price vs. PO vs. Goods Receipt).
5. **Evaluate** technical SAP payment block indicators (`ZL`, `R`, `A`, `B`) and translate them into actionable business explanations.
6. **Package** output payloads into structured JSON and Markdown cards for Joule Studio consumption.

---

### 3. SAP Data Architecture: Supplier Invoices (`API_SUPPLIERINVOICE_PROCESS_SRV`)

SAP S/4HANA manages Accounts Payable supplier invoices through the following core entities:

| Entity Set | Business Purpose | Key Technical Fields |
| :--- | :--- | :--- |
| `A_SupplierInvoice` | Invoice Header details | `SupplierInvoice`, `FiscalYear`, `InvoicingParty`, `DocumentDate`, `PostingDate`, `InvoiceGrossAmount`, `DocumentCurrency`, `PaymentTerms`, `DueCalculationBaseDate`, `PaymentBlockingReason` |
| `A_SupplierInvoiceItemPurOrd` | PO Reference Line Items | `PurchaseOrder`, `PurchaseOrderItem`, `SupplierInvoiceItem`, `QuantityInPurchaseOrderUnit`, `SupplierInvoiceItemAmount` |
| `A_PurchaseOrderItem` | PO Benchmark Line Items | `OrderQuantity`, `NetPriceAmount`, `GoodsReceiptIsExpected`, `IsCompletelyDelivered` |

#### Technical SAP Payment Block Codes
* `R`: **Invoice Verification Block** (Automated block triggered when invoice amount exceeds PO net price tolerance or GR quantity).
* `ZL`: **Manual Payment Block** (Treasury or AP supervisor hold).
* `A`: **Blocked for Payment via Payment Schedule**.
* *Blank / Empty:* **Released for Payment** (Scheduled based on Payment Terms, e.g., `NT30` = Net 30 days).

---

### 4. n8n Node Topology for AP Orchestration

The Topic 1 workflow uses a production 7-node pipeline:

```text
[1. Webhook Trigger] (POST /webhook/sap-ap-orchestration)
         │
         ▼
[2. Sanitize & Validate] (Normalize Supplier Invoice #, Fiscal Year)
         │
         ▼
[3. S/4HANA OData Query] (GET A_SupplierInvoice with $expand=to_SuplrInvcItemPurOrd)
         │
         ▼
[4. S/4HANA PO/GR Check] (GET A_PurchaseOrderItem for 3-way match verification)
         │
         ▼
[5. Code Node: AP Evaluator] (Compute Variance, Due Date, Payment Status, Clearance)
         │
         ▼
[6. IF Node: Status Branching]
    ├── [Clean / Released] ────> [Format Approval Card] ───┐
    └── [Blocked / Variance] ──> [Format Alert Card] ──────┤
                                                           ▼
                                            [7. Respond to Webhook]
```

---

### 5. Zero-Hallucination & Enterprise Governance Guardrails

1. **Deterministic Calculations:** Never allow the LLM to calculate settlement dates or discount percentages. The Code node in n8n parses the `DueCalculationBaseDate` and `PaymentTerms` using exact calendar arithmetic.
2. **Access Control & Tenant Isolation:** All OData requests are routed through SAP BTP Destinations enforcing Principal Propagation or dedicated Technical User credentials.
3. **Audit Compliance:** Every inquiry logs requestor identity, timestamp, and query parameters to satisfy SOX internal audit mandates.
