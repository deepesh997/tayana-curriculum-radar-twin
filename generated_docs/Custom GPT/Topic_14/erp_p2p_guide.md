# Procure-to-Pay (P2P) ERP Functional Process Guide (`erp_p2p_guide.md`)

## 1. Overview of the Procure-to-Pay (P2P) Cycle
The Procure-to-Pay (P2P) workflow manages end-to-end procurement from requisitioning goods or services through vendor invoice settlement.
Standard P2P Sequence:
1. **Purchase Requisition (PR)**: Internal request for purchase.
2. **Purchase Order (PO)**: Legally binding purchase contract sent to supplier.
3. **Goods Receipt (GR)**: Physical receipt and inspection verification in inventory.
4. **Invoice Verification (IV)**: 3-way matching and payment authorization.

---

## 2. Purchase Requisition (PR) Process
- **Purpose**: Enables employees to request materials or services with budgetary verification.
- **Role**: Requester / Department Staff.
- **Steps**:
  1. Navigate to ERP Procurement Menu → *Create Purchase Requisition*.
  2. Select item category (Material or Service) and enter plant/storage location.
  3. Enter material code, requested quantity, required delivery date, and cost center.
  4. Perform header check for budget availability.
  5. Save Requisition; system generates a unique 10-digit PR number.
- **Common Issues**:
  - *Budget Exceeded Error*: PR cannot be submitted until cost center budget allocation is increased by Finance.
  - *Invalid Cost Center*: Verify active fiscal year cost center assignment with department head.

---

## 3. Purchase Order (PO) Process
- **Purpose**: Converts an approved PR into an official purchase order issued to an approved supplier.
- **Role**: Procurement Officer / Buyer.
- **Steps**:
  1. Open ERP Purchasing Menu → *Create Purchase Order (with Reference)*.
  2. Reference the approved PR number to auto-populate line items and specifications.
  3. Select approved vendor code, payment terms (e.g., Net 30), and Incoterms.
  4. Verify pricing, tax codes, and freight terms.
  5. Submit for PO release/approval workflow according to authorization limits.
  6. Once released, transmit PO document to vendor via EDI, email, or portal.
- **Common Issues**:
  - *PO Release Block*: Triggered when value exceeds buyer threshold. Requires manager digital sign-off in the approval queue.
  - *Vendor On Hold*: Active purchasing blocked due to vendor compliance or quality review. Direct to Vendor Management.

---

## 4. Goods Receipt (GR) Process
- **Purpose**: Acknowledges physical receipt of ordered materials and updates inventory ledger.
- **Role**: Warehouse Receiving Staff.
- **Steps**:
  1. Open Inventory Management → *Post Goods Movement / Goods Receipt*.
  2. Enter the PO number and delivery note/bill of lading number.
  3. Verify physical package count, inspect item quality, and verify serial/lot numbers.
  4. Enter received quantity against open PO line balance.
  5. Post receipt; system updates stock status and creates a material document.
- **Common Issues**:
  - *Over-delivery Rejection*: Received quantity exceeds allowable tolerance (default: 5%). Requires buyer approval before acceptance.
  - *Damaged Goods*: Mark line as damaged, reject delivery note, and create return delivery notification.

---

## 5. Invoice Verification (3-Way Matching)
- **Purpose**: Validates vendor invoice against PO pricing and GR quantities before releasing disbursement.
- **Role**: Accounts Payable (AP) Specialist.
- **Steps**:
  1. Navigate to Accounts Payable → *Enter Incoming Vendor Invoice*.
  2. Reference PO number and vendor tax ID.
  3. Enter gross invoice amount, tax amount, and invoice date.
  4. Execute 3-Way Match validation (PO Price = Invoice Price, PO Quantity = GR Quantity = Invoiced Quantity).
  5. If within tolerance ($5 / 1%), post invoice for scheduled payment cycle.
- **Common Issues**:
  - *Price Variance Block*: Invoiced unit cost higher than PO agreement. Escalated to Procurement Officer for credit memo or amendment.
  - *Quantity Block (Missing GR)*: Invoice received before warehouse enters goods receipt. Invoice is held in payment block status until GR is posted.

---

## 6. Functional Roles Summary
- **Requester**: Creates and tracks PRs for department operational needs.
- **Procurement Officer**: Manages RFQs, negotiates terms, creates POs, and handles vendor escalations.
- **Warehouse Staff**: Conducts physical receiving, inspects goods, and posts GR documents.
- **Accounts Payable**: Matches invoices against POs and GRs, manages payment holds, and executes disbursements.

---

## 7. Operational Guardrails & Limitations
- **Guidance-Only Policy**: This guide provides step-by-step navigation instructions. Custom GPT assistants referencing this document must never execute live database entries, approve PR/PO workflows, or simulate live ERP access.
- **Escalation**: System administration issues, security role assignment, or custom ABAP/interface errors must be directed to `erp-support@company.internal`.
