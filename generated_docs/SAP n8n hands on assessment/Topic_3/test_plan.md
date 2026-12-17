# Test Plan: SAP & n8n Hands-On Course
## Topic 3: Accounts Receivable Orchestration Agent
### *Verification, Quality Assurance & Edge-Case Test Suite • Process Code: AD.1.5*

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Test Plan: Topic 3 - Accounts Receivable Orchestration Agent (AD.1.5) |
| **Course** | SAP & n8n Hands-On Assessment Series |
| **Version** | 1.0 (Official Discovery Center Calibrated) |
| **Target Service** | SAP S/4HANA `API_BUSINESS_PARTNER`, `API_OPERATIONALDOCUMENTITEM_SRV` & n8n Webhook |

---

### 2. Testing Objectives & Pass/Fail Criteria

This test suite guarantees that the n8n AR Orchestration Agent workflow operates as a resilient, accurate credit and collections tool:
* **Mathematical Precision:** Total open balance must strictly equal the sum of all unpaid open items.
* **Aging Accuracy:** Open invoices must be grouped into their exact days-overdue buckets based on baseline net due dates.
* **Dispute Triage:** Correctly detects items flagged as `DISPUTED` or with payment block `B`.
* **Dunning Recommendation:** Validates that appropriate dunning action is recommended based on delinquency duration.

> [!TIP]
> **Live SAP vs. Mock API Test Execution:**
> * Tests can be conducted against a live SAP S/4HANA sandbox (using OAuth2 / Basic Auth credentials provided by the client/demo tenant) **OR** against the built-in in-n8n Mock API endpoint simulating `API_BUSINESS_PARTNER` and `API_OPERATIONALDOCUMENTITEM_SRV`. The evaluation criteria and test assertions remain identical in both environments.

---

### 3. Detailed Test Matrix

| Test ID | Scenario Description | Test Input Data | Expected Result | Pass Criteria | Severity |
| :---: | :--- | :--- | :--- | :--- | :---: |
| **TC-AR-01** | Standard Customer Account Review | `{"customer_id": "1000001", "company_code": "1010"}` | Returns credit limit, open balance, aging breakdown, and utilization percentage. | `status == "SUCCESS"`, balances match ledger | Critical |
| **TC-AR-02** | Overdue Invoices ($>30$ Days) Detection | Customer with unpaid invoices from prior months | Correctly identifies overdue balance and sets `dunning_action_required` to `LEVEL_1_PAYMENT_REMINDER`. | Aging buckets populate accurately | Critical |
| **TC-AR-03** | Active Dispute Item Isolation | Invoice with block `DISPUTED` | Isolates disputed line item and lists it under active disputes card. | `disputed_items_count >= 1` | High |
| **TC-AR-04** | Clean Customer with Zero Overdue Items | Customer with only current unexpired invoices | Returns `NO_ACTION` for dunning; reports healthy credit status. | `overdue_balance == 0`, HTTP 200 | High |
| **TC-AR-05** | Customer Not Found in S/4HANA (404) | `{"customer_id": "9999999", "company_code": "1010"}` | Catches 404 from SAP gracefully; returns structured error without failing. | Graceful error card, HTTP 200/404 | High |
| **TC-AR-06** | Missing / Invalid Authentication Header | Send request without `X-API-Key` | Request rejected immediately. | HTTP 401 / 403 Forbidden | High |
| **TC-AR-07** | Performance Benchmark | 10 consecutive executions | End-to-end execution time $< 2.0$ seconds. | Latency $< 2000$ ms | High |

---

### 4. Step-by-Step Verification Procedure

#### Verification Step 1: Execute AR Inquiries via cURL
```bash
curl -X POST "http://localhost:5678/webhook/sap-ar-orchestration" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: sap-ar-secret-token-2026" \
  -d '{
    "customer_id": "1000001",
    "company_code": "1010",
    "include_aging_details": true
  }'
```

#### Verification Step 2: Validate Payload Assertions
1. Verify `status == "SUCCESS"`.
2. Check that `total_open_balance == 35200.00`.
3. Check that `overdue_balance == 15200.00`.
4. Verify that `formatted_markdown` includes the customer aging summary table and dunning action recommendation.

---

### 5. Trainee Assessment & Grading Rubric

* **Credit Master & Open Item Integration (35%):** Correct entity mapping and data retrieval across S/4HANA customer master and ledger APIs.
* **Aging Engine & Dispute Logic (35%):** Accurate JavaScript code implementation computing days overdue and deduction categories.
* **Security & Resilience (15%):** Header authentication enforcement and invalid customer account handling.
* **Conversational Output Quality (15%):** Professional Markdown account review card formatted for SAP Joule Studio.
