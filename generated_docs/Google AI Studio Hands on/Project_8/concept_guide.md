# 📘 Project 8: Expense Receipt Reader (Image to Table) (ReceiptBox)
## Concept Document (`concept_guide.md`)
### Lead Course Director: Deepesh Jain

---

### Overview
A web app where a user uploads photos of receipts. Gemini reads each one and returns merchant, date, line items, tax and total. The app collects all receipts in one expense table with categories, shows a total by category, and exports to CSV.

**Estimated Time:** 60 – 90 Minutes • **Mode:** Google AI Studio Build Mode

---

### 1. Core Concepts Taught
* **Batch Multimodal Image Extraction:** Uploading multiple JPG/PNG receipts with per-item status (`waiting`, `reading`, `done`, `failed`).
* **Arithmetic Mismatch Validation:** Checking `sum(items) + tax ≈ total` and flagging discrepancies (> 1 unit) with a warning icon.
* **Running Expense Table & Category Aggregation:** Auto-categorizing into Food, Travel, Office, Utilities, Shopping, Other with live totals.
* **Editable Cells & CSV Export:** Allowing inline corrections before downloading `date, merchant, category, tax, total, currency`.

```mermaid
flowchart LR
    Upload["Multi-Receipt Upload<br>(JPG / PNG Thumbnails)"] --> Gemini["Gemini Flash<br>(Vision + Receipt Schema)"]
    Gemini -- "isReceipt = true" --> Check["Mismatch Check<br>(Items + Tax vs Total)"]
    Gemini -- "isReceipt = false" --> Fail["Mark Failed + Reason"]
    Check --> Table["Editable Expenses Table<br>+ Category Total Cards + CSV"]
```
