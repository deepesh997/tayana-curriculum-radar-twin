# Test Plan: SAP & n8n Hands-On Course
## Topic 13: Employee Data Integration Agent
### *Verification, Quality Assurance & Edge-Case Test Suite • Process Code: AD.4.4*

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Test Plan: Topic 13 - Employee Data Integration Agent (AD.4.4) |
| **Course** | SAP & n8n Hands-On Assessment Series |
| **Version** | 1.0 (Official Discovery Center Calibrated) |
| **Target Service** | `API_BUSINESS_PARTNER and SuccessFactors EmpJob OData` & n8n Webhook Pipeline |

---

### 2. Testing Objectives & Pass/Fail Criteria

This test suite guarantees that the n8n workflow for **Employee Data Integration Agent** functions as a zero-hallucination execution tool:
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
| **TC-EMP-01** | Successful Onboarding Employee Sync | `{"user_id": "EMP-800291"}` | Creates S/4HANA BP #0000109281 with Employee & Vendor roles | `sap_s4hana_sync.business_partner_id != null` | Critical |
| **TC-EMP-02** | Cost Center Mismatch Discrepancy | `{"user_id": "EMP-800295"}` | Detects invalid cost center in ERP; triggers HR ops escalation card | `discrepancies_detected > 0` | Critical |
| **TC-EMP-03** | Duplicate BP Detection | `{"user_id": "EMP-800299"}` | Identifies existing tax ID; links to current BP instead of creating duplicate | `status == 'SUCCESS'` | High |
| **TC-EMP-04** | Authentication Header Validation | `Missing X-API-Key` | HTTP 401 / 403 Forbidden | `HTTP 401/403` | High |
| **TC-EMP-05** | User ID Not Found in SuccessFactors | `{"user_id": "EMP-INVALID"}` | Graceful error trapping; returns not-found payload | `found == false, HTTP 200/404` | High |
| **TC-EMP-06** | Vendor Role Selective Toggle | `{"user_id": "EMP-800291", "sync_roles": ["BUP003_EMPLOYEE"]}` | Creates BP without Vendor role when excluded | `bp_role_vendor_created == false` | Medium |
| **TC-EMP-07** | HCM Replication Throughput Benchmark | `10 consecutive requests` | Average execution under 1.8s | `Average latency < 1.8s` | High |

---

### 4. Step-by-Step Verification Procedure

#### Verification Step 1: Execute Test via cURL
```bash
curl -X POST "http://localhost:5678/webhook/sap-employee-integration" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: sap-secret-token-2026" \
  -d '{"user_id": "EMP-800291", "company_code": "1010", "sync_roles": ["BUP003_EMPLOYEE", "FLVN00_SUPPLIER_VENDOR"], "requestor_email": "hr.operations@enterprise.com"}'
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
