# Concept Guide: N8N Hands-On Intermediate Assessment
## Topic 5: Loop Processing, Pagination & Rate-Limited Batching

### 🗺️ Document Navigation
**Concept Guide** | [Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_5/requirement_document.md) | [Step-by-Step Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_5/implementation_plan.md) | [Test Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_5/test_plan.md)

---

### 1. The Challenge of Large Datasets & Rate Limits

When syncing thousands of contacts, orders, or logs between enterprise applications, automation engineers face two competing constraints:
1. **API Pagination:** Endpoints rarely return all records in a single response; they return fixed pages (e.g. 10 or 100 items).
2. **Rate Limiting:** Destination APIs (CRM, Email, ERP) enforce rate limits (e.g., maximum 5 requests per second). Exceeding this threshold yields **HTTP 429 Too Many Requests**, dropped connections, and failed syncs.

---

### 2. The n8n Pagination Loop Architecture

In n8n, a pagination loop retrieves data page-by-page until no records remain:

```text
[Init: page=1] ──> [HTTP Request (?page=N)] ──> [IF: records.length > 0?]
                           ▲                               │
                           │ Yes (Increment page)          ▼ No (Done)
                           └─────────────────────── [Merge / Aggregate All Pages]
```

1. **State Tracking:** A counter variable (`currentPage`) is incremented on each pass.
2. **Termination Condition:** An IF node checks whether the received array has `length > 0`. If empty, the loop terminates.
3. **Safety Guard:** Always include a max loop counter (e.g., `page <= 20`) to prevent runaway infinite loops caused by API bugs.

---

### 3. Batching & Throttling with Split in Batches

The **Split in Batches** node breaks a large dataset into bite-sized chunks:

```text
                     ┌────────────────── Loop Output ──────────────────┐
                     ▼                                                 │
[All Records] ──> [Split In Batches (size=5)] ──> [Send Email (x5)] ──> [Wait (2s)]
                     │
                     └────── Done Output ──────> [Summary Node]
```

* **Loop Output:** Emits the current batch of items (e.g., 5 items).
* **Done Output:** Fires only after all batches have been completely processed.
* **Wait Node:** Positioned after processing a batch, pausing execution before looping back to the Split in Batches node. This ensures downstream APIs have time to recover.

> [!NOTE]
> **Key Takeaways**
> * Always centralize batch size and wait intervals in a configuration node.
> * Enable `Continue On Fail` inside loop bodies so a single bad email address does not terminate an entire bulk sync.
> * Ensure the Wait node connects back to the Split in Batches input port to maintain the loop cycle.
