# Lesson 8: Procurement & Purchase Request Copilot
## Concept Guide • Topic 8: Procurement & Purchase Request Copilot

---

### Architectural Overview
Enterprise procurement governance requires strict coordination across relational financial databases and human sign-offs. The **Procurement Copilot** prevents rogue spend by enforcing automated pre-checks before generating any purchase order.

```mermaid
sequenceDiagram
    autonumber
    actor Employee as Requisitioner
    participant Copilot as Copilot Procurement Agent
    participant Flow as Power Automate Procurement Engine
    participant DV as Dataverse (Budgets, Vendors, POs)
    participant Approver as Department Approver (Teams)

    Employee->>Copilot: "I want to create a purchase requisition"
    Copilot->>Employee: Displays procurement_purchase_order_card.json
    Employee->>Copilot: Submits (CC-1010, VEN-001, $4,860.00)
    Copilot->>Flow: Validate & Process Requisition
    rect rgb(240, 248, 255)
        Flow->>DV: Check Cost Center CC-1010 Available Budget
        DV-->>Flow: Available: $230,000.00 (Sufficient)
        Flow->>DV: Check Vendor VEN-001 Compliance Status
        DV-->>Flow: Status: "Compliant" (Approved)
        Flow->>DV: Insert Purchase Order Record (Status: "Pending Approval")
        Flow->>Approver: Post Actionable Teams Approval Card ($4,860.00)
        Approver-->>Flow: Approver Signs Off ("Approved")
        Flow->>DV: Commit Spend (Available Budget -= $4,860.00)
        Flow->>DV: Update PO Status -> "Approved & Dispatched"
    end
    Flow-->>Copilot: Return { PONumber: "PO-2026-1049", Status: "Approved" }
    Copilot->>Employee: Displays PO Approval Confirmation Card
```

---

### Key Technical Concepts

#### 1. Atomic Financial Ledger Transactions
To maintain budget integrity, when an approval is granted:
* `CommittedSpend` is incremented by the PO total.
* `AvailableBudget` is recalculated: `AvailableBudget = AllocatedBudget - CommittedSpend - ActualSpend`.
These calculations occur inside Power Automate using mathematical expressions before updating Dataverse.

#### 2. Tiered Escalation Matrix
```text
If Amount <= 5000 -> Approver = Department Manager
Else if Amount <= 25000 -> Approver = Department Director
Else -> Approver = VP of Finance
```
