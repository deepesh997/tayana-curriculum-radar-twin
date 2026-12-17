# Test Plan: SAP & n8n Hands-On Course
## Topic 5: Central Purchase Contract Agent
### *Verification, Quality Assurance & Edge-Case Test Suite • Process Code: AD.2.2*

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Test Plan: Topic 5 - Central Purchase Contract Agent (AD.2.2) |
| **Course** | SAP & n8n Hands-On Assessment Series |
| **Version** | 1.0 (Official Discovery Center Calibrated) |
| **Target Service** | SAP S/4HANA `API_PURCHASECONTRACT_PROCESS_SRV` & n8n Webhook Pipeline |

---

### 2. Testing Objectives & Pass/Fail Criteria

This test suite guarantees that the n8n Central Purchase Contract Agent workflow accurately tracks contract commitments and triggers timely renewal workflows:
* **Spend Consumption Precision:** Released spend must strictly match the mathematical sum of all line item released values.
* **Expiration Date Accuracy:** Days until expiry must calculate precisely using calendar UTC arithmetic.
* **Renewal Alert Triggering:** Automatically flags contracts with validity $< 60$ days or consumption $\ge 90\%$ as `RENEWAL_REQUIRED`.
* **Latency SLA:** Total execution time remains below **2.0 seconds**.

> [!TIP]
> **Live SAP vs. Mock API Test Execution:**
> * Tests can be conducted against a live SAP S/4HANA sandbox (using OAuth2 / Basic Auth credentials provided by the client/demo tenant) **OR** against the built-in in-n8n Mock API endpoint simulating `API_PURCHASECONTRACT_PROCESS_SRV`. The evaluation criteria and test assertions remain identical in both environments.

---

### 3. Detailed Test Matrix

| Test ID | Scenario Description | Test Input Data | Expected Result | Pass Criteria | Severity |
| :---: | :--- | :--- | :--- | :--- | :---: |
| **TC-CON-01** | Standard Contract Status Review | `{"purchase_contract": "4600000123", "purchasing_org": "1010"}` | Returns target amount, released amount, consumption %, and validity dates. | `status == "SUCCESS"`, balances match ERP | Critical |
| **TC-CON-02** | Contract Expiring Soon ($< 60$ Days) Alert | Contract with validity ending in 47 days | Flags contract as `RENEWAL_REQUIRED`, calculates remaining days, provides renewal advice. | `has_renewal_risk == true`, alert card generated | Critical |
| **TC-CON-03** | Contract Over-Consumption ($\ge 90\%$) Trigger | Contract with 92% of target value released | Recommends target value amendment to avoid off-contract spot buying penalties. | `consumption_pct >= 90.0` | High |
| **TC-CON-04** | Fully Expired Contract Verification | Contract with validity date in the past | Marks status as `EXPIRED`, warns user that release orders are blocked. | `lifecycle_status == "EXPIRED"` | High |
| **TC-CON-05** | Contract Not Found in S/4HANA (404) | `{"purchase_contract": "4699999999"}` | Gracefully handles non-existent contract; returns structured error without failing. | Graceful error card, HTTP 200/404 | High |
| **TC-CON-06** | Missing / Invalid Authentication Header | Send request without `X-API-Key` | Request rejected immediately. | HTTP 401 / 403 Forbidden | High |
| **TC-CON-07** | Performance Benchmark | 10 consecutive executions | End-to-end execution time $< 2.0$ seconds. | Latency $< 2000$ ms | High |

---

### 4. Step-by-Step Verification Procedure

#### Verification Step 1: Execute Contract Status Query via cURL
```bash
curl -X POST "http://localhost:5678/webhook/sap-contract-agent" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: sap-contract-token-2026" \
  -d '{
    "purchase_contract": "4600000123",
    "purchasing_org": "1010",
    "expiry_alert_days": 60
  }'
```

#### Verification Step 2: Validate Payload Assertions
1. Verify `status == "SUCCESS"`.
2. Check that `target_amount == 500000.00`.
3. Check that `consumption_pct == 85.0`.
4. Verify that `formatted_markdown` includes the contract commitment table, days until expiry, and recommended action.

---

### 5. Trainee Assessment & Grading Rubric

* **S/4HANA Contract OData Integration (35%):** Accurate query construction and header/item expansion against `API_PURCHASECONTRACT_PROCESS_SRV`.
* **Spend Consumption & Expiry Engine (35%):** Accurate JavaScript code implementation computing percentage consumed and days remaining.
* **Security & Resilience (15%):** Header authentication enforcement and non-existent contract handling.
* **Conversational Output Quality (15%):** Professional Markdown contract digest card formatted for SAP Joule Studio.
