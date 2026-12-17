# Test Plan: SAP & n8n Hands-On Course
## Topic 20: Tender Analysis Agent
### *Verification, Quality Assurance & Edge-Case Test Suite • Process Code: AD.7*

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Test Plan: Topic 20 - Tender Analysis Agent (AD.7) |
| **Course** | SAP & n8n Hands-On Assessment Series |
| **Version** | 1.0 (Official Discovery Center Calibrated) |
| **Target Service** | `API_PURCHASEREQUISITION_PROCESS_SRV and API_BILL_OF_MATERIAL_SRV` & n8n Webhook Pipeline |

---

### 2. Testing Objectives & Pass/Fail Criteria

This test suite guarantees that the n8n workflow for **Tender Analysis Agent** functions as a zero-hallucination execution tool:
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
| **TC-TND-01** | Standard Municipal RFQ Tender Evaluation | `{"tender_id": "TENDER-MUNICIPAL-2026-08"}` | Feasibility score 94, creates draft quote #200001092 at 22% margin | `sap_sales_quotation_draft != null and overall_bid_margin_pct == 22.0` | Critical |
| **TC-TND-02** | Negative Margin / Feasibility Block | `{"target_margin_pct": 2.0}` | Flags low margin warning (<10%); blocks automatic quotation | `risk_assessment == 'HIGH_EXECUTION_RISK'` | Critical |
| **TC-TND-03** | Non-Standard Custom Engineering Required | `{"description": "Pump capable of handling radioactive slurry"}` | Flags missing BOM components; routes to Custom Engineering R&D | `bid_feasibility_score < 70` | High |
| **TC-TND-04** | Authentication Header Validation | `Missing X-API-Key` | HTTP 401 / 403 Forbidden | `HTTP 401/403` | High |
| **TC-TND-05** | Tender ID Not Found (404) | `{"tender_id": "TENDER-INVALID"}` | Graceful error trapping; returns not-found payload | `found == false, HTTP 200/404` | High |
| **TC-TND-06** | Margin Optimization Slider | `{"target_margin_pct": 28.0}` | Recalculates unit bid price to achieve 28.0% margin | `overall_bid_margin_pct == 28.0` | Medium |
| **TC-TND-07** | Tender Parsing SLA Benchmark | `10 consecutive requests` | Average execution under 1.8s | `Average latency < 1.8s` | High |

---

### 4. Step-by-Step Verification Procedure

#### Verification Step 1: Execute Test via cURL
```bash
curl -X POST "http://localhost:5678/webhook/sap-tender-analysis" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: sap-secret-token-2026" \
  -d '{"tender_id": "TENDER-MUNICIPAL-2026-08", "client_name": "City of Vienna Water Authority", "submission_deadline": "2026-11-20", "target_margin_pct": 22.0, "line_items": [{"item": 1, "description": "Submersible Wastewater Pump 150kW with telemetry sensor", "requested_qty": 6}], "requestor_email": "bid.director@enterprise.com"}'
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
