# Concept Guide: N8N Hands-On Intermediate Assessment
## Topic 10: Operational Data Management with Google Sheets

### 🗺️ Document Navigation
**Concept Guide** | [Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_10/requirement_document.md) | [Step-by-Step Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_10/implementation_plan.md) | [Test Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_10/test_plan.md)

---

### 1. Google Sheets as an Operational Database

While relational databases (PostgreSQL, MySQL) dominate core enterprise infrastructure, **Google Sheets** remains the operational command center for thousands of businesses due to its accessibility, ease of sharing, and visual familiarity.

However, using a spreadsheet as an automated backend introduces architectural constraints:
* **Rate Limits:** Google Sheets API limits read/write requests to 300 per minute per project (60 per minute per user).
* **Race Conditions:** Simultaneous writes to the same row can overwrite each other unless managed carefully.
* **Schema Rigidity:** Missing column headers or altered column names break field mappings.

---

### 2. Tabular Mutation Patterns: Read, Update, and Append

```text
[Incoming Order] ──> [Query Sheet (Find by SKU)] ──> [Evaluate Stock]
                                                           │
                      ┌────────────────────────────────────┴────────────────────────────────────┐
                      ▼ Sufficient Stock                                                        ▼ Insufficient Stock
            [Update Row: New Stock]                                                            [Reject Order]
                      │
            [Append Row: Orders Ledger]
                      │
            Stock <= Reorder Level?
            ┌─────────┴─────────┐
            ▼ Yes               ▼ No
     [Procurement Alert]     [Continue]
```

1. **Lookup (Read):** Query the inventory tab matching the incoming `SKU`.
2. **Row Update (PUT):** Update specific columns in the identified row without touching other row fields.
3. **Row Append (POST):** Add a new immutable transaction row to the bottom of the ledger sheet.

---

### 3. Handling API Quotas and Batching

To avoid hitting Google's 60 requests/minute quota:
* Batch reads and writes together rather than firing individual requests per item.
* Utilize n8n's **Split in Batches** with controlled pauses when processing bulk spreadsheet updates.

> [!NOTE]
> **Key Takeaways**
> * Always verify stock on-hand before updating spreadsheets to prevent negative inventory counts.
> * Use matching keys (like `SKU` or `OrderID`) rather than hardcoded row numbers (e.g. `Row 4`) because sorting the sheet shifts row numbers.
> * Separate operational master data (Inventory) from transactional event streams (Orders).
