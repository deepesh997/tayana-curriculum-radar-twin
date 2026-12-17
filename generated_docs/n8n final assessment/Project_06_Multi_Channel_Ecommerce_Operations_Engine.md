# Requirement Document: n8n Full-Stack Enterprise Automation Engineering
## Project 06: Multi-Channel E-Commerce Operations Engine
### Final Enterprise Assessment Specification (Allocated Time: 4 Hours 30 Minutes)

---

### 🗺️ Document Navigation
[Master Assessment Charter](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/n8n%20final%20assessment/00_Master_Final_Assessment_Charter_and_Evaluation_Guide.md) | [Directory README](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/n8n%20final%20assessment/README.md) | [Project 05: Logistics Control Tower](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/n8n%20final%20assessment/Project_05_Logistics_Control_Tower_and_Exception_Management.md) | **Project 06: E-Commerce Engine** | [Project 07: RFP Intelligence](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/n8n%20final%20assessment/Project_07_Enterprise_RFP_and_Proposal_Intelligence_System.md)

---

### 1. Document Control & Executive Charter

| Field | Value |
| :--- | :--- |
| **Document Title** | Project 06: Multi-Channel E-Commerce Operations Engine |
| **Course** | n8n Full-Stack Enterprise Automation Engineering |
| **Project Code** | **N8N-FIN-PRJ-06** |
| **Difficulty Level** | Hard (Multi-Channel Inventory Mutex & Order Operations) |
| **Lead Evaluator & Reviewer** | **Deepesh Jain** (Course Lead / Lead Evaluator) |
| **Allocated Practical Time** | **4 Hours 30 Minutes (4.5 Hours)** (Strict Practical Build Timebox) |
| **Passing Score Threshold** | Minimum **75.0 / 100.0 Points** (100% compliance on Zero-Tolerance Gates required) |
| **Business Revenue Model** | Setup Fee (₹75,000–₹1,50,000) + Monthly SaaS/Support Retainer |

---

### 🛠️ Upfront Mandatory Toolchain Requirements

```
====================================================================================================
                              MANDATORY PROJECT TOOLCHAIN
====================================================================================================
 [1] WORKFLOW PLATFORM : n8n (v1.40+) — Webhooks, Code nodes, Switch & PostgreSQL nodes
 [2] RELATIONAL DB     : PostgreSQL (Supabase, Neon, Railway, or Docker) with Transaction Locking
 [3] STORE WEBHOCKS    : Mock Shopify / WooCommerce / Amazon Multi-Channel Webhook Ingestion
 [4] PAYMENT GATEWAY   : Mock Stripe / Razorpay Webhook & Refund REST API
 [5] FULFILLMENT API   : Mock Shipping API (Simulating Shiprocket / EasyPost / Bluedart)
 [6] NOTIFICATIONS     : Gmail SMTP (HTML Customer Order Summaries) & Slack Webhook (Exceptions)
 [7] HUMAN APPROVAL    : n8n Form Trigger / Webhook Approval Callback Node (Refund Authorization)
====================================================================================================
```

---

### 2. Business Problem & Automation Goal

#### 2.1 The Business Problem
Omnichannel retailers selling across Shopify, Amazon, WooCommerce, and physical retail stores encounter inventory and operational synchronization chaos:
1. **Flash-Sale Inventory Overselling:** Multiple channels draw from the same warehouse stock. Without atomic inventory locking, concurrent checkout webhooks decrement inventory simultaneously, selling out-of-stock items and resulting in high cancellation penalties.
2. **Webhook Replay Storms:** Storefront platforms retry order webhooks on network blips. Without idempotency checking, duplicate orders are dispatched to warehouses.
3. **Multi-Warehouse Routing Bottlenecks:** Orders are naively routed to distant warehouses, inflating shipping costs and delivery times.
4. **Unregulated Automated Returns:** Automatically issuing refunds without checking return item inspection logs leads to refund fraud.

#### 2.2 The Automation Solution
Candidates must build an event-driven **Multi-Channel E-Commerce Operations Engine** in n8n that:
* Ingests order webhooks from multiple storefront channels (Shopify, WooCommerce, Amazon).
* Implements strict idempotency checking using PostgreSQL to guarantee zero duplicate orders.
* Executes **Atomic Inventory Decrementation** with race-condition prevention (`available_stock >= requested_qty`).
* Routes orders dynamically to the nearest regional fulfillment center based on stock availability and customer zip code.
* Dispatches tracking events to shipping provider APIs (generating mock airway bills).
* Manages customer return requests with a mandatory **Human-in-the-Loop (HITL) Refund Approval Gate**.
* Reconciles daily channel revenue and generates executive operational summaries.

---

### 3. Architecture & Data Flow Diagram

```mermaid
flowchart TD
    A[Trigger: Channel Order Webhook POST /v1/ecommerce/order-intake] -->|Order JSON| B[Phase 1: Order Idempotency Check in PostgreSQL]
    B -->|Duplicate Order ID| X1[Acknowledge HTTP 200 & Suppress Duplicate Processing]
    B -->|Unique Order| C[Phase 2: Atomic Inventory Reservation Code/SQL Node]
    
    C -->|Stock Check: available_stock >= qty| D{Stock Available in Warehouse?}
    
    D -->|Yes: Stock Reserved| E[Phase 3: Nearest Regional Fulfillment Center Routing]
    D -->|No: Out of Stock| F[Phase 4: Split Fulfillment / Backorder Holding Queue & Alert]
    
    E -->|Warehouse Assigned| G[Phase 5: HTTP Request Generate Shipping Label with Carrier]
    G -->|AWB Generated| H[Phase 6: Update PostgreSQL Order Ledger with Tracking Details]
    
    H --> I[Phase 7: Dispatch HTML Order Confirmation Email to Customer]
    
    J[Trigger: Return Request Webhook POST /v1/ecommerce/return-intake] --> K[Phase 8: Return Inspection Evaluation]
    K --> L{Inspection Passed & Eligible for Refund?}
    
    L -->|Yes: Pending Refund Approval| M[Phase 9: Mandatory Finance Approval Gate Slack/Form]
    L -->|No: Damaged/Ineligible| N[Reject Return & Notify Customer]
    
    M -->|Human Approves| O[Execute Tool: Stripe/Razorpay Refund API & Update DB]
    M -->|Human Declines| N
```

---

### 4. Database Schema Specification (`schema.sql`)

```sql
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- 1. Warehouses Master Table
CREATE TABLE warehouses (
    warehouse_id VARCHAR(50) PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    state VARCHAR(50) NOT NULL,
    pincode_prefix VARCHAR(10) NOT NULL
);

-- 2. Master Product Inventory Table (With Atomic Constraint)
CREATE TABLE inventory (
    sku VARCHAR(50) PRIMARY KEY,
    product_name VARCHAR(255) NOT NULL,
    warehouse_id VARCHAR(50) REFERENCES warehouses(warehouse_id),
    total_stock INT NOT NULL,
    reserved_stock INT DEFAULT 0,
    available_stock INT GENERATED ALWAYS AS (total_stock - reserved_stock) STORED,
    unit_price NUMERIC(10, 2) NOT NULL,
    CONSTRAINT check_stock_non_negative CHECK (total_stock >= reserved_stock)
);

-- 3. Multi-Channel Orders Master Table
CREATE TABLE ecommerce_orders (
    order_id VARCHAR(100) PRIMARY KEY,
    channel_source VARCHAR(50) NOT NULL, -- SHOPIFY, WOOCOMMERCE, AMAZON
    customer_email VARCHAR(255) NOT NULL,
    customer_phone VARCHAR(50) NOT NULL,
    shipping_pincode VARCHAR(20) NOT NULL,
    total_amount NUMERIC(10, 2) NOT NULL,
    fulfillment_status VARCHAR(50) DEFAULT 'PROCESSING', -- PROCESSING, ALLOCATED, SHIPPED, BACKORDER, CANCELLED
    assigned_warehouse_id VARCHAR(50) REFERENCES warehouses(warehouse_id),
    tracking_awb VARCHAR(100),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- 4. Order Line Items Table
CREATE TABLE order_line_items (
    item_id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    order_id VARCHAR(100) REFERENCES ecommerce_orders(order_id),
    sku VARCHAR(50) REFERENCES inventory(sku),
    quantity INT NOT NULL,
    price_per_unit NUMERIC(10, 2) NOT NULL
);

-- 5. Customer Returns & Refunds Table
CREATE TABLE customer_returns (
    return_id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    order_id VARCHAR(100) REFERENCES ecommerce_orders(order_id),
    return_reason VARCHAR(255) NOT NULL,
    inspection_passed BOOLEAN DEFAULT FALSE,
    refund_amount NUMERIC(10, 2) NOT NULL,
    refund_status VARCHAR(50) DEFAULT 'PENDING_APPROVAL', -- PENDING, APPROVED, REJECTED
    approved_by VARCHAR(100),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);
```

---

### 5. Technical Specifications & Phase-by-Phase Requirements

#### Phase 1: Webhook Ingestion & Strict Idempotency Check
* **Trigger:** Webhook `POST /v1/ecommerce/order-intake`.
* **Idempotency Gate:** Query `ecommerce_orders` where `order_id = input.orderId`.
* If order already exists, return immediate HTTP 200: `{"status": "DUPLICATE_ORDER_ACKNOWLEDGED"}` and terminate.

#### Phase 2: Atomic Inventory Reservation Engine
* **Concurrency Locking in SQL Node:**
  * For each line item in order:
    ```sql
    UPDATE inventory 
    SET reserved_stock = reserved_stock + $quantity 
    WHERE sku = $sku AND (total_stock - reserved_stock) >= $quantity 
    RETURNING available_stock;
    ```
  * If the update returns 0 rows (insufficient stock), rollback transaction, set order status to `BACKORDER`, and dispatch an inventory alert to operations.

#### Phase 3 & 4: Nearest Regional Fulfillment Center Routing
* **Fulfillment Routing in Code Node:**
  * Inspect `shipping_pincode` (e.g. prefix `560` for Bengaluru, `400` for Mumbai, `110` for Delhi).
  * Route order to warehouse with matching regional prefix containing stock.
  * Update `ecommerce_orders.assigned_warehouse_id`.

#### Phase 5 & 6: Shipping Provider Dispatch & Tracking Persistence
* **HTTP Dispatch:** Call mock shipping endpoint (`POST /v1/shipping/generate-label`) with package weight, destination address, and assigned warehouse.
* Receive mock AWB (e.g., `AWB-EXP-992144`).
* Update `ecommerce_orders` status to `ALLOCATED` and save `tracking_awb`.

#### Phase 7: Customer Communication
* **Confirmation Email:** Send dynamic HTML order confirmation email to `customer_email` detailing itemized line items, estimated delivery date, and live tracking button.

#### Phase 8 & 9: Returns Processing & Human Refund Approval Gate
* **Return Webhook:** Listen at `POST /v1/ecommerce/return-intake`.
* If warehouse inspection is verified (`inspection_passed = true`):
  * Trigger interactive **Human Approval Gate (Slack / Form)** for the finance team.
  * Form details: Order ID, Customer, Return Reason, Refund Amount.
  * Only upon human approval: Call Payment Gateway Refund API (`POST /v1/payments/refund`) and restock inventory (`reserved_stock = reserved_stock - quantity`).

---

### 6. Synthetic Mock Payloads & Test Assets

#### Inbound Multi-Channel Order Payload (`POST /v1/ecommerce/order-intake`)
```json
{
  "orderId": "ORD-SHOPIFY-88129",
  "channelSource": "SHOPIFY",
  "customerEmail": "arjun.verma@gmail.com",
  "customerPhone": "+91 98450 11928",
  "shippingPincode": "560034",
  "totalAmount": 3499.00,
  "lineItems": [
    { "sku": "SKU-SMARTWATCH-01", "quantity": 1, "pricePerUnit": 3499.00 }
  ],
  "submittedAt": "2026-10-28T11:00:00Z"
}
```

---

### 7. Rigorous Test Matrix (5 Scenarios)

| Test ID | Scenario | Input Conditions | Expected Behavior |
| :---: | :--- | :--- | :--- |
| **TC-01** | **Happy Path Inbound Order** | Sufficient stock in Bengaluru warehouse; pincode 560034. | Idempotency verified; stock reserved atomically; routed to Bengaluru warehouse; AWB generated; email dispatched. |
| **TC-02** | **Duplicate Order Webhook Suppression** | Submitting identical `ORD-SHOPIFY-88129` within 10 seconds. | PostgreSQL detects existing order ID; returns HTTP 200; suppresses duplicate inventory deduction. |
| **TC-03** | **Out-of-Stock Backorder Gate** | Inbound order requesting 10 units when available stock is 2. | SQL atomic check rejects reservation; order marked `BACKORDER`; operations Slack alerted. |
| **TC-04** | **Return Request with Human Refund Approval** | Return submitted with `inspection_passed = true`. | Interactive Slack card sent to finance manager; manager approves; refund executed via payment API. |
| **TC-05** | **Failed Item Inspection Return Rejection** | Return submitted with `inspection_passed = false` (item damaged by user). | Refund bypassed; return marked `REJECTED`; explanation email sent to customer. |

---

### 8. Evaluator's Secret Grilling & Defense Guide (Deepesh Jain)
* **Question 1:** *"How does your SQL query prevent race-condition overselling if two webhooks decrement stock at the exact same millisecond?"*
  * **Expected Answer:** We use a conditional atomic SQL update `SET reserved_stock = reserved_stock + $qty WHERE (total_stock - reserved_stock) >= $qty`. PostgreSQL executes row-level write locks atomically. If remaining stock is insufficient, zero rows are affected, preventing overselling without requiring complex distributed locks.
* **Question 2:** *"Why is it critical to record both total_stock and reserved_stock instead of just decrementing total_stock directly?"*
  * **Expected Answer:** Orders can be cancelled or fail payment authorization before physical warehouse packing. Maintaining a separate `reserved_stock` counter allows quick release of inventory without polluting physical on-hand warehouse audit numbers.

