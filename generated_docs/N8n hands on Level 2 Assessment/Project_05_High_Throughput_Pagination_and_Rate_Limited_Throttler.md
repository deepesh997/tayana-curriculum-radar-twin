# Requirement Document: n8n Automation Engineering (Level 2 / Intermediate)
## Project 05: High-Throughput Omnichannel Catalog Harvester & Rate-Limited Throttler (Topic 5)

### 🗺️ Document Navigation
[Master Assessment Charter](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20Level%202%20Assessment/00_Master_Assessment_Charter_and_Requirements.md) | [Project 04: Support Router](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20Level%202%20Assessment/Project_04_Intelligent_Support_Ticket_Triage_and_SLA_Router.md) | **Project 05: Catalog Harvester** | [Project 06: Customer 360](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20Level%202%20Assessment/Project_06_Customer_360_Multi_Source_and_PDF_Financials.md)

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: High-Throughput Omnichannel Catalog Harvester & Rate-Limited Throttler |
| **Course** | n8n Automation Engineering — Level 2 / Intermediate |
| **Curriculum Topic** | **Topic 5: Loop Processing, Pagination & Rate-Limited Batching** |
| **Project Code** | **N8N-L2-PRJ-05** |
| **Level / Complexity** | Intermediate–Advanced (Looping, Pagination & Throttling) |
| **Status** | Approved for Candidate Assessment |
| **Lead Evaluator & Reviewer** | **Deepesh Jain** |
| **Allocated Timeframe** | **2.0 Hours** (Time-Boxed Practical Assessment) |
| **Passing Score Threshold** | Minimum **70.0 / 100.0 Points** (100% compliance on Zero-Tolerance Gates) |

---

### 2. Business Problem & Automation Goal

#### 2.1 The Business Problem
Omnichannel retail enterprises synchronize catalog inventory across multiple e-commerce marketplaces (Shopify, Amazon, WooCommerce). The product catalog exceeds 10,000 SKUs. When automation workflows attempt to retrieve all records at once or loop rapidly through API endpoints without throttling, downstream marketplace APIs trigger `HTTP 429 Too Many Requests` rate-limit errors and temporarily blacklist the enterprise API key.

#### 2.2 The Automation Goal
Build an automated, resilient pagination and rate-limited catalog harvesting pipeline in n8n strictly using **Topic 5** competencies:
1. **Cursor/Offset Pagination Loop:** Incrementally harvest catalog pages using dynamic `cursor` / `offset` query parameters until all records are retrieved (`hasMore == false`).
2. **Loop Exit Guardrail:** Implement an explicit iteration counter ceiling (max 10 pages) to strictly prevent infinite looping (Zero-Tolerance Gate 4).
3. **Chunking & Throttling:** Use the `Split in Batches` node to partition records into chunks of 10 items, combined with an n8n `Wait` node pausing 1,500ms between batches to adhere to vendor API quotas.
4. **Rate Limit Recovery:** Configure `Continue on Fail` and a conditional check for HTTP 429 responses, parsing `Retry-After` headers for dynamic backoff.

---

### 3. Architecture & Data Flow Diagram

```mermaid
flowchart TD
    A[Schedule / Manual Trigger: Initiate Catalog Harvest] --> B[Code Node: Initialize Cursor & Page Counter]
    B --> C[HTTP Request: Fetch Product Page limit=20]
    C --> D[Code Node: Accumulate Page Records & Inspect 'nextCursor']
    D --> E{IF Node: Has More Pages AND Counter < 10?}
    E -->|Yes - More Pages| F[Wait Node: 1500ms Throttling Pacer]
    F --> C
    E -->|No - Harvest Complete| G[Split in Batches Node: Batch Size = 10 Items]
    G --> H[Code Node: Transform & Normalize Product Inventory Line]
    H --> I[HTTP Request: Push Normalized Batch to Mock Marketplace API]
    I --> G
    G -->|Done All Batches| J[Code Node: Output Final Harvest Statistics Summary]
```

---

### 4. Input Schema & Free Mock APIs

#### Paginated API Mock Response ([DummyJSON Products](https://dummyjson.com/products?limit=10&skip=0))
```json
{
  "products": [
    { "id": 1, "title": "Wireless Headset", "price": 99.99, "stock": 45 },
    { "id": 2, "title": "Mechanical Keyboard", "price": 129.50, "stock": 18 }
  ],
  "total": 100,
  "skip": 0,
  "limit": 10
}
```

---

### 5. Detailed Functional Requirements (FR)

* **FR-PAG-501 (Dynamic Pagination Loop):**
  * Start with `skip = 0`, `limit = 10`.
  * After each HTTP request, check if `skip + limit < total`. If true, set `skip = skip + limit` and loop.
* **FR-PAG-502 (Infinite Loop Guardrail):**
  * Maintain `pageCount`. If `pageCount >= 10`, exit the loop immediately regardless of `total` (ensuring Zero-Tolerance Gate 4 compliance).
* **FR-PAG-503 (Throttling Pacer):**
  * Insert a `Wait` node with a 1.5-second interval between successive page requests to prevent rate violations.
* **FR-PAG-504 (Batch Chunking):**
  * Feed accumulated products into `Split in Batches` with batch size = 5.
  * Iterate through each batch to simulate syncing to secondary channels.
* **FR-PAG-505 (Execution Metrics):**
  * Output summary JSON containing `totalPagesHarvested`, `totalItemsSynced`, and `elapsedSeconds`.

---

### 6. Test Verification Matrix

* **TC-001 (Multi-Page Harvest):** Run harvest against paginated mock returning 30 items. Verify loop executes 3 times, pauses 1.5s between calls, and processes all 30 items.
* **TC-002 (Safety Guardrail Ceiling):** Simulate an API that always returns `hasMore = true`. Verify workflow safely terminates after exactly 10 pages without hanging.
* **TC-003 (Empty Catalog Zero Handling):** Run against mock endpoint returning `total = 0`. Verify workflow exits cleanly without entering batch processing.

---

### 7. Evaluation & Candidate Defense Checklist
- [ ] Explicit exit condition verified; zero risk of infinite execution (Gate 4 Compliance).
- [ ] Wait node effectively paces outbound HTTP requests.
- [ ] Live execution run presented to **Deepesh Jain** showing loop counts and batch outputs.
