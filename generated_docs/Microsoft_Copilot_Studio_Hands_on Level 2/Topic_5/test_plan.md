# Test Plan: Microsoft Copilot Studio Hands-On Course (Level 2)
## Topic 5: Intelligent Document Processing Copilot

---

### 1. Document Control
| Field | Value |
| :--- | :--- |
| **Document Title** | Test Plan: Topic 5 - Intelligent Document Processing Copilot |
| **Course** | Microsoft Copilot Studio Hands-on – Level 2 |
| **Version** | 2.0 |
| **Status** | Approved |

---

### 2. Test Cases & Verification Matrix

#### Test Case TC-05-01: End-to-End Invoice Processing Accuracy
* **Objective:** Verify uploading sample invoice triggers AI Builder and returns structured fields matching `sample_invoice_payload.json`.
* **Steps:**
  1. Trigger topic in Copilot test canvas.
  2. Upload sample invoice or pass test file payload.
* **Expected Result:**
  * Vendor extracted: `Northwind Solutions LLC`.
  * Invoice ID: `INV-2026-9042`.
  * Total: `$4,860.00`.
  * Row inserted in Dataverse table.

#### Test Case TC-05-02: Math Validation Check
* **Objective:** Verify validation logic confirms Subtotal + Tax == Total.
* **Expected Result:**
  * Formula evaluates `$4,500.00 + $360.00 == $4,860.00` -> `ValidationPassed = true`.
