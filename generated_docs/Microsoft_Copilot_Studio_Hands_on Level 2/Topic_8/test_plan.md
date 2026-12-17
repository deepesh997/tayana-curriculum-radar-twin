# Test Plan: Microsoft Copilot Studio Hands-On Course (Level 2)
## Topic 8: Procurement & Purchase Request Copilot

---

### 1. Document Control
| Field | Value |
| :--- | :--- |
| **Document Title** | Test Plan: Topic 8 - Procurement & Purchase Request Copilot |
| **Course** | Microsoft Copilot Studio Hands-on – Level 2 |
| **Version** | 2.0 |
| **Status** | Approved |

---

### 2. Test Cases & Verification Matrix

#### Test Case TC-08-01: Valid Requisition Submission & Approval
* **Objective:** Verify valid PO submission routes approval and updates Dataverse.
* **Steps:**
  1. Open Copilot test canvas.
  2. Select Cost Center: `CC-1010` (Available: $230,000).
  3. Select Vendor: `VEN-001` (Compliant).
  4. Amount: `$4,860.00`.
* **Expected Result:**
  * Approval request received in Teams.
  * Approving generates PO number format `PO-yyyyMMdd-...`.
  * Budget remaining decrements by $4,860.00.

#### Test Case TC-08-02: Negative Test - Budget Exceeded Rejection
* **Objective:** Verify request exceeding available budget is rejected before approval.
* **Steps:**
  1. Select Cost Center: `CC-1010`.
  2. Enter Amount: `$500,000.00` (Exceeds $230,000 available).
* **Expected Result:**
  * Flow stops before creating approval.
  * Bot displays: *"Request rejected: Department budget exceeded"*.
