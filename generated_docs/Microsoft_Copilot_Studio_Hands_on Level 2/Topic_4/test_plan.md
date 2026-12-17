# Test Plan: Microsoft Copilot Studio Hands-On Course (Level 2)
## Topic 4: Intelligent Sales Assistant Copilot

---

### 1. Document Control
| Field | Value |
| :--- | :--- |
| **Document Title** | Test Plan: Topic 4 - Intelligent Sales Assistant Copilot |
| **Course** | Microsoft Copilot Studio Hands-on – Level 2 |
| **Version** | 2.0 |
| **Status** | Approved |

---

### 2. Test Cases & Verification Matrix

#### Test Case TC-04-01: Volume Discount Tier 1 Threshold Calculation
* **Objective:** Verify ordering 50 units of PRD-COP-01 triggers 10% discount.
* **Steps:**
  1. Open Copilot test canvas.
  2. Select `PRD-COP-01 : Contoso AI Assistant Enterprise` (Base $30).
  3. Enter Quantity: `50`.
  4. Select Demo: `No`.
* **Expected Result:**
  * Discount = 10%.
  * Total = 50 * ($30 * 0.90) = $1,350.00 USD.

#### Test Case TC-04-02: Volume Discount Tier 2 Threshold Calculation
* **Objective:** Verify ordering 250 units triggers Tier 2 20% discount.
* **Steps:**
  1. Select `PRD-COP-01`.
  2. Enter Quantity: `250`.
* **Expected Result:**
  * Discount = 20%.
  * Total = 250 * ($30 * 0.80) = $6,000.00 USD.

#### Test Case TC-04-03: Calendar Event Provisioning
* **Objective:** Verify selecting Demo = Yes creates an event in Outlook with Teams link.
* **Steps:**
  1. Request quote for 25 units.
  2. Select Demo: `Yes`.
* **Expected Result:**
  * Flow executes `Create event (V4)`.
  * Meeting appears in Outlook calendar with Teams join link.
