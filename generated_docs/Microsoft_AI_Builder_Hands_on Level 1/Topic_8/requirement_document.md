# Requirement Document: Microsoft AI Builder Hands-On Course
## Topic 8: Automated Invoice Approval Workflow

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 8 - Automated Invoice Approval Workflow |
| **Course** | Microsoft AI Builder Hands-on for Power Automate - Level 1 |
| **Target Audience** | Business Automation Engineer / Citizen Developer / Functional Consultant |
| **Version** | 1.0 |
| **Status** | Approved |
| **Release Date** | September 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
Combine the prebuilt **AI Builder Invoice Processing model** with **Power Automate Approvals** and **Microsoft Teams Adaptive Cards** to build an enterprise-grade Accounts Payable approval workflow. Automatically validate extraction confidence, check invoice math, fast-track standard invoices ($\le \$5,000$), and route high-value invoices ($> \$5,000$) to department managers for review and approval.

#### 2.2 Learning Scope
* **In Scope:**
  * Automated email ingestion of PDF invoices from suppliers.
  * Extracting invoice metadata using AI Builder Invoice Processing.
  * Implementing a mathematical validation check (`Subtotal + Tax = Total`).
  * Creating a conditional approval threshold ($> \$5,000$).
  * Dispatching an interactive **Teams Adaptive Card with Approval Actions** to department managers.
  * Handling manager response (`Approve` / `Reject`) and recording audit logs in Dataverse.
  * Sending confirmation notification emails to suppliers.
* **Out of Scope:**
  * Multi-stage executive chain approvals (e.g., CFO approval for $> \$100,000$).

---

### 3. Prerequisites
* Power Platform Developer sandbox with Dataverse.
* Microsoft Teams account with manager permissions to test approval cards.
* Office 365 Outlook connection.
* AI Builder capacity credits.

---

### 4. Business Requirements Document (BRD)

| ID | Business Requirement | Business Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-801** | Financial Approval Governance | Invoices exceeding $5,000 must be reviewed and authorized by an approved manager before ERP posting. | Critical |
| **BRD-802** | Straight-Through Processing (STP) | Standard, low-risk invoices ($\le $5,000) with high confidence must be auto-approved to streamline cash flow. | High |
| **BRD-803** | Immutable Audit Trail | Every approval decision, approver identity, comments, and timestamps must be permanently logged in Dataverse. | High |

---

### 5. Product Requirements Document (PRD)

| ID | Product Requirement | User Value | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-801** | Automated Confidence Guardrail | Invoices with extraction confidence $< 0.85$ are forced to manual review regardless of amount. | High |
| **PRD-802** | Interactive Teams Approval Card | Managers can inspect invoice details and approve/reject directly inside Teams without opening accounting software. | High |
| **PRD-803** | Rejection Feedback Loop | When rejected, the system prompts the manager for a reason and notifies the vendor automatically. | Medium |

---

### 6. Software Requirements Specification (SRS)

#### 6.1 Functional Requirements
* **FR-801:** Trigger: Office 365 Outlook *When a new email arrives in a shared mailbox (V3)* (`invoices@contoso.com`).
* **FR-802:** AI Builder *Extract information from invoices* parses the attachment.
* **FR-803:** Condition evaluates: `InvoiceTotal <= 5000` AND `Confidence >= 0.85` AND `Math Check Passes`.
* **FR-804:** If False (High-Value or Low-Confidence), trigger Teams *Post adaptive card and wait for a response*.
* **FR-805:** Record transaction in Dataverse `cr001_InvoiceApprovals` with final status (`Auto-Approved`, `Manager-Approved`, `Rejected`).

#### 6.2 Non-Functional Requirements
* **NFR-801 (Reliability):** Flow must pause and await manager response for up to 30 days without timing out.
* **NFR-802 (Security):** Secure inputs/outputs must be enabled on AI Builder action cards.