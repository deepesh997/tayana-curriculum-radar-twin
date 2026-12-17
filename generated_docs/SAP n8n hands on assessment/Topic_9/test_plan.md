# Test Plan: SAP & n8n Hands-On Course
## Topic 9: Delivery Creation Agent
### *Verification, Quality Assurance & Edge-Case Test Suite • Process Code: AD.3.4*

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Test Plan: Topic 9 - Delivery Creation Agent (AD.3.4) |
| **Course** | SAP & n8n Hands-On Assessment Series |
| **Version** | 1.0 (Official Discovery Center Calibrated) |
| **Target Service** | `API_OUTBOUND_DELIVERY_SRV and API_SALES_ORDER_SRV` & n8n Webhook Pipeline |

---

### 2. Testing Objectives & Pass/Fail Criteria

This test suite guarantees that the n8n workflow for **Delivery Creation Agent** functions as a zero-hallucination execution tool:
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
| **TC-DEL-01** | Standard Outbound Delivery Creation | `{"sales_order": "10000451", "shipping_point": "1010"}` | Generates Delivery #8000019283 with 2 items confirmed | `outbound_delivery != null and status == 'SUCCESS'` | Critical |
| **TC-DEL-02** | Partial Delivery Due to Material Shortage | `{"sales_order": "10000455", "shipping_point": "1010"}` | Delivers confirmed item 10; splits backorder item 20 with warning | `picking_status == 'PARTIAL_DELIVERY'` | Critical |
| **TC-DEL-03** | Credit Hold Blocked Sales Order | `{"sales_order": "10000480", "shipping_point": "1010"}` | Refuses delivery creation; returns Credit Management hold notification | `status == 'BLOCKED_CREDIT_HOLD'` | High |
| **TC-DEL-04** | Authentication Header Validation | `Missing X-API-Key` | HTTP 401 / 403 Forbidden | `HTTP 401/403` | High |
| **TC-DEL-05** | Sales Order Not Found (404) | `{"sales_order": "19999999"}` | Graceful error trapping; returns not-found payload | `found == false, HTTP 200/404` | High |
| **TC-DEL-06** | Shipping Point Validation | `{"sales_order": "10000451", "shipping_point": "9999"}` | Rejects invalid shipping point; returns plant routing error | `status == 'REJECTED_INVALID_SHIPPING_POINT'` | Medium |
| **TC-DEL-07** | Delivery Throughput Benchmark | `10 consecutive requests` | Average delivery generation under 1.8s | `Average latency < 1.8s` | High |

---

### 4. Step-by-Step Verification Procedure

#### Verification Step 1: Execute Test via cURL
```bash
curl -X POST "http://localhost:5678/webhook/sap-delivery-creation" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: sap-secret-token-2026" \
  -d '{"sales_order": "10000451", "shipping_point": "1010", "due_date": "2026-10-25", "auto_pick_pack": true, "requestor_email": "warehouse.supervisor@enterprise.com"}'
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
