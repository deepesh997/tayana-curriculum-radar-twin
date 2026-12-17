# Test Plan: Microsoft AI Builder Hands-On Course
## Topic 1: Create Your First AI Builder Flow

---

### 1. Test Strategy & Objectives
Verify that the `HO01 - First AI Builder Sentiment Flow` triggers successfully upon manual input, invokes the prebuilt AI Builder Sentiment Analysis model, extracts sentiment verdicts and confidence decimals, and delivers formatted notifications within target latency thresholds.

---

### 2. Test Environment
* **Platform:** Power Automate Modern Flow Designer.
* **Solution:** `AIBuilderHandsOnSandbox`.
* **Flow:** `HO01 - First AI Builder Sentiment Flow`.
* **Connectors:** Flow Management, AI Builder, Office 365 Outlook.

---

### 3. Traceability Matrix

| Test ID | BRD Ref | SRS Ref | Test Scenario Description | Expected Result |
| :--- | :--- | :--- | :--- | :--- |
| **TC-101** | BRD-101 | FR-102 | Submit positive feedback string | Flow executes; outputs `sentiment = positive`; email delivered. |
| **TC-102** | BRD-101 | FR-103 | Submit negative feedback string | Flow executes; outputs `sentiment = negative`; email delivered. |
| **TC-103** | BRD-101 | FR-103 | Submit neutral factual statement | Flow executes; outputs `sentiment = neutral`; email delivered. |
| **TC-104** | BRD-103 | NFR-101 | Validate execution response latency | Total flow run duration completes in $< 3.0$ seconds. |
| **TC-105** | BRD-102 | NFR-102 | Verify solution export capability | Solution exports cleanly as an unmanaged zip package. |

---

### 4. Detailed Test Cases

#### TC-101: Positive Sentiment Verification
* **Test Input:** `"Antigravity IDE has transformed our developer productivity. Truly outstanding tool!"`
* **Expected Result:** Output sentiment is `positive` with `positive confidence >= 0.90`. Email received with correct summary.
* **Pass/Fail Criteria:** Pass if email arrives with correct bold tags and confidence scores.

#### TC-102: Negative Sentiment Verification
* **Test Input:** `"I have been waiting three weeks for a refund and your phone support was completely unhelpful."`
* **Expected Result:** Output sentiment is `negative` with `negative confidence >= 0.85`.
* **Pass/Fail Criteria:** Pass if negative sentiment token is extracted.

---

### 5. Acceptance Sign-Off Checklist
- [ ] Solution container `AIBuilderHandsOnSandbox` created and tracked.
- [ ] Manual trigger accepts string input without truncation.
- [ ] Prebuilt AI Builder sentiment action executes without errors.
- [ ] Output email renders HTML tags and dynamic token values accurately.
- [ ] Run history logs confirm execution duration $< 3$ seconds.