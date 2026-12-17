# Test Plan: SAP & n8n Hands-On Course
## Topic 7: Category Sourcing Opportunity Agent
### *Verification, Quality Assurance & Edge-Case Test Suite • Process Code: AD.2*

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Test Plan: Topic 7 - Category Sourcing Opportunity Agent (AD.2) |
| **Course** | SAP & n8n Hands-On Assessment Series |
| **Version** | 1.0 (Official Discovery Center Calibrated) |
| **Target Service** | `API_PURCHASEORDER_PROCESS_SRV and API_BUSINESS_PARTNER` & n8n Webhook Pipeline |

---

### 2. Testing Objectives & Pass/Fail Criteria

This test suite guarantees that the n8n workflow for **Category Sourcing Opportunity Agent** functions as a zero-hallucination execution tool:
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
| **TC-SRC-01** | Valid Material Group Spend Analysis | `{"material_group": "L001-IT-HARDWARE"}` | Aggregates spend across 8 suppliers, computes EUR 2.845M total spend | `total_spend > 0 and active_supplier_count >= 3` | Critical |
| **TC-SRC-02** | High Fragmentation Detection | `{"material_group": "M004-OFFICE-SUPPLIES"}` | Flags fragmentation score >= 80, calculates consolidation savings | `consolidation_opportunity_score >= 80` | Critical |
| **TC-SRC-03** | Low Fragmentation (Single Source) | `{"material_group": "RAW-CHEM-01"}` | Reports healthy consolidation; no RFQ generated | `consolidation_opportunity_score < 50` | High |
| **TC-SRC-04** | Authentication Header Validation | `Missing X-API-Key` | Rejection HTTP 401/403 | `HTTP 401/403` | High |
| **TC-SRC-05** | Non-Existent Material Group (404) | `{"material_group": "INVALID-999"}` | Graceful error trapping; returns zero-records message | `status == 'SUCCESS', active_supplier_count == 0` | High |
| **TC-SRC-06** | Custom Timeframe Window | `{"material_group": "L001-IT-HARDWARE", "timeframe_months": 6}` | Filters OData to last 6 months; calculates adjusted spend | `timeframe_months == 6` | Medium |
| **TC-SRC-07** | Clustering Latency Benchmark | `10 consecutive requests` | Completes spend aggregation in under 1.8s | `Average execution time < 1.8s` | High |

---

### 4. Step-by-Step Verification Procedure

#### Verification Step 1: Execute Test via cURL
```bash
curl -X POST "http://localhost:5678/webhook/sap-sourcing-opportunity" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: sap-secret-token-2026" \
  -d '{"material_group": "L001-IT-HARDWARE", "purchasing_org": "1010", "timeframe_months": 12, "min_supplier_count": 3, "requestor_email": "category.lead@enterprise.com"}'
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
