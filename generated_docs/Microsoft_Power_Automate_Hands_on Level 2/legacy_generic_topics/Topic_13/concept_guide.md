# Concept Guide: Microsoft Power Automate Hands-On Course
## Level 2 - Topic 13: Build an AI-Powered Document Information Extraction Workflow

---

### 1. Introduction

Enterprises process thousands of documents daily — invoices, purchase orders, contracts, expense forms, and delivery notes. Extracting structured data from these documents has traditionally required manual data entry: a slow, error-prone, and expensive process. **AI Builder**, Microsoft's low-code AI platform embedded directly in Power Platform, enables automation engineers to apply pre-trained machine learning models to documents without writing a single line of machine learning code.

When combined with Power Automate, AI Builder creates an **Intelligent Document Processing (IDP)** pipeline: files are automatically detected, fed to an AI extraction model, the results are validated and routed based on confidence, and structured data is persisted to business systems — all within a single cloud flow.

---

### 2. What is AI Builder?

**AI Builder** is a Power Platform capability that provides pre-built and custom trainable AI models to non-developer users and automation engineers. It is deeply integrated with Power Automate and Power Apps.

#### 2.1 AI Builder Model Types

| Category | Model Type | Use Case |
| :--- | :--- | :--- |
| **Pre-built** | Invoice Processing | Extract fields from invoices (no training required) |
| **Pre-built** | Receipt Processing | Extract data from receipts |
| **Pre-built** | Business Card Reader | Extract contact details from business cards |
| **Pre-built** | Sentiment Analysis | Classify text as positive, negative, or neutral |
| **Pre-built** | Key Phrase Extraction | Identify key topics in text |
| **Custom** | Document Processing | Train on your own document layouts and field definitions |
| **Custom** | Object Detection | Detect specific objects in images |
| **Custom** | Text Classification | Classify text into your own defined categories |

> **This topic** uses the **pre-built Invoice Processing** model — ready to use with no training, no labeling, and no configuration. It is powered by Azure AI Document Intelligence (formerly Form Recognizer).

#### 2.2 AI Builder Credits
AI Builder consumes **AI Builder credits** per operation. Credits are included in some Microsoft 365 enterprise plans (E3, E5) and available as paid add-ons. In a developer tenant:
*   Trial credits are available for 30 days.
*   Verify credit availability via: Power Automate → AI Builder → Credit usage summary.

---

### 3. The Pre-Built Invoice Processing Model

#### 3.1 What It Extracts
The pre-built **Invoice Processing** model is trained on millions of real-world invoice documents. It can extract the following fields with no configuration:

| Field Name | Description | Example Value |
| :--- | :--- | :--- |
| `InvoiceId` | Invoice number | `INV-20240715-001` |
| `InvoiceDate` | Date the invoice was issued | `2024-07-15` |
| `DueDate` | Payment due date | `2024-08-15` |
| `VendorName` | Name of the supplier | `Contoso Supplies Ltd.` |
| `VendorAddress` | Supplier address | `123 Main St, London` |
| `CustomerName` | Name of the buyer | `Fabrikam Inc.` |
| `SubTotal` | Pre-tax total | `850.00` |
| `TotalTax` | Tax amount | `170.00` |
| `AmountDue` | Total amount to pay | `1020.00` |
| `Items` | Line items array (description, qty, unit price) | Array of objects |

#### 3.2 Supported File Formats
*   PDF (preferred for digital invoices)
*   JPEG, PNG, BMP, TIFF (scanned documents)
*   Maximum file size: **20 MB**

#### 3.3 Language Support
The model supports invoices in over 100 languages, including English, French, German, Spanish, Japanese, and Chinese.

---

### 4. Confidence Scores

#### 4.1 What is a Confidence Score?
Every field extracted by an AI Builder model is accompanied by a **confidence score** — a decimal value between `0.0` (completely uncertain) and `1.0` (completely certain) that represents how confident the model is in the accuracy of that extracted value.

*   `0.95` — Very high confidence; the model is almost certain the value is correct.
*   `0.72` — Moderate confidence; the value may be correct but human review is advisable.
*   `0.30` — Low confidence; the extraction is likely inaccurate.

#### 4.2 Confidence Thresholds in Enterprise Workflows
Enterprise workflows must define a **confidence threshold** — a minimum acceptable score below which extractions are not automatically trusted:

| Threshold | Interpretation | Recommended Action |
| :--- | :--- | :--- |
| ≥ 0.90 | Excellent | Auto-post to downstream system |
| 0.80 – 0.89 | Good | Auto-post with logging |
| 0.60 – 0.79 | Marginal | Route to human review queue |
| < 0.60 | Poor | Reject; request re-upload |

> **This topic** uses a threshold of **0.80**: extractions at or above 0.80 are automatically registered; those below are routed to a human review queue.

#### 4.3 Where to Find Confidence Scores in Power Automate
The AI Builder action output provides confidence scores per field and an overall model confidence. In Power Automate expressions, the confidence of the overall invoice prediction is accessed via:
```
outputs('Extract_information_from_documents')?['body/responsev2/predictionOutput/invoices/0/confidence']
```
Individual field confidence scores:
```
outputs('Extract_information_from_documents')?['body/responsev2/predictionOutput/invoices/0/fields/InvoiceId/confidence']
```

---

### 5. The AI Builder Action in Power Automate

The **Extract information from documents** action connects Power Automate to AI Builder. It accepts:
*   **AI Model**: The model to use (pre-built Invoice Processing in this topic).
*   **Form type**: `PDF Document` or `Image`.
*   **Form**: The binary file content from the **Get file content** SharePoint action.

After the action runs, the output object contains:
*   A structured JSON body with all extracted fields and their confidence scores.
*   A top-level `confidence` score for the overall prediction.
*   An `items` array for line items (if present in the invoice).

---

### 6. Intelligent Document Processing Pipeline Architecture

```
┌────────────────────────────────────────────────────────────────┐
│          SharePoint Library: InvoiceUploads                    │
│  [Finance Clerk uploads invoice PDF]                           │
└─────────────────────────┬──────────────────────────────────────┘
                          │ Trigger: When a file is created
                          ▼
┌────────────────────────────────────────────────────────────────┐
│   SharePoint – Get file content                                │
└─────────────────────────┬──────────────────────────────────────┘
                          │
                          ▼
┌────────────────────────────────────────────────────────────────┐
│   AI Builder – Extract information from documents              │
│   Model: Invoice Processing                                    │
│   Output: InvoiceId, Date, Vendor, SubTotal, Tax, AmountDue   │
│           + Confidence Score                                   │
└───────────┬────────────────────────────┬───────────────────────┘
            │ Succeeded                   │ Failed
            ▼                             ▼
┌───────────────────────┐    ┌───────────────────────────────┐
│ Condition:            │    │ DocumentReviewQueue            │
│ Confidence ≥ 0.80?    │    │ Reason: AI Extraction Failed  │
└───────┬───────┬───────┘    └───────────────────────────────┘
        │ Yes   │ No
        ▼       ▼
┌────────────┐ ┌────────────────────────┐
│ Business   │ │ DocumentReviewQueue    │
│ Rule Check │ │ Reason: Low Confidence │
└────┬───────┘ └────────────────────────┘
     │ Pass      Fail
     ▼           ▼
┌──────────────┐ ┌────────────────────────┐
│InvoiceRegistry│ │ DocumentReviewQueue   │
│(SP List)     │ │ Reason: Rule Violation │
└──────┬───────┘ └────────────────────────┘
       │
       ▼
┌─────────────────────────────┐
│ Send Email: Finance Team    │
└─────────────────────────────┘
```

---

### 7. Business Rule Validation

AI confidence alone is not sufficient for financial data. Even a high-confidence extraction must be validated against **domain business rules**:

| Rule | Expression | Failure Reason |
| :--- | :--- | :--- |
| Invoice ID must be present | `not(empty(InvoiceId))` | Missing invoice number — cannot register |
| Amount Due must be positive | `greater(AmountDue, 0)` | Zero or negative amount — likely extraction error |
| Invoice Date must be present | `not(empty(InvoiceDate))` | Missing date — cannot reconcile |

Business rules are evaluated **after** the confidence check. A document can have high confidence but still fail a business rule (e.g., the model correctly extracts `AmountDue = 0` from a credit note that should be handled differently).

---

### 8. Error Handling Strategy

Three categories of failures must be handled:

| Failure Type | Cause | Handling Strategy |
| :--- | :--- | :--- |
| **AI Action Failure** | Unsupported file format, corrupted PDF, service outage | Configure run-after → route to `DocumentReviewQueue` |
| **Low Confidence** | Scanned/handwritten document, poor quality scan | Condition branch → route to `DocumentReviewQueue` |
| **Business Rule Failure** | Missing ID, zero amount | Condition branch → route to `DocumentReviewQueue` |

Every document uploaded to `InvoiceUploads` must result in **exactly one outcome**:
*   A new item in `InvoiceRegistry` (success), or
*   A new item in `DocumentReviewQueue` (failure/review needed).

This **zero-drop guarantee** is the cornerstone of reliable document processing pipelines.

---

### 9. Key Concepts Summary

| Concept | Tool / Feature | Purpose |
| :--- | :--- | :--- |
| AI Document Extraction | AI Builder – Invoice Processing model | Extract structured fields from invoice PDFs |
| Confidence Score | AI Builder output field | Quantify the model's certainty per extracted value |
| Confidence Gating | Condition card + threshold expression | Route high vs. low confidence results differently |
| Business Rule Validation | Condition card + field expressions | Enforce domain rules independently of AI accuracy |
| Zero-Drop Guarantee | Two mutually exclusive output paths | Every document produces exactly one outcome |
| File Trigger | SharePoint – When a file is created | Auto-start pipeline on document upload |
| AI Failure Handling | Configure run-after | Route AI action failures to review queue |

---

### 10. References
*   [AI Builder – Invoice Processing Model](https://learn.microsoft.com/en-us/ai-builder/prebuilt-invoice-processing)
*   [AI Builder – Extract information from documents Action](https://learn.microsoft.com/en-us/ai-builder/form-processing-model-in-flow)
*   [AI Builder Licensing and Credits](https://learn.microsoft.com/en-us/ai-builder/administer-licensing)
*   [SharePoint – When a file is created Trigger](https://learn.microsoft.com/en-us/connectors/sharepointonline/#when-a-file-is-created-(properties-only))
*   [Configure run-after error handling](https://learn.microsoft.com/en-us/power-automate/error-handling#configure-run-after)
*   [Azure AI Document Intelligence (Form Recognizer)](https://learn.microsoft.com/en-us/azure/ai-services/document-intelligence/overview)
