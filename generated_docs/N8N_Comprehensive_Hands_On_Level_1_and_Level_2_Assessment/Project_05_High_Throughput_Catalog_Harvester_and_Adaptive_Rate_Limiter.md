# Requirement Document: n8n Full-Stack Automation Engineering
## Project 05: High-Throughput E-Commerce Catalog Harvester & Adaptive Rate Limiter
### Cumulative Hands-On Assessment (Level 1 & Level 2)

---

### 🗺️ Document Navigation
[Master Assessment Charter](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_Comprehensive_Hands_On_Level_1_and_Level_2_Assessment/00_Master_Assessment_Charter_and_Evaluation_Guide.md) | [Directory README](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_Comprehensive_Hands_On_Level_1_and_Level_2_Assessment/README.md) | [Project 04: ITSM SLA Router](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_Comprehensive_Hands_On_Level_1_and_Level_2_Assessment/Project_04_Intelligent_ITSM_Service_Desk_and_Working_Hours_SLA_Router.md) | **Project 05: Catalog Harvester & Adaptive Limiter** | [Project 06: Customer 360](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_Comprehensive_Hands_On_Level_1_and_Level_2_Assessment/Project_06_Enterprise_Customer_360_and_Ragged_Tree_Normalizer.md)

---

### 1. Document Control & Executive Charter

| Field | Value |
| :--- | :--- |
| **Document Title** | Project 05: High-Throughput Catalog Harvester & Adaptive Rate Limiter |
| **Course** | n8n Full-Stack Automation Engineering (Cumulative Level 1 & Level 2) |
| **Project Code** | **N8N-CUMULATIVE-PRJ-05** |
| **Industry Domain** | E-Commerce Retail Merchandising & Market Intelligence |
| **Lead Evaluator & Reviewer** | **Deepesh Jain** (Course Lead / Lead Evaluator) |
| **Allocated Practical Time** | **2.5 Hours** (Time-Boxed Practical Build & Verification) |
| **Passing Score Threshold** | Minimum **75.0 / 100.0 Points** (100% compliance on Zero-Tolerance Gates required) |
| **External Dependencies** | Zero Paid APIs. Uses local n8n instance, HTTP Request looping, and mock catalog APIs. |

---

### 2. Business Problem & Automation Goal

#### 2.1 The Business Problem
A global retail intelligence network synchronizes product catalog pricing and inventory availability across 200 competitor webstores every night. Engineering teams struggle with brittle scraping pipelines:
1. **Opaque Header Cursor Pagination:** Modern enterprise e-commerce APIs do not return simple page numbers. Instead, pagination cursors are embedded within RFC 5988 `Link` response headers containing opaque Base64-encoded binary tokens.
2. **Quota Violations & IP Bans (HTTP 429):** Static wait timers either run too slow (taking 14 hours per sync) or too fast, triggering upstream IP bans and rate-limit penalties.
3. **Array Memory Bloat:** Loading tens of thousands of catalog records simultaneously into memory crashes n8n worker instances.

#### 2.2 The Automation Solution
Candidates must architect a **High-Throughput E-Commerce Catalog Harvester & Adaptive Rate Limiter** in n8n synthesizing:
* **Level 1 Foundations:** Scheduled Cron Trigger, Split in Batches processing, HTTP Request node configuration, Google Sheets/Database catalog upsert, and executive summary email alerts.
* **Level 2 Architecture:** Loop exit condition handling, Luxon date formatting, error taxonomy classification, and node-level Continue on Fail.
* **Adaptive Rate Limiting & Header Pagination:**
  * Parse RFC 5988 `Link` headers containing `rel="next"` URLs and decode opaque Base64 cursor tokens (`Buffer.from(cursor, 'base64').toString('utf8')`).
  * In a custom JavaScript **Code Node**, implement an **Adaptive Token-Bucket Rate Limiting Engine** inspecting upstream response headers (`X-RateLimit-Limit`, `X-RateLimit-Remaining`, and `X-RateLimit-Reset` epoch seconds).
  * Dynamically calculate the precise sleep duration passed to an n8n **Wait Node**:
    $$\text{SleepDuration} = \max\left(500, \frac{(\text{ResetEpoch} \times 1000) - \text{Date.now()}}{\max(1, \text{RemainingQuota})}\right)$$
  * Handle HTTP 429 throttling via `Retry-After` header extraction and exponential backoff with full randomized jitter.

---

### 3. Architecture & Data Flow Diagram

```mermaid
flowchart TD
    A[Trigger: Scheduled Cron Daily at 02:00 AM] -->|Initialize State| B[Phase 1: Set Initial API Endpoint & Empty Cursor]
    
    B --> C[Phase 2: HTTP Request Fetch Catalog Page Include Headers]
    C -->|Capture Response Body & Headers| D{HTTP Status Code Check}
    
    D -->|200 OK| E[Phase 3: Adaptive Rate Limiter Code Node Inspect X-RateLimit Headers]
    D -->|429 Rate Limited| F[Phase 4: Extract Retry-After Header & Apply Jittered Backoff]
    F --> C
    
    E -->|Calculate Dynamic Sleep Interval| G[Phase 5: Dynamic Wait Node Pacing]
    G --> H[Phase 6: RFC 5988 Link Header Parser & Base64 Decoder Code Node]
    
    H -->|Extract Page Items| I[Phase 7: Split in Batches Looping 25 items/batch]
    I --> J[Phase 8: Upsert Products to Google Sheets / Supabase Master Catalog]
    
    J -->|Chunk Done| I
    I -->|All Items in Page Saved| K{Phase 6: Does Link Header Contain rel='next'?}
    
    K -->|Yes: Cursor Present| L[Update Next URL Parameter]
    L --> C
    K -->|No: Terminal Page / HTTP 204| M[Phase 9: Aggregate Sync Metrics & Dispatch Email Digest]
```

---

### 4. Technical Specifications & Phase-by-Phase Requirements

#### Phase 1 & 2: Scheduled Trigger & HTTP Request with Headers
* **Trigger:** Scheduled Cron node (configured for scheduled execution or manual test trigger).
* **HTTP Node Setup:** Target mock catalog API `GET /v2/products`. Enable `Include Response Headers: True` and `Continue on Fail: True`.

#### Phase 3: Adaptive Rate Limiting Engine
* **Header Inspection in Code Node:**
  * Extract headers: `x-ratelimit-remaining`, `x-ratelimit-reset`, `x-ratelimit-limit`.
  * If `x-ratelimit-remaining < 15`:
    * Calculate dynamic delay:
      $$\text{delayMs} = \max\left(1000, \frac{(\text{resetEpoch} \times 1000) - \text{Date.now()}}{\text{remaining}}\right)$$
    * Assign `sleepMs = delayMs` to throttle subsequent iterations smoothly.
  * If `x-ratelimit-remaining >= 15`:
    * Assign minimum baseline delay: `sleepMs = 500` ms.

#### Phase 4: HTTP 429 Throttling & Full-Jitter Backoff
* **Backpressure Recovery:**
  * If HTTP 429 received:
    * Inspect `retry-after` header (seconds).
    * If missing, apply exponential backoff with full jitter:
      $$\text{backoffMs} = \min\left(30000, 2000 \times 2^{\text{attempt}}\right) + (\text{Math.random()} \times 1500)$$
    * Wait and retry current request (maximum 3 retry attempts before aborting to DLQ).

#### Phase 5 & 6: RFC 5988 Link Parser & Opaque Cursor Decoder
* **Header Token Extraction:**
  * Inspect `response.headers['link']`:
    `Link: <https://api.catalog.internal/v2/products?cursor=ZXhwX3BhZ2Uy>; rel="next"`
  * In a JavaScript **Code Node**, use regex: `/<([^>]+)>;\s*rel="next"/`.
  * Extract the query parameter `cursor`.
  * Decode Base64 token: `Buffer.from(cursor, 'base64').toString('utf8')`.
  * Log the decoded checkpoint: e.g. `page_checkpoint_002`.
  * **Termination Condition:** If `Link` header is missing or does not contain `rel="next"`, or if HTTP status is 204 No Content, set `hasMorePages = false` and break the loop. Include a hard circuit limit of 10 pages maximum.

#### Phase 7 & 8: Batch Chunking & Database Persistence
* **Processing Items:**
  * Pass current page items into `Split in Batches` (chunk size: 25 items).
  * Upsert product items into Google Sheets / Supabase (`SKU`, `ProductName`, `Category`, `PriceUSD`, `StockQty`, `LastUpdatedIso`).

#### Phase 9: Harvest Analytics & Digest Notification
* **Consolidated Reporting:**
  * When pagination completes, calculate: Total Pages Harvested, Total Products Processed, Total Rate-Limit Pauses Encountered.
  * Send formatted HTML completion email to Merchandising Operations.

---

### 5. Synthetic Mock Payloads & Test Headers

#### Mock Catalog API Response — Page 1
```http
HTTP/1.1 200 OK
Content-Type: application/json
Link: <https://api.catalog.internal/v2/products?cursor=ZXhwX2NhdGFsb2dfcGFnZTI=>; rel="next"
X-RateLimit-Limit: 100
X-RateLimit-Remaining: 8
X-RateLimit-Reset: 1793185300
```
```json
{
  "products": [
    { "sku": "PROD-A101", "name": "Wireless Noise-Canceling Headphones", "price": 199.99, "stock": 45 },
    { "sku": "PROD-B202", "name": "Smart Fitness Tracking Watch", "price": 129.50, "stock": 120 }
  ]
}
```

#### Mock Catalog API Response — Page 2 (Terminal Page)
```http
HTTP/1.1 200 OK
Content-Type: application/json
X-RateLimit-Limit: 100
X-RateLimit-Remaining: 75
X-RateLimit-Reset: 1793185360
```
*(No Link header returned; signals end of pagination).*
```json
{
  "products": [
    { "sku": "PROD-C303", "name": "Mechanical Gaming Keyboard RGB", "price": 89.00, "stock": 18 },
    { "sku": "PROD-D404", "name": "Ultra-HD 4K Curved Monitor 27-inch", "price": 349.99, "stock": 30 }
  ]
}
```

---

### 6. Rigorous Test Matrix (5 Scenarios)

| Test ID | Scenario | Input Conditions | Expected Behavior |
| :---: | :--- | :--- | :--- |
| **TC-01** | **Multi-Page Cursor Traversal** | Page 1 returns `Link: ...rel="next"`; Page 2 returns no Link header. | Workflow fetches Page 1; extracts cursor; decodes Base64; fetches Page 2; recognizes terminal state; terminates cleanly. |
| **TC-02** | **Dynamic Adaptive Pacing** | `X-RateLimit-Remaining` drops to 5. | Code node calculates increased sleep delay (> 1500ms); dynamically feeds Wait node; preserves rate-limit quota. |
| **TC-03** | **HTTP 429 Throttle Recovery** | API mock returns HTTP 429 with `Retry-After: 3`. | Workflow catches 429; applies backoff delay; successfully retries request; zero lost records. |
| **TC-04** | **Base64 Cursor Decoding Proof** | Opaque cursor `ZXhwX2NhdGFsb2dfcGFnZTI=` decoded. | Code node decodes string to `exp_catalog_page2` and logs verified checkpoint. |
| **TC-05** | **Loop Safety Limit Breaker** | API perpetually returns identical `rel="next"` links. | Circuit breaker trips at 10 iterations; breaks loop; logs `MAX_PAGINATION_LIMIT_REACHED`. |

---

### 7. Evaluator's Secret Grilling & Defense Guide (Deepesh Jain)
* **Question 1:** *"Why did you decode the Base64 cursor token in your Code node rather than passing it blindly back to the API?"*
  * **Expected Answer:** In enterprise systems, opaque cursors contain internal state (e.g. timestamps, table primary keys, page offsets). Decoding allows the automation pipeline to log granular telemetry, detect duplicate cursor loops (stuck pagination), and verify that the API is actually progressing forward.
* **Question 2:** *"Explain why adaptive rate limiting based on `X-RateLimit-Remaining` is superior to static wait delays."*
  * **Expected Answer:** A static 2-second delay wastes enormous time when quotas are full (e.g. 90% quota unused). Conversely, if external traffic spikes, a static delay will still breach the quota. Adaptive limiting adjusts proportionally, running at maximum safe velocity.

