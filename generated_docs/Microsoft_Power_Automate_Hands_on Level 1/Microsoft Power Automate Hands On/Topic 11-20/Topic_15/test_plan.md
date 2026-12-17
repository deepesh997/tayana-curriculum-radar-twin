# Test Plan: Microsoft Power Automate Hands-On Course
## Topic 15: Pagination

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Test Plan: Topic 15 - Pagination |
| **Course** | Microsoft Power Automate Hands-on - Level 1 |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | August 21, 2026 |

---

### 2. Test Environment Requirements

Ensure the sandbox environment matches these criteria:
* **Target Directories:** OneDrive folders `/PowerAutomateWork/Pagination/PaginationIncoming/` and `/PaginationLogs/` are created.
* **Workflows Status:** The flow `Pagination_Threshold_Sandbox` is turned **On**.

---

### 3. Test Cases & Verification Procedures

#### Test Case 1: Standard Listing Limit Verification (Pagination Off)
* **Description:** Verify that the OneDrive listing card limits output to the standard page size (100 files) when Pagination is turned Off.
* **Test Steps:**
  1. Open OneDrive and navigate to `/PowerAutomateWork/Pagination/PaginationIncoming/`.
  2. Upload 150 small text files (e.g. `file1.txt`, `file2.txt`, etc.).
  3. Open `Pagination_Threshold_Sandbox` in edit mode. Click the settings on `ListAllFiles` and verify **Pagination** is toggled **Off**.
  4. Save the flow and trigger a manual test run.
  5. Go to the run trace. Click on the **CountFiles** Compose card.
* **Expected Result:** The `CountFiles` output displays exactly `100`, confirming that the extra 50 files were skipped due to API limits.

---

#### Test Case 2: Paginated Data Ingestion (Pagination On)
* **Description:** Verify that enabling Pagination with a threshold of 1000 successfully retrieves all 150 files.
* **Test Steps:**
  1. Open the flow in edit mode.
  2. Click the three dots (`...`) on `ListAllFiles` -> **Settings**.
  3. Toggle **Pagination** to **On**.
  4. Enter `1000` in the **Threshold** text box.
  5. Save the flow and run it.
  6. Open the run trace and check the **CountFiles** output.
* **Expected Result:** The `CountFiles` output displays the correct count `150`.

---

#### Test Case 3: Pagination Settings Compilation Verify
* **Description:** Verify that the pagination settings are compiled inside the card schema.
* **Test Steps:**
  1. Open the settings panel on `ListAllFiles`.
  2. Verify that Pagination is turned on and threshold value reads 1000.
* **Expected Result:** The configurations are saved correctly in the flow settings.

---

#### Test Case 4: Audit Log Verification
* **Description:** Verify the final file logs the paginated total file count correctly.
* **Test Steps:**
  1. Go to OneDrive and open folder `/PowerAutomateWork/Pagination/PaginationLogs/`.
  2. Open the file `receipt.txt`.
* **Expected Result:** The file contains the correct text line:
  `Pagination Audit: Total files retrieved from the directory is 150.`
