# Test Plan: SAP & n8n Hands-On Course
## Topic 1: Accounts Payable Orchestration Agent (Cloud ERP)
### *Verification, Quality Assurance & Edge-Case Test Suite • Process Code: AD.1.4*

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Test Plan: Topic 1 - Accounts Payable Orchestration Agent (AD.1.4) |
| **Course** | SAP & n8n Hands-On Assessment Series |
| **Version** | 2.0 (Official Discovery Center Calibrated) |
| **Target Service** | SAP S/4HANA `API_SUPPLIERINVOICE_PROCESS_SRV` & n8n Webhook Pipeline |

---

### 2. Testing Objectives & Pass/Fail Criteria

This test suite guarantees that the n8n AP Orchestration workflow functions as a zero-hallucination tool for the **SAP Accounts Payable Assistant**:
* **Input Validation:** Rejects malformed invoice numbers; defaults to current fiscal year if omitted.
* **OData Accuracy:** Correctly maps `InvoiceGrossAmount`, `PaymentBlockingReason`, and `DueCalculationBaseDate`.
* **Discrepancy Precision:** Correctly calculates variance between PO net price and invoice line price.
* **Latency SLA:** Total execution time remains below **2.0 seconds**.

> [!TIP]
> **Live SAP vs. Mock API Test Execution:**
> * Tests can be conducted against a live SAP S/4HANA sandbox (using OAuth2 / Basic Auth credentials provided by the client/demo tenant) **OR** against a Mock API endpoint simulating `API_SUPPLIERINVOICE_PROCESS_SRV`. The evaluation criteria and test assertions remain identical in both environments.

---

### 3. Detailed Test Matrix

| Test ID | Scenario Description | Test Input Data | Expected Result | Pass Criteria | Severity |
| :---: | :--- | :--- | :--- | :--- | :---: |
| **TC-AP-01** | Standard Cleared Invoice Inquiry | `{"supplier_invoice": "5105600100", "fiscal_year": "2026"}` | Status `CLEARED_OR_SCHEDULED`. Due date accurately computed; no payment block. | `is_blocked == false`, HTTP 200 | Critical |
| **TC-AP-02** | Invoice on Payment Block `R` (Variance) | `{"supplier_invoice": "5105600123", "fiscal_year": "2026"}` | Status `BLOCKED`. Root cause identified as `R - Invoice Verification Block` with price variance breakdown. | `is_blocked == true`, variance detected | Critical |
| **TC-AP-03** | Invoice on Manual Payment Hold `ZL` | `{"supplier_invoice": "5105600140", "fiscal_year": "2026"}` | Status `BLOCKED`. Blocking reason reported as `ZL - Management / AP Manual Payment Hold`. | `blocking_reason` contains `ZL` | High |
| **TC-AP-04** | Missing / Invalid Authentication Header | Send request without `X-API-Key` | Request rejected immediately. | HTTP 401 / 403 Forbidden | High |
| **TC-AP-05** | Invoice Not Found in S/4HANA (404) | `{"supplier_invoice": "5199999999", "fiscal_year": "2026"}` | Catches 404 from SAP gracefully; returns structured not-found message. | HTTP 200/404 with `"found": false` | High |
| **TC-AP-06** | Leading Zeroes / Special Characters | `{"supplier_invoice": "INV# 5105600100"}` | Sanitizer removes non-digits, queries `5105600100` successfully. | Sanitized invoice number query succeeds | Medium |
| **TC-AP-07** | Performance Benchmark | 10 consecutive requests | Average response latency $< 1800$ ms. | Average duration $< 1.8$s | High |

---

### 4. Step-by-Step Verification Procedure

#### Verification Step 1: Execute Blocked Invoice Test via cURL
```bash
curl -X POST "http://localhost:5678/webhook/sap-ap-orchestration" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: sap-ap-secret-token-2026" \
  -d '{
    "supplier_invoice": "5105600123",
    "fiscal_year": "2026",
    "supplier_id": "100045"
  }'
```

#### Verification Step 2: Validate Payload Assertions
1. Verify `status == "SUCCESS"`.
2. Verify `payment_status == "BLOCKED"`.
3. Verify `discrepancy.type == "PRICE_VARIANCE"`.
4. Check that `formatted_markdown` includes the warning alert box with PO reference and exact variance amount.

---

### 5. Trainee Assessment & Grading Rubric

* **SAP S/4HANA OData Precision (35%):** Correct entity navigation (`A_SupplierInvoice` to `A_PurchaseOrderItem`) and field mapping.
* **Payment Block & 3-Way Matching Logic (35%):** Accurate JavaScript code implementation evaluating tolerance limits and block flags.
* **Webhook Security & Error Trapping (15%):** Header authentication and non-existent invoice handling.
* **Conversational Output Formatting (15%):** Professional markdown response cards compatible with SAP Joule Studio.
