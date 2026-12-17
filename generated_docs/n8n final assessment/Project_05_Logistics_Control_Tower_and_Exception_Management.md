# Requirement Document: n8n Full-Stack Enterprise Automation Engineering
## Project 05: Logistics Control Tower & Exception Management
### Final Enterprise Assessment Specification (Allocated Time: 4 Hours 30 Minutes)

---

### 🗺️ Document Navigation
[Master Assessment Charter](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/n8n%20final%20assessment/00_Master_Final_Assessment_Charter_and_Evaluation_Guide.md) | [Directory README](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/n8n%20final%20assessment/README.md) | [Project 04: Invoice Processing](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/n8n%20final%20assessment/Project_04_Intelligent_Invoice_Processing_and_Finance_Operations.md) | **Project 05: Logistics Control Tower** | [Project 06: E-commerce Engine](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/n8n%20final%20assessment/Project_06_Multi_Channel_Ecommerce_Operations_Engine.md)

---

### 1. Document Control & Executive Charter

| Field | Value |
| :--- | :--- |
| **Document Title** | Project 05: Logistics Control Tower & Exception Management |
| **Course** | n8n Full-Stack Enterprise Automation Engineering |
| **Project Code** | **N8N-FIN-PRJ-05** |
| **Difficulty Level** | Very Hard (Enterprise Logistics & IoT Telemetry Architecture) |
| **Lead Evaluator & Reviewer** | **Deepesh Jain** (Course Lead / Lead Evaluator) |
| **Allocated Practical Time** | **4 Hours 30 Minutes (4.5 Hours)** (Strict Practical Build Timebox) |
| **Passing Score Threshold** | Minimum **75.0 / 100.0 Points** (100% compliance on Zero-Tolerance Gates required) |
| **Business Revenue Model** | Enterprise Setup (₹1,50,000–₹3,50,000) + Monthly Operations Support Retainer |

---

### 🛠️ Upfront Mandatory Toolchain Requirements

```
====================================================================================================
                              MANDATORY PROJECT TOOLCHAIN
====================================================================================================
 [1] WORKFLOW PLATFORM : n8n (v1.40+) — Webhooks, Cron Poller, Code nodes & PostgreSQL nodes
 [2] RELATIONAL DB     : PostgreSQL (Supabase, Neon, Railway, or Docker)
 [3] TRANSPORTER APIS  : Mock Transporter REST Endpoints (Simulating BlueDart / Delhivery / FedEx)
 [4] TIME & ETA ENGINE : Luxon DateTime Engine in JavaScript Code Node (Dynamic ETA & SLA Math)
 [5] MESSAGING GATEWAYS: WhatsApp Business API / Twilio SMS (Customer milestone updates)
 [6] TEAM COLLABORATION: Slack Webhook / Microsoft Teams (Operations exception escalation)
 [7] PROOF OF DELIVERY : n8n Binary File Node (POD signature & document verification)
====================================================================================================
```

---

### 2. Business Problem & Automation Goal

#### 2.1 The Business Problem
Supply chain operations manage thousands of freight consignments across fragmented logistics service providers (LSPs). Disconnected tracking systems cause severe blind spots:
1. **Unidentified Stalled Shipments:** Consignments remain stationary at transit hubs for days without triggering alerts until furious customers complain.
2. **Missed Delivery Windows & False ETAs:** Transporter APIs return static original delivery estimates even when trucks are delayed hundreds of kilometers away.
3. **Missing Proof of Delivery (POD):** Shipments marked "Delivered" lack signed delivery receipts, preventing revenue recognition and exposing shippers to false claims.
4. **Manual Dispatcher Firefighting:** Operations coordinators spend hours manually dialing drivers and pasting tracking numbers into carrier portals.

#### 2.2 The Automation Solution
Candidates must build an autonomous **Logistics Control Tower & Exception Management System** in n8n synthesizing:
* Ingesting real-time tracking events from transporter webhooks and scheduled polling cron jobs.
* Maintaining persistent state for shipments, transporters, checkpoints, and exceptions in PostgreSQL.
* Detecting operational exceptions in real time: Stalled Consignments (> 24h at same hub), Missed Pickups, and Delivery Window Breaches.
* Calculating dynamic revised ETAs based on remaining distance and historical transporter transit velocity using Luxon.
* Triggering tiered escalations based on customer SLA (e.g. Cold-Chain Pharma vs Standard Ground).
* Dispatching automated milestone notifications via WhatsApp / Email with dynamic tracking links.
* Validating Proof of Delivery (POD) image/document attachments and generating automated transporter SLA scorecards.

---

### 3. Architecture & Data Flow Diagram

```mermaid
flowchart TD
    A[Trigger: Transporter Webhook POST /v1/logistics/tracking-event] -->|GPS & Milestone Data| B[Phase 1: Ingest & Normalize Transporter Telemetry]
    A2[Trigger: Scheduled Cron Every 30 Mins] -->|Poll Active Shipments| B2[Phase 1: Poll Transporter REST APIs]
    
    B --> C[Phase 2: Update Checkpoint History in PostgreSQL]
    B2 --> C
    
    C --> D[Phase 3: Autonomous Exception Detection Code Node]
    
    D --> E{Exception Detected?}
    E -->|No: On Track| F[Calculate Current Progress & Update ETA]
    E -->|Stalled > 24 Hours| G[Phase 4: High-Severity Stalled Hub Escalation]
    E -->|Delayed ETA > Contractual SLA| H[Phase 4: Critical SLA Breach Escalation]
    E -->|Status: DELIVERED| I[Phase 5: Proof of Delivery POD Verification Gate]
    
    F --> J[Phase 6: Dispatch Customer Milestone WhatsApp/Email Update]
    
    G --> K[Phase 7: Alert Control Tower Dispatcher on Slack with Hub Coordinates]
    H --> K
    
    I -->|Signed POD Attached| L[Mark Shipment COMPLETED & Close Billing Ledger]
    I -->|Missing POD Attachment| M[Flag MISSED_POD_EXCEPTION & Demand Upload from Carrier]
    
    K --> N[Phase 8: Log Incident in PostgreSQL SLA Penalty Audit Table]
```

---

### 4. Database Schema Specification (`schema.sql`)

```sql
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- 1. Transporters & Carriers Master Table
CREATE TABLE carriers (
    carrier_id VARCHAR(50) PRIMARY KEY,
    carrier_name VARCHAR(100) NOT NULL,
    sla_compliance_rate NUMERIC(5, 2) DEFAULT 100.00,
    contact_email VARCHAR(255) NOT NULL,
    escalation_phone VARCHAR(50)
);

-- 2. Shipments Master Table
CREATE TABLE shipments (
    shipment_id VARCHAR(50) PRIMARY KEY,
    carrier_id VARCHAR(50) REFERENCES carriers(carrier_id),
    customer_name VARCHAR(255) NOT NULL,
    customer_phone VARCHAR(50) NOT NULL,
    customer_email VARCHAR(255) NOT NULL,
    origin_city VARCHAR(100) NOT NULL,
    destination_city VARCHAR(100) NOT NULL,
    priority_tier VARCHAR(50) NOT NULL, -- CRITICAL_COLD_CHAIN, EXPRESS_AIR, STANDARD_GROUND
    current_status VARCHAR(50) NOT NULL, -- IN_TRANSIT, OUT_FOR_DELIVERY, STALLED, DELIVERED, EXCEPTION
    scheduled_eta TIMESTAMP WITH TIME ZONE NOT NULL,
    revised_eta TIMESTAMP WITH TIME ZONE,
    pod_received BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- 3. Checkpoint Tracking Events Table
CREATE TABLE shipment_checkpoints (
    checkpoint_id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    shipment_id VARCHAR(50) REFERENCES shipments(shipment_id),
    hub_name VARCHAR(255) NOT NULL,
    hub_city VARCHAR(100) NOT NULL,
    latitude NUMERIC(10, 6),
    longitude NUMERIC(10, 6),
    event_timestamp TIMESTAMP WITH TIME ZONE NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- 4. Logistics Operational Exceptions Table
CREATE TABLE logistics_exceptions (
    exception_id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    shipment_id VARCHAR(50) REFERENCES shipments(shipment_id),
    exception_type VARCHAR(100) NOT NULL, -- STALLED_AT_HUB, MISSED_PICKUP, SLA_BREACH, MISSING_POD
    severity VARCHAR(50) NOT NULL, -- P1_CRITICAL, P2_HIGH, P3_MEDIUM
    hours_delayed NUMERIC(5, 1) NOT NULL,
    sla_penalty_amount NUMERIC(10, 2) DEFAULT 0.00,
    status VARCHAR(50) DEFAULT 'OPEN', -- OPEN, RESOLVED
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);
```

---

### 5. Technical Specifications & Phase-by-Phase Requirements

#### Phase 1: Tracking Ingestion & Checkpoint Normalization
* **Webhook Trigger:** Listen on `POST /v1/logistics/tracking-event`.
* **Telemetry Normalization:**
  * Extract carrier code, tracking number, timestamp, current location, and milestone event.
  * Standardize event timestamp to Luxon UTC ISO 8601 (`DateTime.fromISO(timestamp).toUTC().toISO()`).
  * Insert checkpoint record into PostgreSQL `shipment_checkpoints`.

#### Phase 2 & 3: Autonomous Exception Detection Code Node
* **The Control Tower Algorithm:**
  * Fetch last two checkpoints for the shipment:
    1. **Stalled Consignment Check:** If `currentCheckpoint.hub_name == previousCheckpoint.hub_name` AND `Date.now() - previousCheckpoint.event_timestamp > 86,400,000` (24 hours elapsed at same transit hub):
       * Flag exception: `STALLED_AT_HUB` (Severity: `P2_HIGH`).
    2. **Dynamic Revised ETA Calculation:**
       * In Code node, compute expected transit time based on average speed ($45\text{ km/h}$) and remaining route distance.
       * If `revisedEta > scheduledEta`:
         * Calculate delay: `hoursDelayed = (revisedEta - scheduledEta) / 3600000`.
         * If `priority_tier == "CRITICAL_COLD_CHAIN"` and `hoursDelayed > 2.0`:
           * Flag `P1_CRITICAL` immediate escalation.

#### Phase 4 & 7: Operational Escalations & Slack Control Room
* **Escalation Dispatcher:**
  * If `P1_CRITICAL` exception occurs:
    * Dispatch interactive Slack card to Logistics Operations room detailing: Shipment ID, Carrier, Consignee, Delay Hours, and Direct Driver Contact.
    * Record incident in `logistics_exceptions` table with calculated SLA penalty ($₹1,500$ per hour of cold-chain delay).

#### Phase 5: Proof of Delivery (POD) Reconciliation Gate
* **Delivery Verification:**
  * When carrier reports status `DELIVERED`:
    * Verify existence of binary file attachment (`podDocument` or signature image).
    * If POD attachment is present: Set `pod_received = true`, mark status `COMPLETED`, and notify customer.
    * If status is `DELIVERED` but POD binary is missing: Set status `EXCEPTION`, flag `MISSING_POD_EXCEPTION`, and dispatch automated request to carrier API.

#### Phase 6: Automated Customer Messaging (WhatsApp / Email)
* **Milestone Alerts:**
  * On `OUT_FOR_DELIVERY`: Send WhatsApp message to consignee phone (+E.164) with live driver tracking link.
  * On `DELIVERED`: Send confirmation email with embedded POD signature image.

---

### 6. Synthetic Mock Payloads & Test Assets

#### Transporter Webhook Payload (`POST /v1/logistics/tracking-event`)
```json
{
  "carrierId": "CARRIER-DELHIVERY",
  "shipmentId": "SHP-2026-99120",
  "hubName": "Bhiwandi Central Sortation Facility",
  "hubCity": "Bhiwandi",
  "latitude": 19.2967,
  "longitude": 73.0631,
  "statusCode": "IN_TRANSIT",
  "eventTimestamp": "2026-10-28T10:15:00Z"
}
```

---

### 7. Rigorous Test Matrix (5 Scenarios)

| Test ID | Scenario | Input Conditions | Expected Behavior |
| :---: | :--- | :--- | :--- |
| **TC-01** | **Normal Milestone Progression** | Shipment moves from Hub A to Hub B within schedule. | Checkpoint recorded; status updated; ETA remains valid; WhatsApp notice sent to consignee. |
| **TC-02** | **Stalled Shipment Detection (> 24h)** | Shipment recorded at Bhiwandi Hub for 26 consecutive hours. | Exception `STALLED_AT_HUB` flagged; Slack alert triggered; carrier notified to inspect trailer. |
| **TC-03** | **Cold-Chain Critical SLA Breach** | Pharma shipment delayed by 3.5 hours; revised ETA > scheduled ETA. | Severity P1 flagged; ₹5,250 penalty logged; phone escalation triggered to carrier ops lead. |
| **TC-04** | **Missing POD on Delivery** | Carrier marks `DELIVERED` without binary POD image. | Flagged `MISSING_POD_EXCEPTION`; billing hold applied; automated API demand sent to carrier. |
| **TC-05** | **Valid Delivery with POD** | Carrier posts delivery with valid signed PDF POD. | Marked `COMPLETED`; customer receives email with POD attached; carrier SLA score updated. |

---

### 8. Evaluator's Secret Grilling & Defense Guide (Deepesh Jain)
* **Question 1:** *"Why is it essential to store latitude and longitude in checkpoints rather than relying purely on city names?"*
  * **Expected Answer:** Logistics hubs frequently bear the same regional name (e.g., "Delhi Hub 1", "Delhi Hub 2"). Exact GPS coordinates allow mathematical distance calculations (Haversine formula) to verify true transit motion and calculate accurate remaining transit hours.
* **Question 2:** *"How does your workflow ensure that duplicate tracking webhooks sent by the carrier API do not corrupt the checkpoint audit history?"*
  * **Expected Answer:** The checkpoints table enforces a composite unique constraint on `(shipment_id, hub_name, event_timestamp)`. If an upstream carrier retries an identical webhook, the database query executes `ON CONFLICT DO NOTHING`, guaranteeing idempotency.

