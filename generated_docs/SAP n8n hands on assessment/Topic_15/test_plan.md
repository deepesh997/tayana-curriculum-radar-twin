# Test Plan: SAP & n8n Hands-On Course
## Topic 15: Conversational Sales Order Creation Agent
### *Verification, Quality Assurance & Edge-Case Test Suite • Process Code: AD.5.2*

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Test Plan: Topic 15 - Conversational Sales Order Creation Agent (AD.5.2) |
| **Course** | SAP & n8n Hands-On Assessment Series |
| **Version** | 1.0 (Official Discovery Center Calibrated) |
| **Target Service** | `API_SALES_ORDER_SRV and API_BUSINESS_PARTNER` & n8n Webhook Pipeline |

---

### 2. Testing Objectives & Pass/Fail Criteria

This test suite guarantees that the n8n workflow for **Conversational Sales Order Creation Agent** functions as a zero-hallucination execution tool:
* **Input Validation:** Enforces parameter types and boundary conditions.
* **OData Accuracy:** Correctly maps and parses S/4HANA entity properties.
* **Deterministic Logic:** Accurately evaluates thresholds, variances, and risk metrics.
* **Latency SLA:** Total execution time remains below **2.0 seconds**.

> [!TIP]
> **Live SAP vs. Mock API Test Execution:**
> Tests can be executed against a live SAP S/4HANA sandbox **OR** against a Mock API endpoint. The evaluation criteria, test data assertions, and grading standards are 100% identical.

---

### 3. Detailed Test Matrix

| Test ID | Scenario Description | Test Input Data | Expected Result | Pass Criteria | Severity |
| :---: | :--- | :--- | :--- | :--- | :---: |
| **TC-ORD-01** | Valid Sales Order Creation | `{"sold_to_party": "1000109", "purchase_order_by_customer": "PO-TEST-1"}` | Generates Sales Order #0000049281, status SUCCESS | `sales_order_number != null and credit_check_status == 'APPROVED_WITHIN_CREDIT_LIMIT'` | Critical |
| **TC-ORD-02** | Customer Credit Block Rejection | `{"sold_to_party": "1000999"}` | Detects credit limit exceeded; holds order in Blocked state | `credit_check_status == 'BLOCKED_CREDIT_EXCEEDED'` | Critical |
| **TC-ORD-03** | Product Availability Backorder Check | `{"sold_to_party": "1000109", "items": [{"material": "FG-SERVER-RACK-01", "requested_quantity": 500}]}` | Confirmed delivery date deferred due to stock availability | `status == 'SUCCESS'` | High |
| **TC-ORD-04** | Authentication Header Validation | `Missing X-API-Key` | HTTP 401 / 403 Forbidden | `HTTP 401/403` | High |
| **TC-ORD-05** | Customer Master Not Found (404) | `{"sold_to_party": "9999999"}` | Graceful error trapping; returns not-found payload | `found == false, HTTP 200/404` | High |
| **TC-ORD-06** | Multi-Line Item Handling | `{"items": [{"material": "A", "qty": 1}, {"material": "B", "qty": 2}]}` | Processes multiple line items in single atomic order | `len(items) == 2` | Medium |
| **TC-ORD-07** | Order Throughput Benchmark | `10 consecutive requests` | Average execution under 1.8s | `Average latency < 1.8s` | High |

---

### 4. Step-by-Step Verification Procedure

#### Verification Step 1: Execute Test via cURL
```bash
curl -X POST "http://localhost:5678/webhook/sap-sales-order-creation" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: sap-secret-token-2026" \
  -d '{"sold_to_party": "1000109", "purchase_order_by_customer": "PO-CLIENT-99120", "sales_organization": "1010", "distribution_channel": "10", "organization_division": "00", "requested_delivery_date": "2026-11-10", "items": [{"material": "FG-SERVER-RACK-01", "requested_quantity": 4, "unit": "PC"}], "requestor_email": "sales.rep@enterprise.com"}'
```

#### Verification Step 2: Validate Payload Assertions
1. Verify `status == "SUCCESS"`.
2. Verify key output metrics match expected business logic.
3. Check that `formatted_markdown` renders clean summary cards compatible with SAP Joule Studio.

---

### 5. Trainee Assessment & Grading Rubric

* **SAP S/4HANA OData Precision (35%):** Correct entity navigation and field mapping.
* **Deterministic Business Logic (35%):** Accurate JavaScript code implementation of thresholds, variances, and scoring.
* **Webhook Security & Error Trapping (15%):** Header authentication and non-existent record handling.
* **Conversational Output Formatting (15%):** Professional markdown response cards compatible with SAP Joule Studio.
