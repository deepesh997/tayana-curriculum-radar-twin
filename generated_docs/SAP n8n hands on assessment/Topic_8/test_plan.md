# Test Plan: SAP & n8n Hands-On Course
## Topic 8: Commercial Procurement Request Agent
### *Verification, Quality Assurance & Edge-Case Test Suite • Process Code: AD.2*

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Test Plan: Topic 8 - Commercial Procurement Request Agent (AD.2) |
| **Course** | SAP & n8n Hands-On Assessment Series |
| **Version** | 1.0 (Official Discovery Center Calibrated) |
| **Target Service** | `API_PURCHASEREQUISITION_PROCESS_SRV and API_FINPLAN_DATA_SRV` & n8n Webhook Pipeline |

---

### 2. Testing Objectives & Pass/Fail Criteria

This test suite guarantees that the n8n workflow for **Commercial Procurement Request Agent** functions as a zero-hallucination execution tool:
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
| **TC-REQ-01** | Valid Requisition within Budget | `{"estimated_amount": 15000.00, "cost_center": "10101101"}` | Budget verified, PR #1000042819 created, Tier 1 Manager sign-off | `budget_status == 'APPROVED_WITHIN_BUDGET'` | Critical |
| **TC-REQ-02** | Budget Exceeded Overrun Alert | `{"estimated_amount": 180000.00, "cost_center": "10101101"}` | Flags budget overrun (needs EUR 180k, only 115k free), routes to CFO emergency sign-off | `budget_status == 'BUDGET_EXCEEDED_ESCALATION'` | Critical |
| **TC-REQ-03** | Tier 2 Director Threshold ($25k-$100k) | `{"estimated_amount": 42000.00, "cost_center": "10101101"}` | Sets approval_tier to TIER_2_DIRECTOR | `approval_tier == 'TIER_2_DIRECTOR'` | High |
| **TC-REQ-04** | Security Token Verification | `Missing X-API-Key` | HTTP 401 / 403 Forbidden | `HTTP 401/403` | High |
| **TC-REQ-05** | Invalid Cost Center (404) | `{"cost_center": "99999999"}` | Graceful error trapping; reports unmapped cost center | `found == false or status == 'REJECTED_INVALID_COST_CENTER'` | High |
| **TC-REQ-06** | Currency Conversion Parameter | `{"estimated_amount": 50000.00, "currency": "USD"}` | Converts to Company Code EUR currency correctly | `currency == 'USD' and converted_eur > 0` | Medium |
| **TC-REQ-07** | Intake SLA Performance Benchmark | `10 consecutive requests` | Average execution time under 1.8s | `Average latency < 1.8s` | High |

---

### 4. Step-by-Step Verification Procedure

#### Verification Step 1: Execute Test via cURL
```bash
curl -X POST "http://localhost:5678/webhook/sap-procurement-request" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: sap-secret-token-2026" \
  -d '{"request_title": "Enterprise Cloud Server Expansion Q4", "cost_center": "10101101", "company_code": "1010", "material_group": "SERV-CLOUD", "estimated_amount": 42000.0, "currency": "EUR", "business_justification": "Capacity scaling for global ERP migration peak traffic requirements.", "requestor_email": "infra.lead@enterprise.com"}'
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
