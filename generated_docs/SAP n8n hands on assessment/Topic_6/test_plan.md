# Test Plan: SAP & n8n Hands-On Course
## Topic 6: Contract Leakage and Price Compliance Agent
### *Verification, Quality Assurance & Edge-Case Test Suite • Process Code: AD.2*

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Test Plan: Topic 6 - Contract Leakage and Price Compliance Agent (AD.2) |
| **Course** | SAP & n8n Hands-On Assessment Series |
| **Version** | 1.0 (Official Discovery Center Calibrated) |
| **Target Service** | `API_PURCHASEORDER_PROCESS_SRV and API_PURCHASECONTRACT_PROCESS_SRV` & n8n Webhook Pipeline |

---

### 2. Testing Objectives & Pass/Fail Criteria

This test suite guarantees that the n8n workflow for **Contract Leakage and Price Compliance Agent** functions as a zero-hallucination execution tool:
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
| **TC-LEAK-01** | Compliant Contract PO Check | `{"purchase_order": "4500010910", "po_item": "10"}` | Leakage 0.00, tolerance_exceeded == false, Compliant status | `tolerance_exceeded == false` | Critical |
| **TC-LEAK-02** | Severe Contract Leakage Detected | `{"purchase_order": "4500010950", "po_item": "10"}` | Identifies contract #4600000892, calculates EUR 8,250.00 leakage, triggers alert card | `total_leakage_amount > 0 and tolerance_exceeded == true` | Critical |
| **TC-LEAK-03** | Maverick Spend (No Contract Referenced) | `{"purchase_order": "4500010999", "po_item": "10"}` | Flags off-contract purchase; suggests existing framework contract for material RAW-STEEL-440 | `root_cause contains 'off-contract'` | High |
| **TC-LEAK-04** | Authentication Header Failure | `Missing X-API-Key` | HTTP 401 / 403 Forbidden | `Status code 401/403` | High |
| **TC-LEAK-05** | PO Item Not Found (404) | `{"purchase_order": "4599999999", "po_item": "99"}` | Graceful 404 catch, returns structured error JSON | `found == false, HTTP 200/404` | High |
| **TC-LEAK-06** | Custom Tolerance Threshold Parameter | `{"purchase_order": "4500010950", "po_item": "10", "tolerance_percentage": 15.0}` | Respects custom 15% threshold; flags correctly based on 12.84% variance | `tolerance_percentage == 15.0` | Medium |
| **TC-LEAK-07** | Sub-2s Response Benchmark | `10 consecutive requests` | Average execution latency below 1800ms | `Average latency < 1.8s` | High |

---

### 4. Step-by-Step Verification Procedure

#### Verification Step 1: Execute Test via cURL
```bash
curl -X POST "http://localhost:5678/webhook/sap-contract-leakage" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: sap-secret-token-2026" \
  -d '{"purchase_order": "4500010950", "po_item": "10", "purchasing_org": "1010", "company_code": "1010", "tolerance_percentage": 2.0, "requestor_email": "procurement.audit@enterprise.com"}'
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
