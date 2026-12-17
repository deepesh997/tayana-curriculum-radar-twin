# 📋 Project 8: Expense Receipt Reader (Image to Table) (ReceiptBox)
## Requirement Document (`requirement_document.md`)
### Lead Course Director: Deepesh Jain

---

### 1. Project Scope
A web app where a user uploads photos of receipts. Gemini reads each one and returns merchant, date, line items, tax and total. The app collects all receipts in one expense table with categories, shows a total by category, and exports to CSV.

### 2. Functional & Non-Functional Requirements
| ID | Requirement | Priority | Acceptance Criteria |
| :---: | :--- | :---: | :--- |
| **REQ-01** | Multi-File Upload & Thumbnails | Must Have | Drag-and-drop and picker for multiple JPG/PNG files; shows thumbnails with `waiting`, `reading`, `done`, `failed` status. |
| **REQ-02** | Expenses Table & Detail Drawer | Must Have | Rows show date, merchant, category, tax, total, status; clicking a row shows line items and receipt image. |
| **REQ-03** | Non-Receipt & Unreadable Handling | Must Have | Marks invalid/unreadable images `failed` with `readabilityNote` without blocking other receipts. |
| **REQ-04** | Arithmetic Mismatch Warning | Nice to Have | Flags rows with a yellow warning icon + difference if `sum(qty * price) + tax` differs from `total` by > 1 unit. |
| **REQ-05** | Editable Table, Totals & CSV | Nice to Have | Inline cell editing, top category total cards, and `"Download CSV"` export. |
| **REQ-06** | Filters & UI Polish | Nice to Have | Clean finance green/white tabular UI, sample receipt button, skeleton loader, date filter, merchant search, delete row. |

### 3. Security & Error-Handling Gates
* Never hardcode `GEMINI_API_KEY` in client code or GitHub commits.
* Hide sensitive details (card numbers) on test receipts; validate JPG/PNG before calling Gemini.
* Parse JSON safely with 1 automatic retry before marking a receipt `failed`.
