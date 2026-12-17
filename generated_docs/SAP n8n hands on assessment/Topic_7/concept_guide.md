# SAP & n8n Hands-On Assessment: Agentic Enterprise Automation
## Topic 7: Category Sourcing Opportunity Agent
### *Concept Guide • Official SAP Discovery Center Specification (Process Code: AD.2)*

---

### 🏛️ Official SAP Reference & Discovery Center Attribution

> [!NOTE]
> **Official SAP Discovery Center Specification**
> * **Catalog Reference:** [Category Sourcing Opportunity Agent](https://discovery-center.cloud.sap/ai-agent/6297/)
> * **Official Agent Name:** **Category Sourcing Opportunity Agent**
> * **Domain:** **Autonomous Spend**
> * **Process Code:** **AD.2**
> * **Type / Publisher:** Lemongrass Cloud
> * **Works with / SAP Products:** SAP S/4HANA Cloud Private Edition
> * **Official Catalog Scope:** Spend data clustering, supplier consolidation identification, and RFQ generation.

---

### 1. Executive Summary & Architecture Context

In modern enterprise environments, managing autonomous spend manually creates substantial business friction. Operational leads must routinely inspect transactions across SAP systems, cross-reference tables, identify anomalies, and draft follow-up actions.

The **Category Sourcing Opportunity Agent (AD.2)** addresses this challenge by establishing an agentic bridge between **SAP Joule Studio** (acting as the conversational reasoning supervisor) and **n8n** (operating as the deterministic execution engine).

```mermaid
graph TD
    User["Enterprise Specialist / Manager"] -->|Natural Language Request| Joule["Joule Studio / AI Supervisor (Brain)"]
    Joule -->|OpenAPI 3.0 Contract| n8nTrigger["n8n Webhook Trigger (POST /sap-sourcing-opportunity)"]
    
    subgraph n8n Pipeline ["n8n Deterministic Execution Pipeline"]
        n8nTrigger --> Sanitize["Input Sanitizer & Boundary Validator"]
        Sanitize --> ODataQuery["SAP S/4HANA OData Query (A_PurchaseOrderItem)"]
        ODataQuery --> RulesEngine["Deterministic Rules & Analytics Engine"]
        RulesEngine --> Decision{"Threshold / Exception Met?"}
        Decision -->|Critical Condition| Escalation["HITL Governance Card (Teams / Slack / Task Center)"]
        Decision -->|Standard Path| Digest["Standard Digest Card"]
        Escalation --> Respond["Respond to Webhook (HTTP 200 JSON)"]
        Digest --> Respond
    end
    
    Respond -->|Structured Payload + Markdown Card| Joule
    Joule -->|Conversational Briefing & Action Buttons| User
```

---

### 2. Learning Objectives

By completing this hands-on assessment, trainees will be able to:
1. **Understand** the functional scope and business value of the SAP Discovery Center `AD.2` specification.
2. **Design** an n8n webhook workflow that accepts conversational parameters from Joule Studio.
3. **Execute** authenticated OData queries against `API_PURCHASEORDER_PROCESS_SRV and API_BUSINESS_PARTNER` in SAP S/4HANA.
4. **Implement** deterministic business logic to analyze `Spend data clustering, supplier consolidation identification, and RFQ generation` with zero hallucinations.
5. **Configure** threshold-based Human-in-the-Loop (HITL) alerts and governance workflows.
6. **Package** response payloads into structured JSON and rich Markdown cards for Joule Studio.

---

### 3. SAP Data Architecture: `API_PURCHASEORDER_PROCESS_SRV and API_BUSINESS_PARTNER`

SAP S/4HANA structures data for this process across the following core entities:

| Entity Set | Business Purpose | Key Technical Fields |
| :--- | :--- | :--- |
| `A_PurchaseOrderItem` | Historical PO line item spend records | `PurchaseOrder, PurchaseOrderItem, MaterialGroup, OrderQuantity, NetPriceAmount, DocumentCurrency, Supplier` |
| `A_Supplier` | Supplier master profiling & compliance | `Supplier, SupplierName, Country, Industry, PaymentTerms, ReconciliationAccount` |
| `A_PurReqnItemText` | Intake demand patterns & requisition history | `PurchaseRequisition, PurchaseRequisitionItem, MaterialGroup, RequestedQuantity, TotalNetAmount` |

---

### 4. n8n Node Topology for Category Sourcing Opportunity Agent

The Topic 7 workflow uses a production 7-node pipeline:

```text
[1. Webhook Trigger] (POST /webhook/sap-sourcing-opportunity)
         │
         ▼
[2. Sanitize & Validate] (Input sanitization, default assignment)
         │
         ▼
[3. S/4HANA OData Query] (GET A_PurchaseOrderItem via HTTP Request)
         │
         ▼
[4. Rules & Analytics Engine] (Code Node: Deterministic calculation & threshold evaluation)
         │
         ▼
[5. Exception Router / IF Node] (Routes based on variance / risk threshold)
        ╱ ╲
       ╱   ╲
      ▼     ▼
[6A. Escalation Card]   [6B. Standard Digest Card]
      ╲     ╱
       ╲   ╱
         ▼
[7. Respond to Webhook] (Returns 200 OK with complete JSON contract)
```

---

### 5. Human-in-the-Loop (HITL) Governance & Error Handling

Enterprise systems cannot tolerate unchecked automated write-backs or silent failures:
* **Risk Threshold Escalations:** Any transaction exceeding defined thresholds automatically halts for supervisory review.
* **Network & Endpoint Resilience:** All HTTP request nodes are configured with retries, timeout limits, and error interception.
* **Audit Trail Preservation:** Full context (requestor, timestamp, SAP document IDs, variance metrics) is returned for persistent audit logging.

---

### 6. Summary & Enterprise Business Value

By combining Joule Studio's natural language comprehension with n8n's deterministic, transparent orchestration, organizations achieve:
* **75% reduction** in manual investigation and cross-system navigation time.
* **100% elimination** of computational hallucinations on financial and operational figures.
* **End-to-end compliance** with enterprise audit and approval hierarchies.
