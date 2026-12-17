# Requirement Document: n8n Automation Engineering (Level 2 / Intermediate)
## Project 02: Intelligent Document & Multi-Line PDF Invoice Extractor (Topic 2)

### 🗺️ Document Navigation
[Master Assessment Charter](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20Level%202%20Assessment/00_Master_Assessment_Charter_and_Requirements.md) | [Project 01: Payment Orchestrator](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20Level%202%20Assessment/Project_01_Fault_Tolerant_Payment_Orchestrator.md) | **Project 02: PDF Extractor** | [Project 03: Lead Hygiene](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20Level%202%20Assessment/Project_03_Real_Time_Data_Hygiene_and_Fraud_Quarantine.md)

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Intelligent Document & Multi-Line PDF Invoice Extractor |
| **Course** | n8n Automation Engineering — Level 2 / Intermediate |
| **Curriculum Topic** | **Topic 2: Advanced Expressions, PDF Data Extraction & Data Transformation** |
| **Project Code** | **N8N-L2-PRJ-02** |
| **Level / Complexity** | Intermediate–Advanced (Document AI & Regex Engineering) |
| **Status** | Approved for Candidate Assessment |
| **Lead Evaluator & Reviewer** | **Deepesh Jain** |
| **Allocated Timeframe** | **2.0 Hours** (Time-Boxed Practical Assessment) |
| **Passing Score Threshold** | Minimum **70.0 / 100.0 Points** (100% compliance on Zero-Tolerance Gates) |

---

### 2. Business Problem & Automation Goal

#### 2.1 The Business Problem
Global freight forwarders and supply chain distributors (such as DHL and FedEx) receive thousands of commercial invoices, customs manifests, and Bills of Lading in unstructured PDF format. Operators manually copy and paste line items, quantities, HS codes, and invoice dates into ERP databases. This manual data entry creates a 5% typographical error rate, delayed customs clearances, and unexpected storage demurrage fees.

#### 2.2 The Automation Goal
Build an Intelligent Document Processing (IDP) pipeline in n8n strictly using **Topic 2** competencies:
1. **Binary PDF Extraction:** Ingest raw binary PDF files using the `Extract from File (PDF)` node without external paid OCR APIs.
2. **Regex Parsing Engine:** Author robust JavaScript regular expressions in a Code node to extract the Invoice Number, Vendor Name, Tax ID, line items (Description, Quantity, Unit Price, Line Total), and Currency.
3. **Luxon Timestamp Normalization:** Convert diverse date formats (e.g., `24/10/2026`, `October 24, 2026`) into standardized UTC ISO 8601 strings (`2026-10-24T00:00:00.000Z`) using the built-in Luxon library.
4. **Mathematical Balance Verification:** Validate that $\sum(\text{Line Items}) + \text{Tax} == \text{Total Amount}$ within $\pm 0.02$ tolerance before formatting the final ERP JSON payload.

---

### 3. Architecture & Data Flow Diagram

```mermaid
flowchart TD
    A[Manual / Webhook Trigger: Binary PDF Intake] --> B[Node: Extract from File PDF - Text Extraction]
    B --> C[Code Node: Multi-Line Regex Tokenizer & Parsing Engine]
    C --> D[Code Node: Luxon Date Conversion to UTC ISO 8601]
    D --> E[Code Node: Mathematical Balance Reconciliation Sum Check]
    E --> F{IF Node: Math Balances within $0.02?}
    F -->|Balanced| G[Code Node: Output Canonical Clean ERP JSON]
    F -->|Discrepancy Detected| H[Code Node: Output Exception Flag with Audit Diff]
```

---

### 4. Input Schema & Test Assets

#### Sample Raw PDF Text Block
```text
COMMERCIAL INVOICE #INV-2026-8891
Vendor: GLOBAL FREIGHT LOGISTICS INC
Tax ID: US-EIN-9921004
Date: 24/10/2026

ITEMS:
- Air Freight Priority Container | Qty: 2 | Unit: 450.00 | Total: 900.00
- Customs Handling & Port Clearance | Qty: 1 | Unit: 150.00 | Total: 150.00
- Pallet Wrapping & Insurance | Qty: 4 | Unit: 25.00 | Total: 100.00

Subtotal: 1150.00
Tax (10%): 115.00
Total: 1265.00
```

---

### 5. Detailed Functional Requirements (FR)

* **FR-DOC-201 (Native PDF Extraction):** Utilize n8n `Extract from File` node with `Operation: Extract Text` to convert binary input into `$json.text`.
* **FR-DOC-202 (Regex Field Tokenization):** Extract `invoiceNumber` matching `/INV-\d{4}-\d+/i`, `vendorTaxId`, and line-item rows matching `/-\s*([^|]+)\|\s*Qty:\s*(\d+)\|\s*Unit:\s*([\d.]+)\|\s*Total:\s*([\d.]+)/gi`.
* **FR-DOC-203 (Luxon Date Normalization):** Parse `Date` string with Luxon `DateTime.fromFormat(rawDate, 'dd/MM/yyyy', { zone: 'utc' }).toISO()`.
* **FR-DOC-204 (Mathematical Verification):** Compute calculated total: `calculatedTotal = itemsTotal + taxAmount`. If `Math.abs(calculatedTotal - totalAmount) > 0.02`, flag as `RECONCILIATION_ERROR`.
* **FR-DOC-205 (Canonical JSON Structuring):** Generate a clean, flat JSON object ready for downstream ERP consumption.

---

### 6. Test Verification Matrix

* **TC-001 (Valid Standard PDF Invoice):** Ingest standard 3-line item PDF. Verify all fields extracted correctly, date converted to UTC ISO 8601, and math balance check passes.
* **TC-002 (Mathematical Imbalance / Tampered Total):** Feed invoice where line items sum to $1,000 but Total is written as $1,500. Verify workflow detects imbalance and routes to discrepancy audit.
* **TC-003 (Ambiguous Date Formats):** Feed dates formatted as `YYYY-MM-DD` and `DD/MM/YYYY`. Verify Luxon engine standardizes both accurately without throwing runtime exceptions.

---

### 7. Evaluation & Candidate Defense Checklist
- [ ] No external paid OCR APIs utilized (Gate 1 Compliance).
- [ ] Regex patterns handle varying whitespace and lowercase/uppercase variations.
- [ ] Candidate articulates regex tokenization logic during oral defense with **Deepesh Jain**.
