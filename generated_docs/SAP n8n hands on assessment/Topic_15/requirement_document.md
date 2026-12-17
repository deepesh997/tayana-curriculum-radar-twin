# Requirement Document: SAP & n8n Hands-On Course
## Topic 15: Conversational Sales Order Creation Agent
### *Official SAP Discovery Center Specification • Process Code: AD.5.2*

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 15 - Conversational Sales Order Creation Agent |
| **Course** | SAP & n8n Hands-On Assessment Series |
| **Target Audience** | Enterprise Architects, SAP Functional Consultants, Citizen Developers, Integration Engineers |
| **Version** | 1.0 (Official Discovery Center Calibrated) |
| **Status** | Approved |
| **Discovery Center Code** | **AD.5.2 (Autonomous CX)** |
| **Catalog Reference** | [Conversational Sales Order Creation Agent](https://discovery-center.cloud.sap/ai-agent/AD.5.2) |

---

### 2. Business Requirements Document (BRD)

#### 2.1 Problem Statement
Lets you create sales orders in SAP S/4HANA Cloud Public Edition through a natural language conversation with SAP Joule. The agent collects buyer requirements, verifies product availability and pricing, checks credit, and posts orders into SAP.

Enterprise organizations using SAP S/4HANA Cloud Public Edition frequently face operational bottlenecks due to disconnected workflows, manual latency, and lack of real-time intelligence across Autonomous CX. Implementing deterministic automation via n8n orchestrated with SAP Joule Studio bridges this gap, enforcing zero-hallucination execution and enterprise governance.

#### 2.2 Business Requirements Matrix

| ID | Business Requirement | Description | Business Value / KPI |
| :--- | :--- | :--- | :--- |
| **BRD-15-01** | Real-Time Inquiry & Discovery | Ingest user or supervisor intent via conversational interface and query A_SalesOrder and A_SalesOrderItem in real time. | Reduces inquiry and analysis latency by 75%. |
| **BRD-15-02** | Automated Discrepancy & Risk Detection | Deterministically evaluate business rules (Converting email/chat requests into verified Sales Orders (VA01) via API_SALES_ORDER_SRV) without LLM hallucinations. | 100% computational accuracy across financial and operational data. |
| **BRD-15-03** | Human-in-the-Loop (HITL) Governance | Automatically route high-risk, high-variance, or threshold-exceeding items to authorized managers before transactional updates. | Enforces corporate compliance, SOX controls, and operational risk mitigation. |
| **BRD-15-04** | SAP S/4HANA OData Execution | Interact with official OData endpoints (API_SALES_ORDER_SRV and API_BUSINESS_PARTNER) using enterprise-grade authentication. | Seamless interoperability with standard SAP Business Suite. |
| **BRD-15-05** | Structured Response Packaging | Generate structured JSON payloads and pre-formatted Markdown summary cards for direct consumption in SAP Joule Studio. | Provides immediate, actionable visibility to business users. |

---

### 3. Technical Requirements Document (PRD)

#### 3.1 Input Webhook Payload Contract (OpenAPI 3.0)
```json
{
  "sold_to_party": "1000109",
  "purchase_order_by_customer": "PO-CLIENT-99120",
  "sales_organization": "1010",
  "distribution_channel": "10",
  "organization_division": "00",
  "requested_delivery_date": "2026-11-10",
  "items": [
    {
      "material": "FG-SERVER-RACK-01",
      "requested_quantity": 4,
      "unit": "PC"
    }
  ],
  "requestor_email": "sales.rep@enterprise.com"
}
```

#### 3.2 Target SAP S/4HANA OData Endpoints
* **Primary Service:** `API_SALES_ORDER_SRV and API_BUSINESS_PARTNER`
* **Primary Entity:** `A_SalesOrder and A_SalesOrderItem`
* **Query URI Example:**
  ```text
  GET /sap/opu/odata/sap/API_SALES_ORDER_SRV/A_SalesOrder?$format=json
  ```

> [!NOTE]
> **Credentials Provisioning & Mock API Alternative**
> * **Production Engagements:** SAP connection credentials (OAuth2 / API Key / Technical User Basic Auth) are provided by the client organization or configured via SAP BTP Destinations.
> * **Assessment / Demo Practice:** Trainees can utilize demo account credentials or a **Mock API** endpoint (Postman Mock, Beeceptor, or an in-n8n Mock Webhook) returning sample OData payloads. Once validated, switching `SAP_BASE_URL` instantly connects the solution to a live SAP system.

#### 3.3 Output Webhook Response Contract
```json
{
  "status": "SUCCESS",
  "sales_order_number": "0000049281",
  "sales_order_type": "OR",
  "sold_to_party": "1000109 - ACME Corp Global",
  "purchase_order_by_customer": "PO-CLIENT-99120",
  "net_amount": 38400.0,
  "tax_amount": 7296.0,
  "total_gross_amount": 45696.0,
  "currency": "EUR",
  "credit_check_status": "APPROVED_WITHIN_CREDIT_LIMIT",
  "confirmed_delivery_date": "2026-11-10",
  "pricing_condition_applied": "PR00 - Standard Master List Price",
  "order_confirmation_pdf_url": "https://s4hana-cloud.corp/sap/bc/bsp/sap/sales_confirmation/0000049281.pdf",
  "formatted_markdown": "### \ud83d\udecd\ufe0f S/4HANA Sales Order Created #0000049281\n* **Customer:** ACME Corp Global (#1000109)\n* **Customer PO Reference:** PO-CLIENT-99120\n* **Order Value:** **\u20ac45,696.00 EUR** (Net: \u20ac38,400.00 + \u20ac7,296.00 Tax)\n* **Delivery Confirmation:** November 10, 2026 (Shipping Point 1010)\n* **Credit Verification:** \u2705 **APPROVED** (Exposure below \u20ac100,000 credit limit)."
}
```
