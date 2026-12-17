# Test Plan: SAP & n8n Hands-On Course
## Topic 14: Compensation Guidance Agent
### *Verification, Quality Assurance & Edge-Case Test Suite • Process Code: AD.4.4*

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Test Plan: Topic 14 - Compensation Guidance Agent (AD.4.4) |
| **Course** | SAP & n8n Hands-On Assessment Series |
| **Version** | 1.0 (Official Discovery Center Calibrated) |
| **Target Service** | `SuccessFactors EmpCompInfo and CompSalaryRange OData` & n8n Webhook Pipeline |

---

### 2. Testing Objectives & Pass/Fail Criteria

This test suite guarantees that the n8n workflow for **Compensation Guidance Agent** functions as a zero-hallucination execution tool:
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
| **TC-CMP-01** | Standard Compliant Merit Recommendation | `{"employee_id": "EMP-410292", "proposed_increase_pct": 5.0}` | Validates increase; sets status to COMPLIANT_WITHIN_GUIDELINES | `policy_compliance_status == 'COMPLIANT_WITHIN_GUIDELINES'` | Critical |
| **TC-CMP-02** | Outlier Cap Exceeded Alert | `{"employee_id": "EMP-410292", "proposed_increase_pct": 15.0}` | Flags excessive increase over pay grade maximum; routes to VP HR approval | `policy_compliance_status == 'ESCALATION_EXCEEDS_PAY_GRADE_MAX'` | Critical |
| **TC-CMP-03** | Low Performer High Increase Block | `{"employee_id": "EMP-410298", "proposed_increase_pct": 7.0, "performance_rating": "NEEDS_IMPROVEMENT"}` | Blocks merit increase due to performance policy mismatch | `budget_approved == false` | High |
| **TC-CMP-04** | Authentication Header Validation | `Missing X-API-Key` | HTTP 401 / 403 Forbidden | `HTTP 401/403` | High |
| **TC-CMP-05** | Employee ID Not Found (404) | `{"employee_id": "EMP-NONEXIST"}` | Graceful error trapping; returns not-found payload | `found == false, HTTP 200/404` | High |
| **TC-CMP-06** | Exhausted Department Budget | `{"employee_id": "EMP-410292", "department_budget_remaining": 1000.00}` | Rejects increase; budget impact (EUR 7,280) exceeds remaining funds | `budget_approved == false` | Medium |
| **TC-CMP-07** | Compensation Calculation Benchmark | `10 consecutive requests` | Average execution under 1.8s | `Average latency < 1.8s` | High |

---

### 4. Step-by-Step Verification Procedure

#### Verification Step 1: Execute Test via cURL
```bash
curl -X POST "http://localhost:5678/webhook/sap-compensation-guidance" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: sap-secret-token-2026" \
  -d '{"employee_id": "EMP-410292", "proposed_increase_pct": 6.5, "performance_rating": "EXCEEDS_EXPECTATIONS", "department_budget_remaining": 45000.0, "currency": "EUR", "requestor_email": "manager.meyer@enterprise.com"}'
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
