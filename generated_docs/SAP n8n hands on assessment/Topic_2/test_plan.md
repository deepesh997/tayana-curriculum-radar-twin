# Test Plan: SAP & n8n Hands-On Course
## Topic 2: Accounting Accruals Agent (Cloud ERP)
### *Verification, Quality Assurance & Edge-Case Test Suite • Process Code: AD.1.2*

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Test Plan: Topic 2 - Accounting Accruals Agent (AD.1.2) |
| **Course** | SAP & n8n Hands-On Assessment Series |
| **Version** | 1.0 (Official Discovery Center Calibrated) |
| **Target Service** | SAP S/4HANA `API_PURCHASEORDER_PROCESS_SRV`, `API_JOURNALENTRY_SRV` & n8n Webhook |

---

### 2. Testing Objectives & Pass/Fail Criteria

This test suite guarantees that the n8n Accruals Agent workflow operates as a resilient, audit-compliant financial tool:
* **Calculation Determinism:** Accruals must exactly equal $(\text{Delivered} - \text{Invoiced}) \times \text{Net Price}$ with zero rounding drift.
* **Accounting Balance Assurance:** Total Debits must exactly equal Total Credits in the generated journal entry.
* **Reversal Parameter Verification:** Ensure the reversal date is strictly set to the 1st day of the subsequent fiscal period.
* **Threshold Governance:** Accruals exceeding the threshold (e.g. $\ge \$5,000$) must pause for human review before G/L posting.

> [!TIP]
> **Live SAP vs. Mock API Test Execution:**
> * Tests can be conducted against a live SAP S/4HANA sandbox (using OAuth2 / Basic Auth credentials provided by the client/demo tenant) **OR** against the built-in in-n8n Mock API endpoint simulating `API_PURCHASEORDER_PROCESS_SRV`. The evaluation criteria and test assertions remain identical in both environments.

---

### 3. Detailed Test Matrix

| Test ID | Scenario Description | Test Input Data | Expected Result | Pass Criteria | Severity |
| :---: | :--- | :--- | :--- | :--- | :---: |
| **TC-ACC-01** | Standard Period-End Accruals Calculation | `{"company_code": "1010", "posting_period": "09", "approval_threshold": 20000}` | Calculates accruals accurately. Below threshold $\rightarrow$ auto-approved and posted. | `status == "SUCCESS"`, document number returned | Critical |
| **TC-ACC-02** | High-Value Accrual Threshold Trigger | `{"company_code": "1010", "posting_period": "09", "approval_threshold": 5000}` | Accrual amount (€14,500) $\ge \$5,000$. Workflow triggers approval gate. | `requires_approval == true` | Critical |
| **TC-ACC-03** | Double-Entry Balancing Verification | Verify generated S/4HANA payload | Total Debit (Expense 61000000) == Total Credit (Liability 21100000). | Balanced journal voucher | Critical |
| **TC-ACC-04** | Automatic Reversal Date Computation | Posting Period `09/2026` | Reversal date evaluates strictly to `2026-10-01`. | `reversal_date == "2026-10-01"` | High |
| **TC-ACC-05** | No Unbilled Deliveries Found | `{"company_code": "9999"}` | Gracefully handles zero unbilled records; returns clean zero-accrual notice. | `has_accruals == false`, no error | High |
| **TC-ACC-06** | Missing / Invalid Authentication Header | Send request without `X-API-Key` | Request rejected immediately. | HTTP 401 / 403 Forbidden | High |
| **TC-ACC-07** | Performance Benchmark | 10 consecutive executions | End-to-end execution time $< 2.0$ seconds. | Latency $< 2000$ ms | High |

---

### 4. Step-by-Step Verification Procedure

#### Verification Step 1: Execute Accrual Request via cURL
```bash
curl -X POST "http://localhost:5678/webhook/sap-accruals-agent" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: sap-accruals-token-2026" \
  -d '{
    "company_code": "1010",
    "fiscal_year": "2026",
    "posting_period": "09",
    "cost_center": "10101101",
    "approval_threshold": 20000.00
  }'
```

#### Verification Step 2: Validate Payload Assertions
1. Verify `status == "SUCCESS"`.
2. Check that `total_accrual_amount == 14500.00`.
3. Check that `reversal_date` is the 1st of the following month.
4. Verify that `formatted_markdown` includes the balanced confirmation summary card with document number.

---

### 5. Trainee Assessment & Grading Rubric

* **Financial Allocation Precision (35%):** Accurate JavaScript code implementation computing unbilled delivery quantities and net values.
* **S/4HANA OData & Payload Structure (35%):** Correct double-entry balancing and reversal parameter construction for `API_JOURNALENTRY_SRV`.
* **Threshold Governance & Security (15%):** Proper implementation of the conditional approval gate and authentication headers.
* **Conversational Output Quality (15%):** Clear Markdown reporting card formatted for SAP Joule Studio.
