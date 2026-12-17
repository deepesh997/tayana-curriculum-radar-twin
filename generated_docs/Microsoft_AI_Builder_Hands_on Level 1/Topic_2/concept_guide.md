# Concept Guide: Intelligent Invoice Processing
## Topic 2: Prebuilt Document Extraction Architecture

---

### 1. The Prebuilt Invoice Processing Model

The AI Builder **Invoice Processing model** is a pre-trained, turnkey deep learning model developed by Microsoft using advanced Optical Character Recognition (OCR) and Natural Language Processing (NLP). It is trained across hundreds of thousands of international invoice layouts in multiple languages.

```
┌────────────────────────────────────────────────────────────────────────┐
│               PREBUILT INVOICE PROCESSING ARCHITECTURE                 │
├────────────────────────────────────────────────────────────────────────┤
│ 1. DOCUMENT INGESTION                                                  │
│    • PDF, PNG, JPEG, TIFF (Max 20 MB, Up to 2,000 pages)               │
│                                                                        │
│ 2. OCR TEXT RECOGNITION LAYER                                          │
│    • Detects printed & handwritten text, coordinates, bounding boxes   │
│                                                                        │
│ 3. COGNITIVE ENTITY RECOGNITION                                        │
│    • Identifies semantic labels: Vendor, InvoiceID, Tax, Total, Date   │
│                                                                        │
│ 4. TABLE EXTRACTION ENGINE                                             │
│    • Reconstructs dynamic multi-line item grids with columns & rows    │
│                                                                        │
│ 5. CONFIDENCE SCORING ENGINE                                           │
│    • Returns probability decimals (0.00 to 1.00) for every field token │
└────────────────────────────────────────────────────────────────────────┘
```

---

### 2. Extracted Fields Reference

The prebuilt invoice model returns over 30 standardized dynamic tokens:

| Token Name | Data Type | Description |
| :--- | :--- | :--- |
| `InvoiceId` | String | The unique identifier or invoice number printed on the bill. |
| `VendorName` | String | The legal trade name of the supplier issuing the bill. |
| `VendorTaxId` | String | Supplier VAT, GST, or Tax Registration number. |
| `InvoiceDate` | Date (YYYY-MM-DD) | The official billing date of invoice issuance. |
| `DueDate` | Date (YYYY-MM-DD) | The payment deadline specified by vendor terms. |
| `SubTotal` | Float / Currency | Pre-tax net total of all products and services. |
| `TotalTax` | Float / Currency | Sum of all sales taxes, VAT, or tariffs. |
| `InvoiceTotal` | Float / Currency | Final gross payable balance due. |
| `LineItems` | Array of Objects | Dynamic array containing line descriptions, unit prices, quantities, and totals. |

---

### 3. Common Beginner Pitfalls

1. **Passing corrupted or 0-byte files:** Always verify file size $> 0$ bytes before calling AI Builder.
2. **Ignoring Confidence Scores:** Never write low-confidence predictions directly into accounting ledgers without guardrails.
3. **Leaving PII Unmasked:** Invoices contain sensitive commercial banking details. Always configure Secure Inputs & Outputs in production.

---

### 📚 Ready to Build? Step-by-Step Hands-on Implementation
This concept guide provides the conceptual foundations and cognitive architecture. To construct the live cloud flow step-by-step with exact action parameters, WDL expressions, Adaptive Cards, and visual flow designer cards, open the companion:

👉 **[Implementation Plan: Hands-On 2](./implementation_plan.md)**
