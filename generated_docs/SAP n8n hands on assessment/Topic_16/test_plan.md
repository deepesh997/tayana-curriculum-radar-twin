# Test Plan: SAP & n8n Hands-On Course
## Topic 16: Case Management Orchestration Agent
### *Verification, Quality Assurance & Edge-Case Test Suite • Process Code: AD.5.3*

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Test Plan: Topic 16 - Case Management Orchestration Agent (AD.5.3) |
| **Course** | SAP & n8n Hands-On Assessment Series |
| **Version** | 1.0 (Official Discovery Center Calibrated) |
| **Target Service** | `SAP Service Cloud ServiceCase API and API_EQUIPMENT_SRV` & n8n Webhook Pipeline |

---

### 2. Testing Objectives & Pass/Fail Criteria

This test suite guarantees that the n8n workflow for **Case Management Orchestration Agent** functions as a zero-hallucination execution tool:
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
| **TC-CASE-01** | P1 Critical Equipment Alarm Case | `{"issue_subject": "Emergency overheating trip", "customer_id": "1000109"}` | Classifies P1 Critical, identifies Platinum SLA, assigns Tier 3 dispatch | `nlp_classification.urgency == 'P1_CRITICAL'` | Critical |
| **TC-CASE-02** | Routine General Inquiry Routing | `{"issue_subject": "Request for updated user manual"}` | Classifies P4 Low, routes to Tier 1 Knowledge Bot | `nlp_classification.urgency == 'P4_LOW'` | Critical |
| **TC-CASE-03** | Expired Warranty Notification | `{"equipment_serial_number": "SN-OLD-2015"}` | Flags warranty expired; attaches commercial quote option | `equipment_details.warranty_status == 'EXPIRED'` | High |
| **TC-CASE-04** | Authentication Header Validation | `Missing X-API-Key` | HTTP 401 / 403 Forbidden | `HTTP 401/403` | High |
| **TC-CASE-05** | Customer Account Not Found (404) | `{"customer_id": "9999999"}` | Graceful error trapping; returns not-found payload | `found == false, HTTP 200/404` | High |
| **TC-CASE-06** | Omnichannel Source Flag | `{"ticket_channel": "WHATSAPP_CHAT"}` | Handles conversational WhatsApp source channel | `ticket_channel == 'WHATSAPP_CHAT'` | Medium |
| **TC-CASE-07** | Case Triage SLA Benchmark | `10 consecutive requests` | Average execution under 1.8s | `Average latency < 1.8s` | High |

---

### 4. Step-by-Step Verification Procedure

#### Verification Step 1: Execute Test via cURL
```bash
curl -X POST "http://localhost:5678/webhook/sap-case-orchestration" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: sap-secret-token-2026" \
  -d '{"ticket_channel": "PORTAL_FORM", "customer_id": "1000109", "equipment_serial_number": "SN-TURBO-2024-88", "issue_subject": "Critical overheating alarm on Turbine Unit 4", "issue_description": "Turbine 4 is reporting temperature spike over 92C; emergency shutoff triggered.", "requestor_email": "operations@client-plant.com"}'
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
