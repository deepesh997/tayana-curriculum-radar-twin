# Test Plan: SAP & n8n Hands-On Course
## Topic 11: Batch Optimization Agent
### *Verification, Quality Assurance & Edge-Case Test Suite • Process Code: AD.3.5*

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Test Plan: Topic 11 - Batch Optimization Agent (AD.3.5) |
| **Course** | SAP & n8n Hands-On Assessment Series |
| **Version** | 1.0 (Official Discovery Center Calibrated) |
| **Target Service** | `API_BATCH_SRV and API_MATERIAL_STOCK_SRV` & n8n Webhook Pipeline |

---

### 2. Testing Objectives & Pass/Fail Criteria

This test suite guarantees that the n8n workflow for **Batch Optimization Agent** functions as a zero-hallucination execution tool:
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
| **TC-BAT-01** | Standard Batch Health Audit | `{"material_number": "CHEM-SOLVENT-99", "plant": "1010"}` | Evaluates 4 batches; identifies BATCH-2025-08A with 24 days to expiry | `at_risk_batches_count > 0` | Critical |
| **TC-BAT-02** | Expired Batch Auto-Quarantine | `{"material_number": "CHEM-REAGENT-04", "plant": "1010"}` | Detects expired batch (SLED in past); triggers automatic 323 transfer to Blocked Stock | `critical_batch.quarantine_recommended == true` | Critical |
| **TC-BAT-03** | Zero Risk Batch Inventory | `{"material_number": "RAW-PLASTIC-01", "plant": "1010"}` | All batches exceed 180 days shelf life; returns HEALTHY status | `at_risk_batches_count == 0` | High |
| **TC-BAT-04** | Security Token Verification | `Missing X-API-Key` | HTTP 401 / 403 Forbidden | `HTTP 401/403` | High |
| **TC-BAT-05** | Material Master Not Found (404) | `{"material_number": "NON-EXISTENT"}` | Catches 404 from SAP gracefully; returns structured error payload | `found == false, HTTP 200/404` | High |
| **TC-BAT-06** | Custom Expiry Horizon Parameter | `{"material_number": "CHEM-SOLVENT-99", "expiry_horizon_days": 30}` | Applies 30-day window instead of default 90 days | `expiry_horizon_days == 30` | Medium |
| **TC-BAT-07** | Batch Scan Latency Benchmark | `10 consecutive requests` | Average execution time under 1.8s | `Average latency < 1.8s` | High |

---

### 4. Step-by-Step Verification Procedure

#### Verification Step 1: Execute Test via cURL
```bash
curl -X POST "http://localhost:5678/webhook/sap-batch-optimization" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: sap-secret-token-2026" \
  -d '{"material_number": "CHEM-SOLVENT-99", "plant": "1010", "storage_location": "101A", "expiry_horizon_days": 90, "requestor_email": "qm.lead@enterprise.com"}'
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
