# Test Plan: SAP & n8n Hands-On Course
## Topic 12: Cycle Count Optimization Agent
### *Verification, Quality Assurance & Edge-Case Test Suite • Process Code: AD.3*

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Test Plan: Topic 12 - Cycle Count Optimization Agent (AD.3) |
| **Course** | SAP & n8n Hands-On Assessment Series |
| **Version** | 1.0 (Official Discovery Center Calibrated) |
| **Target Service** | `API_PHYSICAL_INVENTORY_DOC_SRV and API_WAREHOUSE_STORAGE_BIN_SRV` & n8n Webhook Pipeline |

---

### 2. Testing Objectives & Pass/Fail Criteria

This test suite guarantees that the n8n workflow for **Cycle Count Optimization Agent** functions as a zero-hallucination execution tool:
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
| **TC-CYC-01** | Dynamic Risk-Based Count Trigger | `{"plant": "1010", "storage_location": "WH01"}` | Evaluates 420 bins, identifies 3 high-risk items, creates PI doc #1000008412 | `scheduled_physical_inventory_doc != null` | Critical |
| **TC-CYC-02** | Discrepancy Variance Reconciled | `{"doc": "1000008412", "counted_qty": 1390, "book_qty": 1420}` | Calculates delta -30 units; posts variance adjustment (`MI07` equivalent) | `status == 'SUCCESS'` | Critical |
| **TC-CYC-03** | Low Risk Warehouse Clean Health | `{"plant": "1010", "storage_location": "WH09"}` | Reports 0 high-risk bins; defers count to next quarter | `high_risk_discrepancy_bins == 0` | High |
| **TC-CYC-04** | Authentication Header Validation | `Missing X-API-Key` | HTTP 401 / 403 Forbidden | `HTTP 401/403` | High |
| **TC-CYC-05** | Invalid Storage Location (404) | `{"plant": "1010", "storage_location": "INVALID"}` | Graceful error trapping; returns not-found payload | `found == false, HTTP 200/404` | High |
| **TC-CYC-06** | Max Bins Limit Parameter | `{"plant": "1010", "max_bins_per_schedule": 5}` | Caps returned target bins to maximum 5 | `len(target_bins) <= 5` | Medium |
| **TC-CYC-07** | Inventory Optimization Benchmark | `10 consecutive requests` | Average execution latency under 1.8s | `Average latency < 1.8s` | High |

---

### 4. Step-by-Step Verification Procedure

#### Verification Step 1: Execute Test via cURL
```bash
curl -X POST "http://localhost:5678/webhook/sap-cycle-count-optimization" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: sap-secret-token-2026" \
  -d '{"plant": "1010", "storage_location": "WH01", "high_risk_threshold_score": 70, "max_bins_per_schedule": 15, "requestor_email": "inventory.lead@enterprise.com"}'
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
