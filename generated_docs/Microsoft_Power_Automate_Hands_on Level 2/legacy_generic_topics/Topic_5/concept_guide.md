# Lesson 5: Build a Document Processing Pipeline
## Concept Guide • Level 2 Topic 5: Build a Document Processing Pipeline

---

### Overview

Large enterprises process thousands of unstructured financial documents daily (e.g. utility bills, restaurant receipts, customer purchase orders). Processing these documents manually causes data entry bottlenecks. **Intelligent Document Processing (IDP)** utilizes Optical Character Recognition (OCR), text classification, and prebuilt machine-learning models to automate document indexing, validation, and cataloging.

This concept guide details OCR text extraction, text classification, invoice/receipt models, human-in-the-loop approvals, and storage options.

#### Learning Objectives
By the end of this guide, trainees will be able to:
1.  **Map** document pipelines to enterprise Intelligent Document Processing (IDP) frameworks.
2.  **Extract** raw text parameters using AI Builder OCR cards.
3.  **Categorize** document types using AI Builder Text Classification.
4.  **Route** documents to specialized prebuilt extraction models (Invoices vs. Receipts).
5.  **Configure** manual validation gateways for sensitive document reviews (Purchase Orders).
6.  **Create** structured metadata records in SharePoint lists.

---

### 1. Intelligent Document Processing (IDP) Topologies

IDP pipelines convert unstructured files into structured database rows:

```mermaid
graph TD
    A["OneDrive Trigger: Incoming File"] --> B["AI Builder: OCR text extraction"]
    B --> C["AI Builder: Text Classification Model"]
    C -->|Switch: Classified Category| D{"Category Check"}
    D -->|"Invoice"| E["AI Builder: Invoice Model"]
    D -->|"Receipt"| F["AI Builder: Receipt Model"]
    D -->|"PurchaseOrder"| G["Approvals: Human-in-the-Loop PO Review"]
    E --> H["SharePoint: EnterpriseInvoices List"]
    F --> I["SharePoint: EnterpriseReceipts List"]
    G -->|If Approved| J["SharePoint: EnterprisePurchaseOrders List"]
    G -->|If Rejected| K["OneDrive: Move to Archive/FailedDocs"]
```

---

### 2. Optical Character Recognition (OCR) Text Extraction

OCR is the foundational step of document processing:
*   **AI Builder OCR:** Evaluates document pixels (images, PDFs) and extracts readable character strings.
*   **Dynamic Outputs:** Exposes text lines, block locations, and overall text contents, which can be passed to downstream AI models.

---

### 3. AI Text Classification

Once text is extracted, the pipeline determines the document type:
*   **Text Classification Model:** A machine-learning model trained to classify text blocks into pre-defined categories based on patterns (e.g., presence of terms like "Purchase Order", "Tax Invoice", or "Subtotal").
*   **Dynamic Tagging:** The model outputs a category label (e.g., `Invoice`, `Receipt`, `PurchaseOrder`) and a confidence score.

---

### 4. Specialized Document Extraction Models

Rather than building custom extraction models for common business layouts:
*   **Prebuilt Invoice Processing Model:** Automatically extracts fields like Invoice Total, Vendor Name, Due Date, and Line Items.
*   **Prebuilt Receipt Processing Model:** Optimizes extraction for receipts, capturing Transaction Date, Merchant Name, Address, and Total.

---

### 5. Human-in-the-Loop Approval Gateways

Certain transaction sheets require manager authorization before cataloging:
*   **Purchase Orders (POs):** Often commit corporate budgets. An automated write to lists is risky.
*   **Approvals Action:** The flow pauses execution, sends an approval card with document metadata to a manager's Outlook/Teams, and waits for a response.
*   If approved, the PO metadata is saved in the SharePoint ledger; if rejected, the file is archived and flagged.

---

### 6. References
*   [AI Builder OCR connector details](https://learn.microsoft.com/en-us/ai-builder/prebuilt-text-recognition)
*   [Prebuilt Invoice Processing Model in AI Builder](https://learn.microsoft.com/en-us/ai-builder/prebuilt-invoice-processing)
*   [Prebuilt Receipt Processing Model in AI Builder](https://learn.microsoft.com/en-us/ai-builder/prebuilt-receipt-processing)
*   [Start and wait for an approval connector reference](https://learn.microsoft.com/en-us/connectors/approvals/#start-and-wait-for-an-approval)
