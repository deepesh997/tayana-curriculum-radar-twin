# Test Plan: SAP & n8n Hands-On Course
## Topic 10: Component Availability Risk Agent
### *Verification, Quality Assurance & Edge-Case Test Suite • Process Code: AD.3*

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Test Plan: Topic 10 - Component Availability Risk Agent (AD.3) |
| **Course** | SAP & n8n Hands-On Assessment Series |
| **Version** | 1.0 (Official Discovery Center Calibrated) |
| **Target Service** | `API_PRODUCTION_ORDER_2_SRV and API_MATERIAL_STOCK_SRV` & n8n Webhook Pipeline |

---

### 2. Testing Objectives & Pass/Fail Criteria

This test suite guarantees that the n8n workflow for **Component Availability Risk Agent** functions as a zero-hallucination execution tool:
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
| **TC-COMP-01** | Production Order Full Component Availability | `{"production_order": "10004910", "plant": "1010"}` | Zero component shortages, all 14 BOM items fully stocked | `at_risk_components_count == 0` | Critical |
| **TC-COMP-02** | Critical Component Shortage & Mitigation | `{"production_order": "10004920", "plant": "1010"}` | Detects 80 unit deficit, risk score 92, recommends secondary vendor | `at_risk_components_count > 0 and risk_score >= 75` | Critical |
| **TC-COMP-03** | Low Risk Buffer (Delayed but within Margin) | `{"production_order": "10004930", "plant": "1010"}` | Component arrives 1 day before start; flags warning without PO reroute | `risk_score < 75` | High |
| **TC-COMP-04** | Authentication Header Validation | `Missing X-API-Key` | HTTP 401 / 403 Forbidden | `HTTP 401/403` | High |
| **TC-COMP-05** | Production Order Not Found (404) | `{"production_order": "19999999"}` | Graceful error trapping; returns not-found payload | `found == false, HTTP 200/404` | High |
| **TC-COMP-06** | Custom Risk Threshold Parameter | `{"production_order": "10004920", "risk_tolerance_threshold": 95}` | Applies threshold 95; adjusts alerting behavior accordingly | `risk_tolerance_threshold == 95` | Medium |
| **TC-COMP-07** | BOM Risk Evaluation Benchmark | `10 consecutive requests` | Average BOM risk evaluation under 1.8s | `Average latency < 1.8s` | High |

---

### 4. Step-by-Step Verification Procedure

#### Verification Step 1: Execute Test via cURL
```bash
curl -X POST "http://localhost:5678/webhook/sap-component-risk" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: sap-secret-token-2026" \
  -d '{"production_order": "10004920", "plant": "1010", "scheduled_start_date": "2026-11-01", "risk_tolerance_threshold": 75, "requestor_email": "plant.manager@enterprise.com"}'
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
