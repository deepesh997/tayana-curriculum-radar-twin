# Test Plan: SAP & n8n Hands-On Course
## Topic 18: Days Sales Outstanding (DSO) Insights Agent
### *Verification, Quality Assurance & Edge-Case Test Suite • Process Code: AD.6*

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Test Plan: Topic 18 - Days Sales Outstanding (DSO) Insights Agent (AD.6) |
| **Course** | SAP & n8n Hands-On Assessment Series |
| **Version** | 1.0 (Official Discovery Center Calibrated) |
| **Target Service** | `API_JOURNALENTRY_SRV and SAP Datasphere DSO Analytical View` & n8n Webhook Pipeline |

---

### 2. Testing Objectives & Pass/Fail Criteria

This test suite guarantees that the n8n workflow for **Days Sales Outstanding (DSO) Insights Agent** functions as a zero-hallucination execution tool:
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
| **TC-DSO-01** | Standard Monthly DSO Calculation | `{"company_code": "1010", "period": "09"}` | Calculates 46.2 DSO, aging buckets, identifies top 2 debtors | `current_dso_days > 0 and overdue_percentage > 0` | Critical |
| **TC-DSO-02** | DSO Deterioration Alert (>4 days spike) | `{"company_code": "1010"}` | Detects +4.4 days variance; triggers CFO liquidity alert card | `dso_variance_days > 4.0` | Critical |
| **TC-DSO-03** | Low Risk Clean Payment Profile | `{"company_code": "2020"}` | Overdue under 5%; reports HEALTHY DSO status | `overdue_percentage < 5.0` | High |
| **TC-DSO-04** | Authentication Header Validation | `Missing X-API-Key` | HTTP 401 / 403 Forbidden | `HTTP 401/403` | High |
| **TC-DSO-05** | Company Code Not Found (404) | `{"company_code": "9999"}` | Graceful error trapping; returns not-found payload | `found == false, HTTP 200/404` | High |
| **TC-DSO-06** | Custom Top Debtors Limit | `{"company_code": "1010", "top_debtors_limit": 2}` | Returns exactly top 2 delinquent debtors | `len(top_delinquent_debtors) == 2` | Medium |
| **TC-DSO-07** | DSO Analytics Latency Benchmark | `10 consecutive requests` | Average execution under 1.8s | `Average latency < 1.8s` | High |

---

### 4. Step-by-Step Verification Procedure

#### Verification Step 1: Execute Test via cURL
```bash
curl -X POST "http://localhost:5678/webhook/sap-dso-insights" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: sap-secret-token-2026" \
  -d '{"company_code": "1010", "fiscal_year": "2026", "period": "09", "top_debtors_limit": 5, "requestor_email": "treasury.vp@enterprise.com"}'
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
