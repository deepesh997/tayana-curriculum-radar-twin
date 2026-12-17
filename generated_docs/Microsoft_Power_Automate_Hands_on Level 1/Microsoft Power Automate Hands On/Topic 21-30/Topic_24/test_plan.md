# Test Plan: Microsoft Power Automate Hands-On Course
## Topic 24: Security

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Test Plan: Topic 24 - Security |
| **Course** | Microsoft Power Automate Hands-on - Level 1 |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | August 21, 2026 |

---

### 2. Test Environment Requirements

Ensure the sandbox environment matches these criteria:
* **Target Directories:** OneDrive folder `/PowerAutomateWork/SecurityLogs/` is created.
* **Workflows Status:** The flow `Data_Security_Sandbox` is turned **On**.

---

### 3. Test Cases & Verification Procedures

#### Test Case 1: Secure Card Settings Verification
* **Description:** Verify that the target actions compile with Secure Inputs and Secure Outputs toggled ON.
* **Test Steps:**
  1. Open the Power Automate portal, go to Solutions -> `EnterpriseInvoiceSolution` -> open `Data_Security_Sandbox` in edit mode.
  2. Click the three dots (`...`) on `ProcessSecret` -> **Settings**.
  3. Verify toggle states.
  4. Click the three dots (`...`) on `WriteSecureFile` -> **Settings**.
  5. Verify toggle states.
* **Expected Result:**
  * `ProcessSecret` shows both Secure Inputs and Secure Outputs enabled (On).
  * `WriteSecureFile` shows Secure Inputs enabled (On).
  * Lock icons are rendered on both card headers on the canvas.

---

#### Test Case 2: Run History Redaction Verification
* **Description:** Verify that plaintext secret variables are redacted and masked in the visual run history.
* **Test Steps:**
  1. Trigger a manual run of `Data_Security_Sandbox`.
  2. Input parameters:
     * `Username`: `Trainee_User`
     * `PasswordSecret`: `MyTestPIN123`
  3. Wait for execution to finish. Open the run history trace.
  4. Expand the **ProcessSecret** card. Inspect inputs and outputs.
  5. Expand the **WriteSecureFile** card. Inspect inputs.
* **Expected Result:**
  * `ProcessSecret` inputs/outputs sections are redacted, displaying: `Content not shown due to security configuration.`
  * `WriteSecureFile` inputs section is redacted, displaying the same warning block.
  * The plaintext value `MyTestPIN123` does not appear anywhere in the action card traces.

---

#### Test Case 3: Downstream Expression Integrity Check
* **Description:** Verify that enabling security settings does not break backend variable calculations or downstream writes.
* **Test Steps:**
  1. Open OneDrive and navigate to `/PowerAutomateWork/SecurityLogs/`.
  2. Open the file `secret_receipt.txt`.
  3. Verify the values.
* **Expected Result:** The file contains the correct text line:
  `Secure transaction logged for User: Trainee_User. Encrypted content processed.` This proves that the data was processed successfully in the background.
 Richmond, USA
