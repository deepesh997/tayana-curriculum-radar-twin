# Requirement Document: Microsoft Copilot Studio Hands-On Course (Level 2)
## Topic 8: Procurement & Purchase Request Copilot

---

### 1. Document Control
| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 8 - Procurement & Purchase Request Copilot |
| **Course** | Microsoft Copilot Studio Hands-on – Level 2 |
| **Target Role** | Business Automation Engineer / AI Solution Architect / Functional Consultant |
| **Version** | 2.0 |
| **Status** | Approved |
| **Last Updated** | September 2026 |

---

### 2. Objectives & Scope

#### 2.1 Module Objective
The objective of this module is to build an intelligent **Procurement & Purchase Request Copilot** that automates requisition intake via an interactive Adaptive Card (`procurement_purchase_order_card.json`), performs real-time relational budget checks against **Microsoft Dataverse** (`sample_procurement_budgets.csv`), verifies vendor compliance against an approved registry (`sample_vendor_registry.csv`), and routes multi-tiered approval workflows through **Power Automate** into **Microsoft Teams**.

#### 2.2 Project Scope
* **In Scope:**
  * Relational schema modeling across 3 Dataverse tables: `Vendors`, `Departmental_Budgets`, and `Purchase_Orders`.
  * Intake form rendering using Adaptive Card (v1.5) with cost center and vendor choice sets.
  * Real-time ledger verification: Request Amount must not exceed `AvailableBudget`.
  * Multi-tier approval logic:
    * Tier 1 (<= $5,000): Direct Manager Approval.
    * Tier 2 ($5,001 - $25,000): Department Director Approval.
    * Tier 3 (> $25,000): VP of Finance Approval.
  * Updating committed spend in Dataverse upon approval.
* **Out of Scope:**
  * Direct EDI transmission to SAP / Oracle ERP (handled via mock Dataverse ERP status column).

---

### 3. Business Requirements Document (BRD)

| ID | Business Requirement | Business Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-801** | **Real-Time Pre-Approval Budget Validation** | Requisitions submitted without checking remaining departmental budget cause budget overruns and delayed vendor payments. | Critical |
| **BRD-802** | **Vetted Vendor Compliance Enforcement** | Submitting POs to non-compliant or high-risk vendors exposes the enterprise to supply chain disruptions. | High |
| **BRD-803** | **Enforced Multi-Tier Approval Governance** | Enforcing SOX-compliant approval tiers based on purchase thresholds prevents unauthorized spending. | Critical |

---

### 4. Product Requirements Document (PRD)

| ID | Feature Name | Product Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-801** | **Adaptive Card PO Intake** | Copilot presents `procurement_purchase_order_card.json` allowing users to select Cost Center, Vendor, Amount, and Delivery Date. | High |
| **PRD-802** | **Automated Budget Ledger Check** | Flow verifies `TotalAmount <= AvailableBudget` in Dataverse. Rejects submission immediately if budget is exceeded. | Critical |
| **PRD-803** | **Dynamic Multi-Tier Approvals** | Flow routes actionable Teams approval to Manager, Director, or VP based on amount. | High |

---

### 5. Software Requirements Specification (SRS)

#### 5.1 Functional Requirements
* **FR-801:** The flow shall query Dataverse `Budgets` table: `contoso_costcenter eq '{CostCenterId}'`.
* **FR-802:** If `RequestedAmount > AvailableBudget`, the flow terminates with `ValidationStatus = 'Budget Exceeded'` and returns current deficit.
* **FR-803:** The flow queries `Vendors` table: `contoso_vendorid eq '{VendorId}'`. If `ComplianceStatus != 'Compliant'`, reject submission.
* **FR-804:** If valid, the flow inserts row into Dataverse `Purchase_Orders` with status `'Pending Approval'` and posts Teams Approval.
