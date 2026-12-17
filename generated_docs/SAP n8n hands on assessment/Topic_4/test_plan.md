# Test Plan: SAP & n8n Hands-On Course
## Topic 4: AP Exception Agent
### *Verification, Quality Assurance & Edge-Case Test Suite • Process Code: AD.1.2*

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Test Plan: Topic 4 - AP Exception Agent (AD.1.2) |
| **Course** | SAP & n8n Hands-On Assessment Series |
| **Version** | 1.0 (Official Discovery Center Calibrated) |
| **Target Service** | SAP S/4HANA `API_SUPPLIERINVOICE_PROCESS_SRV` & n8n Webhook Pipeline |

---

### 2. Testing Objectives & Pass/Fail Criteria

This test suite guarantees that the n8n AP Exception Agent workflow accurately identifies and triages blocked invoices:
* **Root-Cause Classification:** Correctly maps SAP payment block codes (`R`, `P`, `Q`, `ZL`) to clear business reasons.
* **Discount Urgency Precision:** Accurately calculates hours remaining until cash discount expiration.
* **Alert Escalation Logic:** Automatically flags invoices with expiring discounts ($< 48$ hours) as `CRITICAL`.
* **Latency SLA:** Total execution time remains below **2.0 seconds**.

> [!TIP]
> **Live SAP vs. Mock API Test Execution:**
> * Tests can be conducted against a live SAP S/4HANA sandbox (using OAuth2 / Basic Auth credentials provided by the client/demo tenant) **OR** against the built-in in-n8n Mock API endpoint simulating `API_SUPPLIERINVOICE_PROCESS_SRV`. The evaluation criteria and test assertions remain identical in both environments.

---

### 3. Detailed Test Matrix

| Test ID | Scenario Description | Test Input Data | Expected Result | Pass Criteria | Severity |
| :---: | :--- | :--- | :--- | :--- | :---: |
| **TC-EX-01** | Critical Cash Discount at Risk Alert | Blocked invoice with discount expiring in 36 hours | Returns status `SUCCESS`, flags invoice as `CRITICAL`, displays discount at risk (€290.00). | `is_expiring_soon == true`, urgent alert generated | Critical |
| **TC-EX-02** | Root-Cause Mapping: Price Variance `R` | Block code `R` on line item | Root cause accurately identified as `PRICE_OR_QUANTITY_VARIANCE` with PO reference. | `root_cause` contains variance type | Critical |
| **TC-EX-03** | Root-Cause Mapping: Manual Hold `ZL` | Block code `ZL` on header | Root cause identified as `MANUAL_SUPERVISOR_HOLD`. | `root_cause == "MANUAL_SUPERVISOR_HOLD"` | High |
| **TC-EX-04** | Standard Non-Expiring Blocked Invoice | Blocked invoice with discount expiring in $> 10$ days | Grouped as `STANDARD` priority; no urgent notification fired. | `urgency_level == "STANDARD"` | High |
| **TC-EX-05** | Zero Blocked Invoices Queue | Company Code with no blocked invoices | Returns clean empty queue card without errors. | `blocked_invoices_count == 0`, HTTP 200 | High |
| **TC-EX-06** | Missing / Invalid Authentication Header | Send request without `X-API-Key` | Request rejected immediately. | HTTP 401 / 403 Forbidden | High |
| **TC-EX-07** | Performance Benchmark | 10 consecutive executions | End-to-end execution time $< 2.0$ seconds. | Latency $< 2000$ ms | High |

---

### 4. Step-by-Step Verification Procedure

#### Verification Step 1: Execute AP Exception Scan via cURL
```bash
curl -X POST "http://localhost:5678/webhook/sap-ap-exceptions" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: sap-exceptions-token-2026" \
  -d '{
    "company_code": "1010",
    "min_invoice_amount": 1000.00,
    "discount_urgency_hours": 48
  }'
```

#### Verification Step 2: Validate Payload Assertions
1. Verify `status == "SUCCESS"`.
2. Check that `total_cash_discount_at_risk >= 290.00`.
3. Verify that `has_critical_exceptions == true`.
4. Check that `formatted_markdown` includes the critical alert header with discount amount and hours remaining.

---

### 5. Trainee Assessment & Grading Rubric

* **S/4HANA Exception Filtering & Query (35%):** Correct OData filter syntax querying blocked supplier invoices and line items.
* **Discount Calculation & Triage Engine (35%):** Accurate JavaScript code implementation computing days remaining and root causes.
* **Security & Resilience (15%):** Header authentication enforcement and empty queue handling.
* **Conversational Output Quality (15%):** Clear Markdown exception card formatted for SAP Joule Studio.
