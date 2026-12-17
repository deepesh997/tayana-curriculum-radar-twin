# Concept Guide: Enterprise Approvals & Human-in-the-Loop Governance
## Topic 8: Straight-Through Processing vs. Human Review

---

### 1. The Enterprise Accounts Payable Workflow

In modern enterprise automation, AI models do not operate in a vacuum. High-performing automation architectures combine **Straight-Through Processing (STP)** for standard transactions with **Human-in-the-Loop (HITL)** workflows for exceptions and high-value approvals.

```
Incoming Supplier Invoice PDF
               │
               ▼
[ AI Builder Invoice Processing ]
               │
               ▼
    [ MATHEMATICAL & CONFIDENCE CHECK ]
    • Confidence >= 0.85?
    • Subtotal + Tax == Total?
               │
       ┌───────┴───────┐
      YES              NO
       │               │
       ▼               ▼
[ Amount <= $5,000? ]  [ Exception Review Card ]
       │
   ┌───┴───┐
  YES      NO
   │       │
   ▼       ▼
[ AUTO-APPROVED ]     [ MANAGER TEAMS APPROVAL CARD ]
Post to Dynamics 365  Wait for Manager "Approve" or "Reject"
```

---

### 2. Teams Adaptive Cards for Approvals

Adaptive Cards provide an interactive, structured message format natively rendered inside Microsoft Teams and Outlook. They allow managers to view invoice totals, vendor details, and approval buttons directly within their collaboration feed.

---

### 3. Best Practices for Approval Guardrails

* **Timeout Boundaries:** Configure appropriate timeout intervals on approval cards (e.g., escalate after 48 hours).
* **Audit Immutability:** Never rely solely on email notifications for compliance. Always log approver GUIDs, response strings, and timestamps in Dataverse.

---

### 📚 Ready to Build? Step-by-Step Hands-on Implementation
This concept guide provides the conceptual foundations and cognitive architecture. To construct the live cloud flow step-by-step with exact action parameters, WDL expressions, Adaptive Cards, and visual flow designer cards, open the companion:

👉 **[Implementation Plan: Hands-On 8](./implementation_plan.md)**
