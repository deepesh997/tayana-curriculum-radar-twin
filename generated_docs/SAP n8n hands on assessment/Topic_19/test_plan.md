# Test Plan: SAP & n8n Hands-On Course
## Topic 19: Spare Parts Request Processing Agent
### *Verification, Quality Assurance & Edge-Case Test Suite • Process Code: AD.7*

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Test Plan: Topic 19 - Spare Parts Request Processing Agent (AD.7) |
| **Course** | SAP & n8n Hands-On Assessment Series |
| **Version** | 1.0 (Official Discovery Center Calibrated) |
| **Target Service** | `API_MAINTENANCEORDER_SRV and API_RESERVATION_DOCUMENT_SRV` & n8n Webhook Pipeline |

---

### 2. Testing Objectives & Pass/Fail Criteria

This test suite guarantees that the n8n workflow for **Spare Parts Request Processing Agent** functions as a zero-hallucination execution tool:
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
| **TC-PART-01** | Standard In-Stock Spare Part Request | `{"part_description_query": "hydraulic seal ring 45mm"}` | Matches PART-SEAL-HYDR-45, reserves 2 PC, returns reservation #0000084910 | `sap_reservation_created == true and stock_available == true` | Critical |
| **TC-PART-02** | Out of Stock Procurement Trigger | `{"part_description_query": "Rare turbine ceramic blade"}` | Stock 0; triggers automated Purchase Requisition draft for procurement | `inventory_check.stock_available == false` | Critical |
| **TC-PART-03** | Low Confidence Ambiguous Query | `{"part_description_query": "small black rubber ring"}` | Returns multi-part disambiguation card to technician | `catalog_matched_part.similarity_score < 80` | High |
| **TC-PART-04** | Authentication Header Validation | `Missing X-API-Key` | HTTP 401 / 403 Forbidden | `HTTP 401/403` | High |
| **TC-PART-05** | Maintenance Order Not Found (404) | `{"maintenance_order": "49999999"}` | Graceful error trapping; returns not-found payload | `found == false, HTTP 200/404` | High |
| **TC-PART-06** | Storage Location Routing | `{"plant": "1010", "storage_location": "SP02"}` | Routes reservation to auxiliary depot SP02 | `storage_location == 'SP02'` | Medium |
| **TC-PART-07** | Part Matching Latency Benchmark | `10 consecutive requests` | Average execution under 1.8s | `Average latency < 1.8s` | High |

---

### 4. Step-by-Step Verification Procedure

#### Verification Step 1: Execute Test via cURL
```bash
curl -X POST "http://localhost:5678/webhook/sap-spare-parts-processing" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: sap-secret-token-2026" \
  -d '{"maintenance_order": "40001928", "plant": "1010", "part_description_query": "High pressure hydraulic seal ring 45mm", "required_quantity": 2, "unit": "PC", "requestor_email": "technician.braun@enterprise.com"}'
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
