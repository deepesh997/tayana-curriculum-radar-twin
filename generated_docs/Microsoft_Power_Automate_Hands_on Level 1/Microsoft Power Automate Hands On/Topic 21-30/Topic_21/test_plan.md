# Test Plan: Microsoft Power Automate Hands-On Course
## Topic 21: Solutions

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Test Plan: Topic 21 - Solutions |
| **Course** | Microsoft Power Automate Hands-on - Level 1 |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | August 21, 2026 |

---

### 2. Test Environment Requirements

Ensure the sandbox environment matches these criteria:
* **M365 Environment:** Access to the Power Automate solutions dashboard.
* **Trainee Role:** Environment Administrator or Customizer permissions (required to define publishers and import solutions).

---

### 3. Test Cases & Verification Procedures

#### Test Case 1: Custom Publisher Prefix Validation
* **Description:** Verify that defining a custom publisher prepends the schema prefix correctly.
* **Test Steps:**
  1. Open the Power Automate portal, navigate to Solutions -> **Publishers** tab.
  2. Locate the custom publisher named `Trainee Publisher`.
  3. Verify the Prefix field.
* **Expected Result:** The Prefix displays the value `tr`.

---

#### Test Case 2: Solution Asset Packaging
* **Description:** Verify that the Solution successfully bundles the target cloud flow.
* **Test Steps:**
  1. Open `EnterpriseInvoiceSolution` from the Solutions list.
  2. Filter components by clicking **Cloud flows** in the left sidebar.
* **Expected Result:** The list displays `Solution_Audit_Flow`.

---

#### Test Case 3: Unmanaged and Managed Solutions Compilation (Zip Files)
* **Description:** Verify that the export pipeline generates both managed and unmanaged zip packages on the local disk.
* **Test Steps:**
  1. Open the solution details. Click **Export** -> select Unmanaged. Complete download.
  2. Click **Export** -> select Managed. Complete download.
  3. Open the download folder on your local machine and verify filenames.
* **Expected Result:**
  * File 1: `EnterpriseInvoiceSolution_1_0_0_0_Unmanaged.zip` is downloaded.
  * File 2: `EnterpriseInvoiceSolution_1_0_0_0_Managed.zip` is downloaded.

---

#### Test Case 4: Managed Package Edit Lock
* **Description:** Verify that importing the Managed package enforces the edit restriction.
* **Test Steps:**
  1. Import `EnterpriseInvoiceSolution_1_0_0_0_Managed.zip` into the environment.
  2. Open the imported managed solution.
  3. Attempt to open `Solution_Audit_Flow` in edit mode.
* **Expected Result:** The flow details page displays a warning: *"This flow is part of a managed solution and cannot be edited directly."* The Edit button is disabled.
 Richmond, USA
