# Test Plan: SAP & n8n Hands-On Course
## Topic 17: ALM Alert Resolution Agent
### *Verification, Quality Assurance & Edge-Case Test Suite • Process Code: AD.6.2*

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Test Plan: Topic 17 - ALM Alert Resolution Agent (AD.6.2) |
| **Course** | SAP & n8n Hands-On Assessment Series |
| **Version** | 1.0 (Official Discovery Center Calibrated) |
| **Target Service** | `SAP Cloud ALM Alert API and Integration Monitoring API` & n8n Webhook Pipeline |

---

### 2. Testing Objectives & Pass/Fail Criteria

This test suite guarantees that the n8n workflow for **ALM Alert Resolution Agent** functions as a zero-hallucination execution tool:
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
| **TC-ALM-01** | Schema Mapping Error Auto-Remediation | `{"alert_id": "ALM-ERR-88910", "error_code": "HTTP_500_MAPPING_EXCEPTION"}` | Diagnoses PostalCode overflow, re-injects message, sets status SUCCESS | `alm_alert_resolved == true` | Critical |
| **TC-ALM-02** | Severe Connection Timeout Escalation | `{"error_code": "CONNECTION_REFUSED_DOWNSTREAM"}` | Identifies external endpoint outage; routes incident to Network Ops | `remediation_strategy.action_type == 'ESCALATE_TO_NETWORK_ADMIN'` | Critical |
| **TC-ALM-03** | Transient 503 Retry Backoff | `{"error_code": "HTTP_503_SERVICE_UNAVAILABLE"}` | Initiates exponential backoff retry policy without human alert | `status == 'SUCCESS'` | High |
| **TC-ALM-04** | Authentication Header Validation | `Missing X-API-Key` | HTTP 401 / 403 Forbidden | `HTTP 401/403` | High |
| **TC-ALM-05** | Alert ID Not Found in Cloud ALM (404) | `{"alert_id": "ALM-INVALID-99"}` | Graceful error trapping; returns not-found payload | `found == false, HTTP 200/404` | High |
| **TC-ALM-06** | Custom Diagnostic Confidence Threshold | `{"confidence_threshold": 95.0}` | Enforces high-confidence auto-remediation rule | `confidence_score >= 95.0` | Medium |
| **TC-ALM-07** | ALM Root-Cause Analysis Benchmark | `10 consecutive requests` | Average diagnosis under 1.8s | `Average latency < 1.8s` | High |

---

### 4. Step-by-Step Verification Procedure

#### Verification Step 1: Execute Test via cURL
```bash
curl -X POST "http://localhost:5678/webhook/sap-alm-alert-resolution" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: sap-secret-token-2026" \
  -d '{"alert_id": "ALM-ERR-88910", "service_name": "SAP Integration Suite / Cloud Integration (CPI)", "integration_flow": "IFlow_S4HANA_to_Salesforce_CustomerSync", "error_code": "HTTP_500_MAPPING_EXCEPTION", "raw_stack_trace": "com.sap.it.rt.adapter.http.api.exception.HttpAdapterException: XML parse failure on tag <PostalCode>: Length exceeds 10 chars", "requestor_email": "alm.admin@enterprise.com"}'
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
