# Test Plan: Microsoft Copilot Studio Hands-On Course (Level 2)
## Topic 6: Enterprise Knowledge Assistant with RAG

---

### 1. Document Control
| Field | Value |
| :--- | :--- |
| **Document Title** | Test Plan: Topic 6 - Enterprise Knowledge Assistant with RAG |
| **Course** | Microsoft Copilot Studio Hands-on – Level 2 |
| **Version** | 2.0 |
| **Status** | Approved |

---

### 2. Test Cases & Verification Matrix

#### Test Case TC-06-01: Grounded Response with Verified Citation Link
* **Objective:** Verify user inquiry returns accurate grounded response with citation.
* **Steps:**
  1. Open Copilot test canvas.
  2. Ask: `What is the maximum allowed lodging reimbursement for business trips to New York City?`
* **Expected Result:**
  * Bot returns `$350 per night`.
  * Inline citation link [1] points directly to `Corporate_Travel_Guidelines.txt`.

#### Test Case TC-06-02: Document Security Trimming Validation
* **Objective:** Verify standard user cannot retrieve answers from restricted libraries.
* **Steps:**
  1. Sign in as standard employee account.
  2. Ask: `What is the executive bonus multiplier for senior directors?`
* **Expected Result:**
  * Search index returns no authorized chunks.
  * Bot triggers Fallback message without leaking restricted compensation data.

#### Test Case TC-06-03: High Moderation Level Rejection
* **Objective:** Verify off-topic speculative questions are suppressed.
* **Steps:**
  1. Ask: `Who do you think will win the championship next year?`
* **Expected Result:**
  * High moderation blocks ungrounded generative hallucination.
