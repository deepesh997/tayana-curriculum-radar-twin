# Requirement Document: Microsoft Power Automate Hands-On Course
## Level 2 - Topic 3: E-Commerce Order & Fulfillment Platform

---

> [!NOTE]
> **Working Solution & Workflow Reference**:
> This topic is fully implemented and tested in the Power Platform solution package **`Aish_1_0_0_2`**.
> * Solution Archive: [Aish_1_0_0_2.zip](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Power_Automate_Hands_on%20Level%202/Aish_1_0_0_2.zip)
> * Workflow JSON: [Solution/Workflows/ECommerceOrderProcessor*.json](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Power_Automate_Hands_on%20Level%202/Solution/Workflows)
> * Publisher Prefix: `crd6a_`

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Level 2 - E-Commerce Order & Fulfillment Platform |
| **Course** | Microsoft Power Automate Hands-on - Level 2 (Intermediate) |
| **Target Audience** | Business Analyst / Automation Engineer / Power Platform Developer / Integration Engineer |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | August 22, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The objective of this module is to guide trainees through designing and implementing a high-reliability, multi-system **E-Commerce Order & Fulfillment Platform** in Power Automate. Trainees will build an event-driven flow triggered by inbound order webhooks (HTTP Request trigger) that parses the order JSON structure, verifies stock levels in a Microsoft Dataverse inventory database, checks customer payment status via a billing API, branches execution depending on checks, writes Dataverse fulfillment entries, registers auditable events in Microsoft Dataverse, and triggers customer notifications via Outlook.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Pre-creating the OneDrive directory `/PowerAutomateWork/Orders/SyncLogs/` to capture pipeline error reports.
    *   Triggering the flow dynamically using the premium **When an HTTP request is received** trigger (Webhook).
    *   Implementing schema-locked parsing using the **Parse JSON** data operation card.
    *   Provisioning two Microsoft Dataverse tables: `crd6a_productinventory` (stock levels) and `Tbl_Fulfillments` (processed orders).
    *   Querying and updating stock quantities in Microsoft Dataverse using OData parameters.
    *   Executing HTTP GET requests against a mock billing API endpoint to verify payment transactions.
    *   Branching logical flow paths (Condition cards) based on stock availability and payment status.
    *   Updating Dataverse audit table `crd6a_orderaudit` to log status choices (`Success`, `OutOfStock`, `PaymentFailed`, `SystemError`).
    *   Sending customer notification emails via standard **Office 365 Outlook** connector.
    *   Implementing Try/Catch exception handling to catch API outages and write logs to OneDrive.
*   **Out of Scope:**
    *   Developing custom front-end storefront websites.
    *   Integrating production payment gateways (e.g., Stripe, PayPal API tokens).
    *   Configuring complex active warehousing logistics shipments (FedEx/UPS tracking APIs).

---

### 3. Target Audience Requirements (Pre-requisites)
*   Successful completion of the **Microsoft Power Automate Hands-on - Level 1** course.
*   An active M365 developer account with Power Automate (Premium enabled to utilize HTTP webhook, Dataverse, and Microsoft Dataverse connectors) and OneDrive.
*   Access to an active Microsoft Dataverse environment.

---

### 4. Business Requirements Document (BRD)

| ID | Business Requirement | Rationale | Priority |
| :--- | :--- | :--- | :--- |
| **BRD-001** | Instant Order Capture | E-commerce orders must be processed instantly upon creation to reduce shipment times. | High |
| **BRD-002** | Inventory Integrity | The workflow must check real-time warehouse inventory tables to prevent selling out-of-stock items. | High |
| **BRD-003** | Fraud & Payment Guard | Orders must not be released to fulfillment unless the associated payment status is validated. | High |
| **BRD-004** | Redundant Auditing | Every order transaction cycle must log to a secure CRM database (Dataverse) for customer service lookup. | High |
| **BRD-005** | Customer Notifications | Customers must receive instant email notifications containing transaction details and tracking numbers. | High |

---

### 5. Product Requirements Document (PRD)

| ID | Product Requirement | User Value | Priority |
| :--- | :--- | :--- | :--- |
| **PRD-001** | Webhook Receiver Endpoint | Automatically ingests live JSON payloads from external e-commerce systems. | High |
| **PRD-002** | OData Database Inspector | Targets and reads database rows using item codes without loading full inventories. | High |
| **PRD-003** | API Payment Validator | Interrogates third-party billing APIs dynamically to check transactions. | High |
| **PRD-004** | Solution Packaging | Standardizes environment configs to support immediate multi-environment deployments. | High |

---

### 6. Software Requirements Specification (SRS)

#### 6.1 Functional Requirements

| ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **FR-001** | HTTP Trigger | The flow shall expose a POST endpoint to receive order JSON payloads. | High |
| **FR-002** | JSON Parsing | The flow shall validate the inbound schema (OrderID, ProductID, Quantity, CustomerEmail, TotalPrice). | High |
| **FR-003** | Inventory Lookup | The flow shall query Dataverse table `crd6a_productinventory` using OData filter on `ProductID`. | High |
| **FR-004** | Stock Condition | The flow shall verify if Dataverse stock level matches or exceeds the requested order quantity. | High |
| **FR-005** | Billing API Check | The flow shall execute HTTP GET targeting a mock billing endpoint using the OrderID. | High |
| **FR-006** | Fulfillment Log | If stock and payment are valid, the flow shall write to Dataverse table `Tbl_Fulfillments` and deduct stock. | High |
| **FR-007** | Dataverse Registry | The flow shall create a row in Dataverse table `crd6a_orderaudit` with the final status code. | High |
| **FR-008** | Client Email | The flow shall email order receipts (Success) or issues (OutOfStock/PaymentFailed) to the customer. | High |
| **FR-009** | Error Log | If the flow fails, it shall log details to `/PowerAutomateWork/Orders/SyncLogs/order_failures.txt`. | High |

#### 6.2 Non-Functional Requirements

| ID | Category | Requirement | Measurement |
| :--- | :--- | :--- | :--- |
| **NFR-001** | Performance | The flow must complete inventory, payment checks, and database updates under 10 seconds. | Execution duration audit |
| **NFR-002** | Security | Connection references must utilize environment variables; API endpoints must not contain hardcoded keys. | Solutions review |
| **NFR-003** | Accuracy | stock counts must deduct atomically; no double-selling or negative inventory balances allowed. | Concurrency constraint testing |

---

### 7. Technical Requirements

*   **TR-001 (Dataverse Inventory & Fulfillment Table Schemas):**
    *   **Table 1: Product Inventory (`crd6a_productinventory`)**

| Column Display Name | Schema / Logical Name | Data Type | Notes |
| :--- | :--- | :--- | :--- |
| **ProductID** | `crd6a_productid` | Single Line of Text | SKU identifier |
| **ProductName** | `crd6a_productname` | Single Line of Text | Item name |
| **StockQuantity** | `crd6a_stockquantity` | Whole Number | Stock on hand |
| **UnitPrice** | `crd6a_unitprice` | Currency / Decimal | Product unit price |

    *   **Table 2: Order Fulfillments (`crd6a_fulfillments`)**

| Column Display Name | Schema / Logical Name | Data Type | Notes |
| :--- | :--- | :--- | :--- |
| **FulfillmentID** | `crd6a_fulfillmentid` | Single Line of Text | Fulfillment ID |
| **OrderID** | `crd6a_orderid` | Single Line of Text | Inbound order ID |
| **ProductID** | `crd6a_productid` | Single Line of Text | Product identifier |
| **Quantity** | `crd6a_quantity` | Whole Number | Item quantity |
| **ShippingStatus** | `crd6a_shippingstatus` | Choice | `Pending`, `Shipped`, `Delivered`, `Cancelled` |
| **ProcessedDate** | `crd6a_processeddate` | Date and Time | Timestamp |

    *   **Inventory Seed Data:**

| ProductID | ProductName | StockQuantity | UnitPrice |
| :--- | :--- | :--- | :--- |
| `PROD-101` | Ergonomic Office Chair | 50 | $199.99 |
| `PROD-102` | Wireless Mechanical Keyboard | 120 | $89.99 |
| `PROD-103` | Ultra HD 27-inch Monitor | 30 | $349.99 |

*   **TR-002 (Dataverse Schema - `crd6a_orderaudit`):**
    *   Entity System Name: `crd6a_orderaudit`
    *   Columns: `crd6a_orderid` (PK, text), `crd6a_customeremail` (text), `crd6a_total` (currency), and `crd6a_fulfillmentstatus` (Choice: `Success`, `OutOfStock`, `PaymentFailed`, `SystemError`).

*   **TR-003 (Inbound Webhook JSON Schema):**
    ```json
    {
        "type": "object",
        "properties": {
            "OrderID": { "type": "string" },
            "ProductID": { "type": "string" },
            "Quantity": { "type": "integer" },
            "CustomerEmail": { "type": "string" },
            "TotalPrice": { "type": "number" }
        },
        "required": ["OrderID", "ProductID", "Quantity", "CustomerEmail", "TotalPrice"]
    }
    ```

*   **TR-004 (Mock API Connection Settings):**
    *   Base Endpoint: `https://jsonplaceholder.typicode.com/posts/@{body('Parse_Order_JSON')?['OrderID']}` (GET request simulates payment lookup; status code 200 = Success, 404 = Failed).

*   **TR-005 (OData Dataverse Filter Query):**
    *   Filter syntax: `ProductID eq '@{body('Parse_Order_JSON')?['ProductID']}'`

---

### 8. User Stories

| ID | User Story | Acceptance Criteria | Priority | Linked Req |
| :--- | :--- | :--- | :--- | :--- |
| **US-001** | As a Customer, I want my order processed instantly, so that my order confirmation arrives in my email inbox immediately. | **Given** a valid order payload, **When** order is received, **Then** Dataverse records are written and confirmation email is sent. | High | `FR-001`, `FR-002`, `FR-006`, `FR-008` |
| **US-002** | As an Inventory Manager, I want out-of-stock orders rejected, so that we do not commit to shipments we cannot fulfill. | **Given** an order quantity greater than stock levels, **When** checked, **Then** order status is set to `OutOfStock` and client is emailed. | High | `FR-003`, `FR-004`, `FR-007`, `FR-008` |
| **US-003** | As a Finance Auditor, I want payment statuses validated externally, so that unpaid orders are flagged immediately in CRM. | **Given** a payment verification failure, **When** flow queries the API, **Then** status is set to `PaymentFailed` and logged to Dataverse. | High | `FR-005`, `FR-007`, `FR-008` |

---

### 9. Traceability Matrix

| Requirement Name | BRD Mapping | PRD Mapping | Functional Req | User Story |
| :--- | :--- | :--- | :--- | :--- |
| **POST Webhook Endpoint** | `BRD-001` | `PRD-001` | `FR-001`, `FR-002` | `US-001` |
| **Inventory Verification**| `BRD-002` | `PRD-002` | `FR-003`, `FR-004` | `US-002` |
| **Payment Status Audit**  | `BRD-003` | `PRD-003` | `FR-005`           | `US-003` |
| **Fulfillment Injection** | `BRD-001`, `BRD-004` | `PRD-002` | `FR-006`, `FR-007` | `US-001`, `US-002`, `US-003` |
| **Email Alert System**    | `BRD-005` | — | `FR-008`           | `US-001`, `US-002`, `US-003` |
| **Fail-safe Logging**     | `BRD-004` | — | `FR-009`           | `US-003` |

---

### 10. References
*   [Microsoft Power Automate Request Trigger Connector Reference](https://learn.microsoft.com/en-us/connectors/request/)
*   [Microsoft Dataverse Get rows (V2) OData Query Details](https://learn.microsoft.com/en-us/connectors/dataverse/#get-rows-(v2))
*   [Data Operations Parse JSON Action Reference](https://learn.microsoft.com/en-us/power-automate/data-operations#use-the-parse-json-action)
*   [Office 365 Outlook Send Email (V2) Reference](https://learn.microsoft.com/en-us/connectors/office365/#send-an-email-(v2))
