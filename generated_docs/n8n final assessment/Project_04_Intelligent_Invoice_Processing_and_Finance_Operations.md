# Requirement Document: n8n Full-Stack Enterprise Automation Engineering
## Project 04: Intelligent Invoice Processing & Finance Operations
### Final Enterprise Assessment Specification (Allocated Time: 4 Hours 30 Minutes)

---

### 🗺️ Document Navigation
[Master Assessment Charter](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/n8n%20final%20assessment/00_Master_Final_Assessment_Charter_and_Evaluation_Guide.md) | [Directory README](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/n8n%20final%20assessment/README.md) | [Project 03: Customer Support](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/n8n%20final%20assessment/Project_03_AI_Customer_Support_and_Ticket_Resolution.md) | **Project 04: Invoice Processing** | [Project 05: Logistics Control Tower](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/n8n%20final%20assessment/Project_05_Logistics_Control_Tower_and_Exception_Management.md)

---

### 1. Document Control & Executive Charter

| Field | Value |
| :--- | :--- |
| **Document Title** | Project 04: Intelligent Invoice Processing & Finance Operations |
| **Course** | n8n Full-Stack Enterprise Automation Engineering |
| **Project Code** | **N8N-FIN-PRJ-04** |
| **Difficulty Level** | Very Hard (Enterprise Autonomous Finance & 3-Way Match Architecture) |
| **Lead Evaluator & Reviewer** | **Deepesh Jain** (Course Lead / Lead Evaluator) |
| **Allocated Practical Time** | **4 Hours 30 Minutes (4.5 Hours)** (Strict Practical Build Timebox) |
| **Passing Score Threshold** | Minimum **75.0 / 100.0 Points** (100% compliance on Zero-Tolerance Gates required) |
| **Business Revenue Model** | Per-Document Processing Fee (₹15–₹50/invoice) + Monthly Maintenance Retainer |

---

### 🛠️ Upfront Mandatory Toolchain Requirements

```
====================================================================================================
                              MANDATORY PROJECT TOOLCHAIN
====================================================================================================
 [1] WORKFLOW PLATFORM : n8n (v1.40+) — Binary File Nodes, Code nodes, PostgreSQL & Webhooks
 [2] RELATIONAL DB     : PostgreSQL (Supabase, Neon, Railway, or Docker)
 [3] DOCUMENT PARSER   : n8n "Extract from File (PDF)" or OpenAI Document Vision / pdf-parse
 [4] FUZZY ENGINE      : Custom Levenshtein Distance & Tokenizer Code Node (Vendor & Line Items)
 [5] ERP / ACCOUNTING  : Mock ERP REST API (Simulating SAP S/4HANA, QuickBooks, or NetSuite)
 [6] NOTIFICATIONS     : Gmail SMTP (Approval alerts & vendor confirmation notices)
 [7] HUMAN APPROVAL    : n8n Form Trigger / Webhook Approval Callback Node (Mandatory Finance HITL)
====================================================================================================
```

---

### 2. Business Problem & Automation Goal

#### 2.1 The Business Problem
Accounts Payable (AP) departments handle thousands of vendor invoices every month. Manual invoice entry results in catastrophic accounting errors:
1. **Financial Duplicate Payments:** Vendors send invoice PDFs both via email and post, leading to duplicate disbursements when invoice numbers vary slightly (e.g. `INV-9021` vs `INV09021`).
2. **Three-Way Matching Discrepancies:** Invoiced totals fail to match Purchase Orders (POs) or Goods Receipts (GRs) due to unannounced price hikes, freight surcharges, or short shipments.
3. **Ghost Vendors & Phishing Fraud:** Invoices arriving from unrecognized email domains or altered bank details bypass junior AP clerks.
4. **Autonomous AI Payment Liability:** Allowing an AI model to approve payments autonomously violates international Sarbanes-Oxley (SOX) compliance and guarantees fraud.

#### 2.2 The Automation Solution
Candidates must build an **Intelligent Invoice Processing & Finance Operations Gateway** in n8n that:
* Monitors an invoice inbox or receives PDF uploads via webhook.
* Extracts vendor details, invoice numbers, tax rates, currency, line items, and totals without paid OCR APIs.
* Matches vendor names against PostgreSQL using a custom fuzzy Levenshtein distance algorithm ($\ge 80\%$).
* Performs an automated **Three-Way Match** against internal Purchase Orders and Goods Receipts in PostgreSQL.
* Flags mathematical discrepancies between itemized sum and stated total ($> ₹1.00$).
* Enforces an authoritative **Human-in-the-Loop (HITL) Finance Approval Gate** based on monetary thresholds:
  * Invoices $< ₹50,000$: Single Department Manager approval.
  * Invoices $\ge ₹50,000$: Dual Approval (Dept Manager + Chief Financial Officer).
* Exports certified records to an ERP database only upon explicit human sign-off.

---

### 3. Architecture & Data Flow Diagram

```mermaid
flowchart TD
    A[Trigger: Invoice Ingest Webhook POST /v1/finance/invoice-upload] -->|Binary PDF File| B[Phase 1: Binary PDF Text Extraction Node]
    B -->|Raw Text Stream| C[Phase 2: RegEx Tokenizer & Structuring Engine Code Node]
    
    C -->|Extracted JSON Metadata| D[Phase 3: PostgreSQL Duplicate Invoice Check]
    D -->|Duplicate Detected: Same Vendor & Number| X1[Quarantine as Duplicate & Alert AP Clerk]
    D -->|Unique Invoice| E[Phase 4: Fuzzy Vendor Verification Levenshtein Distance Code Node]
    
    E -->|Vendor Validated| F[Phase 5: Three-Way Match Engine PO + Goods Receipt]
    E -->|Unrecognized Vendor| X2[Route to Vendor Onboarding Quarantine]
    
    F --> G{Variance Check: Invoiced vs PO Total <= 1%?}
    
    G -->|Variance Detected / Missing GR| H[Set Status: DISCREPANCY_FLAGGED & Escalate to Buyer]
    G -->|3-Way Match Succeeded| I{Total Amount Evaluation}
    
    I -->|Amount < ₹50,000| J[Phase 6: Single-Tier Dept Manager Approval HITL]
    I -->|Amount >= ₹50,000| K[Phase 6: Dual-Tier Approval Dept Manager + CFO HITL]
    
    J -->|Manager Approves| L[Phase 7: Export to ERP & Mark APPROVED_FOR_PAYMENT]
    K -->|Both Approve| L
    J -->|Rejected| M[Phase 8: Mark REJECTED & Notify Vendor with Reason]
    K -->|Rejected| M
    
    L --> N[Phase 9: Append to Master General Ledger in PostgreSQL]
```

---

### 4. Database Schema Specification (`schema.sql`)

```sql
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- 1. Approved Vendors Table
CREATE TABLE vendors (
    vendor_id VARCHAR(50) PRIMARY KEY,
    legal_name VARCHAR(255) NOT NULL,
    tax_identifier VARCHAR(100) UNIQUE NOT NULL, -- GSTIN / VAT
    contact_email VARCHAR(255) NOT NULL,
    bank_account_masked VARCHAR(50) NOT NULL,
    is_active BOOLEAN DEFAULT TRUE
);

-- 2. Purchase Orders Table
CREATE TABLE purchase_orders (
    po_number VARCHAR(50) PRIMARY KEY,
    vendor_id VARCHAR(50) REFERENCES vendors(vendor_id),
    department VARCHAR(100) NOT NULL,
    total_amount NUMERIC(12, 2) NOT NULL,
    po_status VARCHAR(50) DEFAULT 'ISSUED' -- ISSUED, RECEIVED, CLOSED
);

-- 3. Goods Receipts Table
CREATE TABLE goods_receipts (
    gr_number VARCHAR(50) PRIMARY KEY,
    po_number VARCHAR(50) REFERENCES purchase_orders(po_number),
    quantity_received INT NOT NULL,
    received_date DATE NOT NULL,
    inspection_passed BOOLEAN DEFAULT TRUE
);

-- 4. Invoices Master Table
CREATE TABLE invoices (
    invoice_id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    vendor_id VARCHAR(50) REFERENCES vendors(vendor_id),
    po_number VARCHAR(50) REFERENCES purchase_orders(po_number),
    invoice_number VARCHAR(100) NOT NULL,
    invoice_date DATE NOT NULL,
    invoiced_subtotal NUMERIC(12, 2) NOT NULL,
    invoiced_tax NUMERIC(12, 2) NOT NULL,
    invoiced_total NUMERIC(12, 2) NOT NULL,
    computed_variance NUMERIC(12, 2) DEFAULT 0.00,
    match_status VARCHAR(50) NOT NULL, -- MATCH_OK, DISCREPANCY, DUPLICATE_FLAGGED
    approval_status VARCHAR(50) DEFAULT 'PENDING_APPROVAL', -- PENDING, APPROVED, REJECTED
    approved_by VARCHAR(100),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT unique_vendor_invoice UNIQUE (vendor_id, invoice_number)
);
```

---

### 5. Technical Specifications & Phase-by-Phase Requirements

#### Phase 1 & 2: PDF Parsing & RegEx Structuring Engine
* **Trigger:** Webhook `POST /v1/finance/invoice-upload` accepting binary PDF.
* **Extraction:** Use n8n `Extract from File (PDF)` to retrieve plain text.
* **Code Node Structuring:**
  * Extract Invoice Number: `INV-[0-9]{4,10}` or `[A-Z]{2,4}-[0-9]{4,8}`.
  * Extract PO Reference Number: `PO-[0-9]{5,8}`.
  * Extract Tax ID / GSTIN: regex matching national tax patterns.
  * Extract Line Items Table: Quantity, Unit Rate, Description, Amount.
  * Mathematical Checksum: Verify that `abs((subtotal + tax) - statedTotal) <= 0.05`.

#### Phase 3: PostgreSQL Duplicate Prevention
* **Idempotency Gate:**
  * Query `invoices` matching on `vendor_id` AND `invoice_number`.
  * If a record exists, halt processing immediately, flag as `DUPLICATE_INVOICE_SUBMISSION`, and send an alert to the AP clerk.

#### Phase 4: Fuzzy Vendor Matching (Levenshtein Distance)
* **Algorithmic Code Node:**
  * Match extracted vendor name against PostgreSQL `vendors` table.
  * Implement Levenshtein distance string similarity:
    $$\text{Similarity} = \left(1 - \frac{\text{Distance}}{\max(\text{len1}, \text{len2})}\right) \times 100$$
  * If similarity is $\ge 80\%$, resolve to the canonical `vendor_id`.
  * If similarity is $< 80\%$, flag as `UNKNOWN_VENDOR` and route to quarantine.

#### Phase 5: Three-Way Match Engine (PO + GR + Invoice)
* **Database Matching:**
  * Fetch `purchase_orders` record where `po_number = extractedPoNumber`.
  * Fetch `goods_receipts` record where `po_number = extractedPoNumber`.
  * Check:
    1. Does PO exist and belong to the verified `vendor_id`?
    2. Has a Goods Receipt been confirmed (`inspection_passed = true`)?
    3. Is `abs(invoiced_total - po.total_amount) <= (0.01 * po.total_amount)` (variance $\le 1\%$)?
  * If all three pass: `match_status = 'MATCH_OK'`. Otherwise: `match_status = 'DISCREPANCY'`.

#### Phase 6: Multi-Tier Human-in-the-Loop (HITL) Gate
* **SOX Governance Rule:**
  * **Never allow automated disbursement.**
  * If `invoiced_total < 50000.00`: Send approval card to Department Head.
  * If `invoiced_total >= 50000.00`: Send dual-approval chain (Dept Head must approve, followed by CFO).
  * Interactive form displays: Vendor, PO Number, Line Items, Variance, and PDF download link.

#### Phase 7 & 8: ERP Export & General Ledger Update
* **Certified ERP Sync:**
  * Upon receiving authorized human approval, dispatch HTTP request to Mock ERP API (`POST /v1/erp/ap-vouchers`).
  * Update PostgreSQL `invoices.approval_status = 'APPROVED'` with approver email and timestamp.

---

### 6. Synthetic Mock Payloads & Test Assets

#### Mock Invoice Plaintext Content (For PDF Extraction)
```text
======================================================================
                         APEX INDUSTRIAL SUPPLIES
======================================================================
Invoice Number : INV-2026-8819
PO Reference   : PO-55019
GSTIN / Tax ID : 27AAACA9921D1Z8
Invoice Date   : 28/10/2026
Vendor Name    : Apex Industrial Supplies Pvt Ltd

LINE ITEMS:
----------------------------------------------------------------------
1. Industrial Safety Helmets    Qty: 50   Unit Price:  400.00   Total: 20000.00
2. Heavy Duty Work Gloves      Qty: 100  Unit Price:  150.00   Total: 15000.00
----------------------------------------------------------------------
SUBTOTAL AMOUNT : 35000.00
GST TAX (18%)   :  6300.00
INVOICE TOTAL   : 41300.00
======================================================================
```

---

### 7. Rigorous Test Matrix (5 Scenarios)

| Test ID | Scenario | Input Conditions | Expected Behavior |
| :---: | :--- | :--- | :--- |
| **TC-01** | **Perfect Three-Way Match (< ₹50k)** | Invoiced total ₹41,300 matches PO-55019; GR exists. | 3-way match OK; routes to Single-Tier Dept Manager HITL; manager approves; exports to ERP. |
| **TC-02** | **High-Value Dual Approval (>= ₹50k)** | Valid invoice totaling ₹1,25,000 matches PO. | Routes to Dept Manager; on 1st approval, automatically triggers CFO approval; exports to ERP on 2nd approval. |
| **TC-03** | **Duplicate Invoice Rejection** | Submitting invoice `INV-2026-8819` for Apex twice. | Caught by PostgreSQL `unique_vendor_invoice` constraint; halts workflow; alerts AP clerk. |
| **TC-04** | **PO Amount Variance Discrepancy** | Invoiced total ₹55,000 for a PO of ₹50,000 (10% variance). | Variance > 1% detected; flagged as `DISCREPANCY`; halts approval flow; escalates to buyer. |
| **TC-05** | **Ghost / Unrecognized Vendor** | Invoice from unregistered entity `Shadow Global Ltd`. | Fuzzy matching yields < 80% match; flagged as `UNKNOWN_VENDOR`; placed in compliance quarantine. |

---

### 8. Evaluator's Secret Grilling & Defense Guide (Deepesh Jain)
* **Question 1:** *"Why is an autonomous AI model strictly forbidden from directly executing payments without Human-in-the-Loop?"*
  * **Expected Answer:** In finance operations, automated AI payment authorization violates corporate compliance (SOX), internal controls, and insurance policies. AI can be deceived by adversarial formatting, corrupted scans, or prompt injection. AI is used solely for extraction and discrepancy detection; financial release requires human sign-off.
* **Question 2:** *"Walk me through how your workflow handles the Three-Way Match. What happens if the Goods Receipt indicates 40 items received but the invoice bills for 50?"*
  * **Expected Answer:** The workflow queries the Goods Receipts table for matching PO line items. A quantity mismatch ($40 \ne 50$) triggers a `QUANTITY_DISCREPANCY` exception, pauses the approval process, and dispatches an escalation notice to the warehouse buyer.

