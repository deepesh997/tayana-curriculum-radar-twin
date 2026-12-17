# Requirement Document: n8n Full-Stack API Integration Engineering
## Project Specification: Omnichannel E-Commerce Inventory, Tax Nexus & Order Fulfillment Mesh (Omni-Mesh)
### Comprehensive Hands-On Assessment (API Knowledge Universe Topics 1–11 + API Hands-On Topics 1–10 + n8n Level 1 & Level 2)

---

### 🗺️ Document Navigation
[Master Assessment Charter & Evaluation Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_API_Integration_Hands_On_Level_1_and_Level_2_Assessment/00_Master_Assessment_Charter_and_Evaluation_Guide.md) | [Directory README](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_API_Integration_Hands_On_Level_1_and_Level_2_Assessment/README.md) | [Project 04: Freight-Sync](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_API_Integration_Hands_On_Level_1_and_Level_2_Assessment/Project_04_Global_Maritime_Freight_and_Customs_Orchestrator.md) | **Project 05: Omni-Mesh** | [Project 06: Cat-Claim-GW](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8N_API_Integration_Hands_On_Level_1_and_Level_2_Assessment/Project_06_InsurTech_Catastrophe_Claims_and_Reinsurance_Gateway.md)

---

### 1. Document Control & Executive Charter

| Field | Value |
| :--- | :--- |
| **Document Title** | Project Requirement: Omnichannel E-Commerce Inventory, Tax Nexus & Order Fulfillment Mesh (Omni-Mesh) |
| **Course** | n8n Full-Stack API Integration Engineering (Level 1 & Level 2 Cumulative) |
| **Project Code** | **N8N-API-ECOM-PRJ-05** |
| **Industry Domain** | Enterprise Retail, Omnichannel E-Commerce, 3PL Warehousing & Multi-Jurisdiction Tax |
| **Difficulty Level** | Very Hard (EAN-13 Checksum, Volumetric Split-Fulfillment, Compound Tax & 3PL CRUD) |
| **Lead Evaluator & Reviewer** | **Deepesh Jain** (Course Lead / Lead Evaluator) |
| **Allocated Practical Time** | **4 Hours 30 Minutes (4.5 Hours)** (Strict Practical Build Timebox) |
| **Oral Defense Time** | **15 Minutes** (Mandatory Live Architecture & Code Grilling with Deepesh Jain) |
| **Passing Score Threshold** | Minimum **75.0 / 100.0 Points** (100% compliance across all 5 Zero-Tolerance Gates required) |
| **Target Candidate** | E-Commerce Integration Engineers, Retail API Developers, ERP/WMS Automation Architects |

---

### 🛠️ Upfront Mandatory Toolchain Requirements

```
====================================================================================================
                              MANDATORY PROJECT TOOLCHAIN SPECIFICATION
====================================================================================================
 [1] WORKFLOW PLATFORM : n8n (v1.40+) — Webhooks, HTTP Request, Code, Merge, Split in Batches, Wait
 [2] RELATIONAL DB     : PostgreSQL (Supabase, Neon, Railway, or local Docker) with full DDL schema
 [3] API TESTING SUITE : Postman Desktop Client (Exported Collection v2.1 with parameterized tests)
 [4] CRYPTOGRAPHIC LIB : Node.js "crypto" module inside n8n Code nodes (HMAC, timingSafeEqual, SHA-256)
 [5] MULTI-PROTOCOL    : GraphQL Warehouse Stock Mock + 3PL/OMS REST Mock + Storefront Webhook
 [6] DOCUMENT PARSER   : n8n native "Extract from File" (Binary PDF Supplier Commercial Invoice)
 [7] OPS ALERTS        : Slack Webhook (#fulfillment-ops) & Gmail SMTP (Customer/3PL Dispatch)
 [8] HUMAN-IN-THE-LOOP : n8n Form Trigger / Webhook Callback (High-Value Split-Shipment Override)
====================================================================================================
```

---

### 2. Business Problem & Executive Architecture Overview

#### 2.1 The Enterprise Problem Statement
Global omnichannel retailers process flash-sale surges across web storefronts, mobile apps, and B2B portals backed by regional 3PL warehouses:
1. **Duplicate Order Overselling & Webhook Spoofing:** Storefront checkout webhooks frequently fire twice during gateway timeouts. Without timing-safe HMAC-SHA256 verification and stateful deduplication, retailers ship duplicate high-value electronics or oversell negative stock.
2. **Multi-Protocol Retail Silos (GraphQL + REST + Binary PDF):** Multi-warehouse SKU stock levels reside in a **GraphQL Inventory Hub**, 3PL warehouse fulfillment dispatches require full **REST CRUD** endpoints, and drop-ship supplier packing slips arrive as **binary PDF commercial invoices**.
3. **Corrupted Barcodes, Dimensional Weight & Compound Tax Math:** Invalid EAN-13 barcodes halt automated conveyor sorters. Furthermore, calculating billable courier weight requires comparing **Actual Weight vs. Volumetric (Dimensional) Weight**, and cross-border jurisdictions (e.g., Quebec QST / Canadian GST / EU VAT) enforce compound tax rates where penny rounding errors break accounting ledgers.
4. **3PL Rate Quotas & OAuth2 Expiry:** Peak Black Friday order bursts trigger HTTP 429 rate throttling and OAuth2 token stampedes against 3PL APIs.
5. **High-Value Fraudulent Split Shipments:** Automatically dispatching split orders exceeding $10,000 across multiple warehouses without an Operations Manager HITL gate exposes the merchant to chargeback losses.

#### 2.2 The Automation Solution
Candidates must engineer **Omni-Mesh** in n8n synthesizing:
* **API Integration Knowledge Universe (Topics 1–11)**, **API Integration Hands On (Topics 1–10)**, and **n8n Level 1 & Level 2 Hands On**.
* **The "Hidden Engineering Elements" (Tough Practical Challenges):**
  1. **Constant-Time HMAC-SHA256 Verification** via `crypto.timingSafeEqual` + $\pm 300\text{s}$ replay window + idempotency mutex.
  2. **EAN-13 / GTIN-13 Modulo-10 Check-Digit Validator** rejecting corrupted SKU barcodes before WMS ingestion.
  3. **Dimensional (Volumetric) Shipping Weight & Multi-Warehouse Split-Allocation Algorithm** (`(L * W * H) / 5000` vs actual kg).
  4. **Deterministic Compound Multi-Jurisdiction Tax Engine** using integer-cent math (eliminating IEEE-754 floating-point drift).
  5. **RFC 5988 `Link` Header Cursor Pagination** syncing catalog stock deltas with Base64 cursor decoding and adaptive Wait pacing.
  6. **OAuth2 Token Mutex Spin-Lock** + Full REST CRUD (`POST`, `PUT`, `PATCH`, `DELETE`) + Hot 503 Failover to Backup 3PL + Postgres DLQ.

---

### 3. End-to-End System Architecture Diagram

```mermaid
flowchart TD
    A[Trigger: Storefront Order Webhook POST /v1/oms/order-paid] -->|Raw Payload & Headers| B[Phase 1: Timing-Safe HMAC-SHA256 Verification]
    B -->|Signature Invalid| X1[HTTP 401 Unauthorized & Terminate]
    B -->|Signature Valid| C[Phase 2: Bi-Directional Replay Window +/- 300s]
    C -->|Drift > 300s| X2[HTTP 403 REPLAY_ATTACK & Drop]
    C -->|Fresh| D[Phase 1: Return Immediate HTTP 202 Accepted]
    D --> E[Phase 2: Static State Mutex Deduplication Cache]
    E -->|Duplicate Order ID| X3[Drop Duplicate & Log Audit]
    E -->|Unique Order| F[Phase 3: Upstream GraphQL Multi-Warehouse Stock Query]
    F --> G[Phase 4: Binary PDF Supplier Packing Slip Extraction + Subtotal Checksum]
    G --> H[Phase 5: EAN-13 Validator, Volumetric Weight, Integer-Cent Tax & +E.164 Hygiene]
    H --> I{Phase 6: Fulfillment Value & Split Routing}
    I -->|Order >= $10,000 or 3+ Warehouse Split| J[Phase 7: Mandatory Ops Manager HITL Gate]
    I -->|Standard Fulfillment| K[Phase 8: RFC 5988 Paginated 3PL Catalog Sync Loop]
    J -->|Manager Approves Dispatch| L[Phase 9: Coordinated 3PL & OMS REST CRUD]
    J -->|Manager Cancels Order| M[Log Cancellation & Release Stock]
    L -->|POST /fulfillments| L1[POST Create 3PL Fulfillment Wave]
    L -->|PUT /inventory/sku| L2[PUT Replace Hard-Allocated Stock Level]
    L -->|PATCH /orders/status| L3[PATCH Update Order to ALLOCATED]
    L -->|DELETE /reservations| L4[DELETE Clear Soft Cart Lock]
    K --> N[Phase 10: 3-Stream Composite Key Merge Triangulation]
    L1 --> N
    L2 --> N
    L3 --> N
    L4 --> N
    N --> O[Phase 10: OAuth2 Mutex Sync & Hot 503 Backup 3PL Failover]
    O -->|200 OK| P[Persist to PostgreSQL & Alert #fulfillment-ops]
    O -->|503 Exhausted / 400 Poison Pill| Q[Route to oms_dead_letter_queue & P1 Alert]
```

---

### 4. Database Schema Specification (`schema.sql`)

```sql
CREATE TABLE IF NOT EXISTS omnichannel_orders (
    order_id                VARCHAR(64) PRIMARY KEY,
    ean13_barcode           VARCHAR(13) NOT NULL,
    ean13_valid             BOOLEAN NOT NULL,
    assigned_warehouses     JSONB NOT NULL,
    billable_weight_kg      NUMERIC(8, 2) NOT NULL,
    subtotal_cents          BIGINT NOT NULL,
    tax_cents               BIGINT NOT NULL,
    grand_total_cents       BIGINT NOT NULL,
    customer_phone_e164     VARCHAR(20) NOT NULL,
    customer_email          VARCHAR(128) NOT NULL,
    fulfillment_status      VARCHAR(32) NOT NULL CHECK (fulfillment_status IN ('ALLOCATED', 'PENDING_HITL', 'CANCELLED', 'BACKORDERED')),
    ordered_at_utc          TIMESTAMPTZ NOT NULL,
    processed_at_utc        TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS wms_api_telemetry (
    telemetry_id            SERIAL PRIMARY KEY,
    order_id                VARCHAR(64) NOT NULL,
    http_method             VARCHAR(10) NOT NULL,
    endpoint_path           VARCHAR(255) NOT NULL,
    http_status_code        INT NOT NULL,
    latency_ms              INT NOT NULL,
    failover_used           BOOLEAN DEFAULT FALSE,
    recorded_at_utc         TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS oms_dead_letter_queue (
    dlq_id                  SERIAL PRIMARY KEY,
    order_id                VARCHAR(64),
    error_classification    VARCHAR(64) NOT NULL,
    http_status_code        INT,
    raw_payload             JSONB NOT NULL,
    error_message           TEXT NOT NULL,
    retry_attempts          INT DEFAULT 0,
    quarantined_at_utc      TIMESTAMPTZ DEFAULT NOW()
);

CREATE INDEX idx_oms_status ON omnichannel_orders (fulfillment_status);
CREATE INDEX idx_oms_dlq_class ON oms_dead_letter_queue (error_classification);
```

---

### 5. Phase-by-Phase Technical Requirements

#### 🔒 Phase 1 & 2: Async HTTP 202 Intake, Timing-Safe HMAC-SHA256 & Replay Mutex
* Webhook `POST /v1/oms/order-paid` validates `x-oms-signature-sha256` via `crypto.timingSafeEqual` and enforces `|now - x-oms-timestamp| <= 300,000ms`. Returns immediate `HTTP 202 Accepted`.
* Deduplicate by SHA-256 fingerprint of `orderId + checkoutNonce` in `$getWorkflowStaticData('global').seenOrders`.

#### 📦 Phase 3: Upstream GraphQL Multi-Warehouse Inventory Query
* Issue `POST /graphql` with variables `{"sku": "{{ $json.sku }}", "requestedQty": {{ $json.quantity }}}` returning stock counts across `WH-EAST-NJ`, `WH-WEST-NV`, and `WH-EU-DE` plus dimensional box specs (`lengthCm`, `widthCm`, `heightCm`, `actualWeightKg`).

#### 📄 Phase 4: Binary PDF Supplier Packing Slip Extraction & Checksum
* Ingest `packing_slip.pdf` using native `Extract from File (PDF)`.
* Extract Packing Slip ID (`PS-3PL-[0-9]{6}`), Dispatch Date (`DD/MM/YYYY` converted via Luxon to UTC ISO 8601), itemized SKU quantities/unit prices, and verify computed subtotal equals the `INVOICE_SUBTOTAL_CENTS` footer.

#### 🧠 Phase 5: EAN-13 Check-Digit, Volumetric Weight, Integer-Cent Compound Tax & Hygiene
1. **EAN-13 Modulo-10 Check-Digit Algorithm:**
   * Multiply digits at even 0-based indices (`0,2,4,6,8,10`) by `1` and odd indices (`1,3,5,7,9,11`) by `3`. Compute `(10 - (sum % 10)) % 10` and verify equality against digit index `12`. Valid test code: `4006381333931`.
2. **Dimensional (Volumetric) vs Actual Weight:**
   $$\text{VolumetricWeight}_{\text{kg}} = \frac{L_{\text{cm}} \times W_{\text{cm}} \times H_{\text{cm}}}{5000}, \quad \text{BillableWeight}_{\text{kg}} = \max(\text{ActualWeight}_{\text{kg}}, \text{VolumetricWeight}_{\text{kg}})$$
3. **Integer-Cent Compound Tax Math (No Float Drift):**
   * Compute federal tax `fedTax = Math.round(subtotalCents * fedRate)` and compound regional tax `regTax = Math.round((subtotalCents + fedTax) * regRate)` (e.g., 5% GST + 9.975% QST compound).
4. **Customer Contact Hygiene:** Format customer SMS number to `+E.164` and reject disposable email domains (`mailinator.com`, `tempmail.org`).

#### 🚦 Phase 6 & 7: Mandatory Ops Manager HITL Gate
* If `grand_total_cents >= 1000000` ($10,000+) OR fulfillment splits across 3+ warehouses: pause for Operations Manager HITL approval before creating 3PL fulfillment waves.

#### 🛠️ Phase 8 & 9: OAuth2 Mutex & Multi-Method 3PL/OMS REST CRUD
* Maintain 3PL OAuth2 Bearer token in `$getWorkflowStaticData('global').wmsToken` with 60s safety buffer and concurrency spin-lock.
* Execute 4 HTTP verbs:
  1. `POST /v1/3pl/fulfillments` — Create pick/pack wave per assigned warehouse.
  2. `PUT /v1/inventory/{{ $json.sku }}` — Idempotently replace hard-allocated inventory snapshot.
  3. `PATCH /v1/oms/orders/{{ $json.orderId }}` — Transition order status to `ALLOCATED`.
  4. `DELETE /v1/oms/reservations/{{ $json.cartReservationId }}` — Purge temporary checkout lock.

#### 🔄 Phase 10: RFC 5988 Pagination, Composite Key Merge, Hot Failover & Postgres DLQ
* Paginate 3PL catalog delta feed (`GET /v2/3pl/inventory-deltas`) via RFC 5988 `Link` headers, Base64 cursor decoding, and adaptive Wait pacing.
* Triangulate 3 streams (Order Webhook + GraphQL Warehouse Stock + PDF Packing Slip) via **Merge Node** on composite key `orderId + sku`.
* Error Taxonomy: `HTTP 400` $\rightarrow$ non-retry DLQ (`POISON_PILL_400`); `HTTP 429` $\rightarrow$ jittered exponential backoff; `HTTP 500/503` $\rightarrow$ **Hot Failover** to Secondary Backup 3PL, then `oms_dead_letter_queue`.

---

### 6. Synthetic Mock Payloads, GraphQL Schemas & Test Assets

#### 6.1 Inbound Storefront Order Payload (`POST /v1/oms/order-paid`)
```json
{
  "orderId": "ORD-2026-77821",
  "checkoutNonce": "NONCE-8812AB",
  "cartReservationId": "RES-99021",
  "sku": "ELEC-LAPTOP-PRO16",
  "ean13Barcode": "4006381333931",
  "quantity": 6,
  "unitPriceCents": 210000,
  "taxJurisdiction": "CA-QC",
  "customerPhone": "+1 (514) 555-0148",
  "customerEmail": "buyer@montreal-tech.ca",
  "orderedAt": "2026-11-18T10:00:00Z"
}
```
*Shared Secret for HMAC-SHA256:* `OMNI_MESH_HMAC_SECRET_2026`

#### 6.2 Mock GraphQL Upstream Response (`POST /graphql`)
```json
{
  "data": {
    "skuInventory": {
      "sku": "ELEC-LAPTOP-PRO16",
      "dimensionsCm": { "length": 50, "width": 40, "height": 15 },
      "actualWeightKg": 3.4,
      "warehouses": [
        { "code": "WH-EAST-NJ", "available": 4 },
        { "code": "WH-WEST-NV", "available": 5 }
      ]
    }
  }
}
```

#### 6.3 Synthetic Binary Packing Slip PDF Text
```text
======================================================================
                  3PL SUPPLIER COMMERCIAL PACKING SLIP
======================================================================
Slip ID       : PS-3PL-778210
Order Ref     : ORD-2026-77821
Dispatch Date : 18/11/2026
SKU           : ELEC-LAPTOP-PRO16 | Qty: 6 | Unit Cents: 210000
INVOICE_SUBTOTAL_CENTS: 1260000
======================================================================
```

#### 6.4 Mock RFC 5988 Pagination Headers
* **Page 1:** `Link: <https://api.3pl-hub.internal/v2/inventory-deltas?cursor=ZGVsdGFfcGFnZV8y>; rel="next"`, `X-RateLimit-Remaining: 5`, `X-RateLimit-Reset: 1795000120`
* **Page 2 (Terminal):** No `Link` header; returns final SKU inventory sync confirmation.

---

### 7. Rigorous Test Execution Matrix (7 Mandatory Test Scenarios)

| Test ID | Scenario Name | Input Conditions | Expected Workflow Behavior | Verification Evidence |
| :---: | :--- | :--- | :--- | :--- |
| **TC-01** | **Happy Path High-Value Split Order** | Valid HMAC, EAN-13 `4006381333931`, Qty 6 ($12,600), Manager approves. | HTTP 202 returned; volumetric weight 6.0 kg > 3.4 kg; split NJ(4)+NV(2); compound tax calculated; CRUD executed; Postgres updated. | Execution ID, `omnichannel_orders` row, `wms_api_telemetry` rows. |
| **TC-02** | **HMAC Forgery Rejection** | Tampered `x-oms-signature-sha256` header. | `crypto.timingSafeEqual` rejects with HTTP 401; immediate abort. | Execution log stopping at Phase 1. |
| **TC-03** | **Replay Window Violation** | Timestamp 7 minutes stale (`now - 420,000ms`). | Rejected with HTTP 403 `REPLAY_WINDOW_VIOLATION`. | Execution log showing drift check. |
| **TC-04** | **Duplicate Checkout Prevention** | Same `orderId + checkoutNonce` submitted twice. | Second request dropped by `$getWorkflowStaticData` mutex cache. | Second Execution ID terminating at Phase 2. |
| **TC-05** | **Invalid EAN-13 Barcode Rejection** | Barcode `4006381333939` (invalid check digit). | Caught in Phase 5; quarantined to `oms_dead_letter_queue` as `INVALID_EAN13_BARCODE`. | DLQ row showing `ean13_valid = FALSE`. |
| **TC-06** | **Primary 3PL 503 Hot Failover** | Primary 3PL API returns HTTP 503. | Seamlessly routes to Secondary Backup 3PL; logs `failover_used = TRUE`. | Telemetry row + execution canvas proof. |
| **TC-07** | **WMS 400 Poison Pill Non-Retry** | Invalid warehouse bin code returns HTTP 400. | Zero retries; quarantined immediately as `POISON_PILL_400`. | DLQ row showing `retry_attempts = 0`. |

---

### 8. Step-by-Step Implementation Verification Checklist

- [ ] **Phase 1 & 2:** HTTP 202 immediate intake, `crypto.timingSafeEqual` HMAC check, $\pm 300\text{s}$ replay window, and `$getWorkflowStaticData` deduplication.
- [ ] **Phase 3 & 4:** GraphQL inventory query + native PDF packing slip extraction with Luxon UTC date and integer-cent subtotal checksum.
- [ ] **Phase 5:** EAN-13 modulo-10 check-digit validator, volumetric vs actual weight math, integer-cent compound tax math, and `+E.164` hygiene.
- [ ] **Phase 6 & 7:** Ops Manager HITL approval gate for high-value / multi-warehouse split orders.
- [ ] **Phase 8 & 9:** OAuth2 60s-buffer token mutex + 4 REST verbs (`POST`, `PUT`, `PATCH`, `DELETE`).
- [ ] **Phase 10:** RFC 5988 cursor pagination, 3-stream composite key Merge, 429 jittered backoff, 503 Hot Failover, and PostgreSQL DLQ.

---

### 9. Evaluator's Secret Grilling & Defense Guide (Deepesh Jain)

* **Question 1:** *"Why did you perform all monetary tax calculations in integer cents (`BIGINT`) instead of JavaScript floating-point dollars?"*
  * **Expected Answer:** IEEE-754 binary floating-point arithmetic cannot represent decimal fractions like `0.1` or `0.09975` exactly (`0.1 + 0.2 === 0.30000000000000004`). Across thousands of orders, floating-point drift causes penny discrepancies that break ERP general ledger reconciliation. Integer-cent math with explicit `Math.round` guarantees penny-exact accounting.
* **Question 2:** *"Why do couriers bill on `Math.max(actualWeight, volumetricWeight)` and how did your split-order algorithm handle a 6-unit order when `WH-EAST-NJ` only had 4 units?"*
  * **Expected Answer:** Large lightweight boxes consume aircraft/truck volume even if light; `50*40*15/5000 = 6.0 kg` exceeds the `3.4 kg` actual weight, so billable weight is `6.0 kg` per unit. The allocation loop greedily drains 4 units from the closest warehouse (`WH-EAST-NJ`) and allocates the remaining 2 units to `WH-WEST-NV`, issuing separate fulfillment waves.
* **Question 3:** *"Why must the `DELETE /reservations/{id}` call only execute AFTER `PUT /inventory/{sku}` succeeds?"*
  * **Expected Answer:** Deleting the soft cart reservation before hard-allocating stock creates a race-condition window where another checkout could claim the same 6 units, causing overselling.
