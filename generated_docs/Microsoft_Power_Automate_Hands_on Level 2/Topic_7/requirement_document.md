# Requirement Document: Microsoft Power Automate Hands-On Course
## Level 2 - Topic 7: Real-Time Logistics Shipment Tracking Platform

---

> [!NOTE]
> **Working Solution & Workflow Reference**:
> This topic is fully implemented and tested in the Power Platform solution package **`Aish_1_0_0_2`**.
> * Solution Archive: [Aish_1_0_0_2.zip](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Power_Automate_Hands_on%20Level%202/Aish_1_0_0_2.zip)
> * Workflow JSON: [Solution/Workflows/LogisticsTrackingPipeline*.json](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Power_Automate_Hands_on%20Level%202/Solution/Workflows)
> * Publisher Prefix: `crd6a_`

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Level 2 - Real-Time Logistics Shipment Tracking Platform |
| **Course** | Microsoft Power Automate Hands-on - Level 2 (Intermediate) |
| **Target Audience** | Business Analyst / Automation Engineer / Power Platform Developer / Integration Engineer |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | August 22, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The objective of this module is to guide trainees through designing and implementing a high-throughput **Real-Time Logistics Shipment Tracking Platform** in Power Automate. Trainees will develop a solution-aware cloud flow triggered by carrier status webhooks (HTTP Request trigger) that parses live delivery event updates, queries shipment records from an operational Microsoft Dataverse environment, evaluates delivery timings dynamically (calculates time-stamps in-memory to detect delays), updates database rows, logs warnings in Microsoft Dataverse audits, emails customers tracking updates, and escalates critical transit exceptions (>24h delay) to logistics operations channels in Microsoft Teams.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Pre-creating the OneDrive directory `/PowerAutomateWork/Logistics/SyncLogs/` to log run metrics.
    *   Triggering the flow dynamically using an HTTP POST webhook containing carrier tracking parameters.
    *   Implementing JSON payload validation using the **Parse JSON** card.
    *   Provisioning a Microsoft Dataverse tracking table: `crd6a_logisticsshipment`.
    *   Re-querying Microsoft Dataverse records using OData filters on `ShipmentID`.
    *   Calculating date differences in-memory using low-code expressions (`ticks()`, `div()`) to determine delay hours.
    *   Branching logic paths (Condition cards) to evaluate if delivery is delayed or on-time.
    *   Updating Microsoft Dataverse status codes (`OnTime`, `Delayed`, `Escalated`) and locations.
    *   Creating audit rows in Microsoft Dataverse `crd6a_shipmentexceptionaudit` to track logistics warnings.
    *   Sending customer alerts via standard Outlook email connectors.
    *   Escalating exceptions to operations by posting to Microsoft Teams logistics channels.
    *   Integrating Try/Catch scopes to log run exceptions.
*   **Out of Scope:**
    *   Integrating physical GPS tracking device APIs directly.
    *   Creating active shipping carrier label printing services (UPS/FedEx developers APIs).

---

### 3. Target Audience Requirements (Pre-requisites)
*   Successful completion of the **Microsoft Power Automate Hands-on - Level 1** course.
*   An active M365 developer account with Power Automate (Premium enabled to utilize HTTP, Dataverse, and Microsoft Dataverse connectors), OneDrive, and Teams.
*   Access to an active Microsoft Dataverse environment.

---

### 4. Business Requirements Document (BRD)

| ID | Business Requirement | Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-001** | Real-Time Carrier Ingestion | Inbound webhook updates from carriers must be processed instantly to display current shipment statuses. | High |
| **BRD-002** | Automated Delay Identification | The system must calculate expected vs actual delivery times in-memory to flag delayed shipments dynamically. | High |
| **BRD-003** | Observation Exception Registry | Logistics exceptions and delays must log to a central Dataverse compliance audit ledger. | High |
| **BRD-004** | Direct Client Notifications | Customers must receive instant email notifications containing current package status updates and delay warnings. | High |
| **BRD-005** | Warehouse Escalation Alerts | Critical delays (>24 hours) must escalate directly to warehouse logistics channels on Teams to initiate rerouting. | High |

---

### 5. Product Requirements Document (PRD)

| ID | Product Requirement | User Value | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-001** | Carrier Webhook Endpoint | Ingests real-time JSON tracking events from third-party logistics APIs. | High |
| **PRD-002** | In-Memory Date Calculator | Computes the hours difference between date strings using math formulas. | High |
| **PRD-003** | Logistics Ops Alerter | Flags logistics teams on Teams with complete shipment and delay data. | High |
| **PRD-004** | Solution Packaging | Standardizes connections to ensure safe deployment across test/prod environments. | High |

---

### 6. Software Requirements Specification (SRS)

#### 6.1 Functional Requirements

| ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **FR-001** | Webhook Trigger | The flow shall expose a POST endpoint to receive carrier tracking payloads. | High |
| **FR-002** | Schema Parsing | The flow shall parse variables: `ShipmentID`, `Carrier`, `CurrentLocation`, `EventTimestamp`. | High |
| **FR-003** | Dataverse Fetch | The flow shall query Dataverse table `crd6a_logisticsshipment` to retrieve current shipment details. | High |
| **FR-004** | Delay Calculation | The flow shall calculate date differences in-memory between `EventTimestamp` and `EstimatedDeliveryDate`. | High |
| **FR-005** | Overage Check | The flow shall branch based on whether `EventTimestamp` is greater than `EstimatedDeliveryDate`. | High |
| **FR-006** | On-Time Branch | If on-time, update Dataverse status to `OnTime` and locations, email customer, and log audit. | High |
| **FR-007** | Delay Branch | If delayed, update Dataverse status to `Delayed`, email customer, and log audit. | High |
| **FR-008** | Critical Check | If delay exceeds 24 hours, set Dataverse status to `Escalated`, post alert to Teams. | High |
| **FR-009** | System Error Log | If database or API actions fail, the flow shall append exception logs to OneDrive files. | High |

#### 6.2 Non-Functional Requirements

| ID | Category | Requirement | Measurement |
| :--- | :--- | :--- | :--- |
| **NFR-001** | Performance | Webhook ingestion, date calculation, and database updates must execute under 5 seconds. | Execution tracking |
| **NFR-002** | Security | Customer email addresses and Dataverse connections must be managed via solution variables. | Solutions audit |
| **NFR-003** | Accuracy | Date math calculations must return correct integer differences, avoiding negative calculations. | Testing validation |

---

### 7. Technical Requirements

*   **TR-001 (Dataverse Logistics Shipment Table Schema):**
    *   **Entity:** `crd6a_logisticsshipment`

| Column Display Name | Schema / Logical Name | Data Type | Notes |
| :--- | :--- | :--- | :--- |
| **ShipmentID** | `crd6a_shipmentid` | Single Line of Text | Shipment identifier |
| **OrderID** | `crd6a_orderid` | Single Line of Text | Order reference |
| **CarrierName** | `crd6a_carriername` | Single Line of Text | Logistics carrier name |
| **EstimatedDeliveryDate** | `crd6a_estimateddeliverydate` | Date and Time | Expected arrival date/time |
| **CurrentStatus** | `crd6a_currentstatus` | Choice | `In Transit`, `Delayed`, `Out for Delivery`, `Delivered` |
| **TrackingLocation** | `crd6a_trackinglocation` | Single Line of Text | Geographic checkpoint |
| **CustomerEmail** | `crd6a_customeremail` | Single Line of Text | Delivery notification email |
| **LastChecked** | `crd6a_lastchecked` | Date and Time | Telemetry timestamp |

    *   **Shipment Seed Data:**

| ShipmentID | OrderID | CarrierName | EstimatedDeliveryDate | CurrentStatus | TrackingLocation | CustomerEmail |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `SHIP-901` | ORD-4011 | FedEx Express | `2026-09-01 14:00:00` | In Transit | Chicago Hub | client1@logistics.com |
| `SHIP-902` | ORD-4022 | DHL Global | `2026-09-02 18:00:00` | In Transit | Dallas Terminal | client2@freight.com |

*   **TR-002 (Dataverse Schema - `crd6a_shipmentexceptionaudit`):**
    *   Entity System Name: `crd6a_shipmentexceptionaudit`
    *   Columns: `crd6a_auditid` (PK, text), `crd6a_shipmentid` (text), `crd6a_delaydurationhours` (Whole Number), `crd6a_exceptionstatus` (Choice: `Normal`, `Delayed`, `Escalated`, `Error`).

*   **TR-003 (Inbound Webhook JSON Schema):**
    ```json
    {
        "type": "object",
        "properties": {
            "ShipmentID": { "type": "string" },
            "Carrier": { "type": "string" },
            "CurrentLocation": { "type": "string" },
            "EventTimestamp": { "type": "string" }
        },
        "required": ["ShipmentID", "Carrier", "CurrentLocation", "EventTimestamp"]
    }
    ```

*   **TR-004 (OData Dataverse Filter Query):**
    *   Filter query: `ShipmentID eq '@{body('ParseCarrierJSON')?['ShipmentID']}'`

---

### 8. User Stories

| ID | User Story | Acceptance Criteria | Priority | Linked Req |
| :--- | :--- | :--- | :--- | :--- |
| **US-001** | As a Operations Specialist, I want carrier webhook events processed instantly, so that our database matches active package location coordinates. | **Given** a new webhook carrier payload, **When** received, **Then** Dataverse records update status and locations. | High | `FR-001`, `FR-002`, `FR-003` |
| **US-002** | As a Customer, I want email updates when my package location changes, and alerts if my delivery is delayed. | **Given** location or timing updates, **When** checked, **Then** status emails are dispatched to my inbox. | High | `FR-006`, `FR-007` |
| **US-003** | As a Logistics Lead, I want shipments delayed >24 hours escalated to MS Teams, so that we can immediately reroute the package. | **Given** a calculation finding a delay >24 hours, **When** flow runs, **Then** status updates to `Escalated` and Teams is alerted. | High | `FR-008` |

---

### 9. Traceability Matrix

| Requirement Name | BRD Mapping | PRD Mapping | Functional Req | User Story |
| :--- | :--- | :--- | :--- | :--- |
| **Webhook POST Endpoint** | `BRD-001` | `PRD-001` | `FR-001`, `FR-002` | `US-001` |
| **Dataverse Record Query**      | `BRD-001` | — | `FR-003`           | `US-001` |
| **In-Memory Date Sub**   | `BRD-002` | `PRD-002` | `FR-004`, `FR-005` | `US-002`, `US-003` |
| **OData Update Paths**   | `BRD-002`, `BRD-003` | — | `FR-006`, `FR-007` | `US-002` |
| **Teams channel Alert**  | `BRD-005` | `PRD-003` | `FR-008`           | `US-003` |
| **OneDrive Crash Files** | `BRD-001` | — | `FR-009`           | — |

---

### 10. References
*   [Microsoft Power Automate Request Trigger connector reference](https://learn.microsoft.com/en-us/connectors/request/)
*   [Microsoft Dataverse Get rows (V2) parameters](https://learn.microsoft.com/en-us/connectors/dataverse/#get-rows-(v2))
*   [Low-code Date-Time Expression Functions](https://learn.microsoft.com/en-us/azure/logic-apps/workflow-definition-language-functions-reference#date-and-time-functions)
*   [Microsoft Teams Post message action rules](https://learn.microsoft.com/en-us/connectors/teams/#post-message-in-a-chat-or-channel)
