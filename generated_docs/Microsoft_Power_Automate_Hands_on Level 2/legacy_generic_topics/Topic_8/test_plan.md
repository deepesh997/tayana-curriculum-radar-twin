# Test Plan: Microsoft Power Automate Hands-On Course
## Level 2 Topic 8: Build a Scalable File Processing Workflow

This document details the test scenarios, parameters, and step-by-step verification steps to validate the build and successful execution of the **InboundDocumentGateway** automated file processing pipeline.

---

### 1. Test Environment Setup & Preconditions

Ensure the following configuration preconditions are verified before beginning tests:
*   **Web Browser Compatibility:** Active session running in Google Chrome (v100+) or Microsoft Edge (v100+).
*   **SharePoint Access:** Active developer credentials to a SharePoint site. The list `DocumentRegistry` must be provisioned.
*   **M365 Accounts:** User is authenticated in Power Automate, Outlook, and OneDrive.
*   *Reference:* [Microsoft 365 Environment Setup Overview](https://learn.microsoft.com/en-us/power-platform/admin/environments-overview).

---

### 2. Test Cases

#### Test Case 1: OneDrive Folder Setup Verification
*   **ID:** `TC-001` (Req: `REQ-004`, `FR-001`, `FR-006`, `FR-010`)
*   **Description:** Confirm folder creation in OneDrive for Business.
*   **Steps:**
    1. Navigate to OneDrive via `portal.office.com`.
    2. Open: `My files > PowerAutomateWork`.
    3. Confirm the following folders exist:
        *   `IncomingUploads`
        *   `Archive/DataSheets`
        *   `Archive/Reports`
        *   `Archive/Texts`
        *   `Archive/Corrupt`
        *   `SyncLogs`
*   **Expected Result:** Relative paths `/IncomingUploads`, `/Archive/[Subfolders]`, and `/SyncLogs` exist on OneDrive.
*   **Priority:** High

---

#### Test Case 2: SharePoint Registry List Columns Verification
*   **ID:** `TC-002` (Req: `TR-001`, `FR-007`)
*   **Description:** Verify table columns and fields inside SharePoint Online.
*   **Steps:**
    1. Navigate to your SharePoint site.
    2. Open list `DocumentRegistry` -> verify columns:
        *   Title (File Name)
        *   FileSize
        *   Category
        *   StoragePath
        *   UploadedBy
        *   UploadTime
*   **Expected Result:** SharePoint List schemas match requirements.
*   **Priority:** High

---

#### Test Case 3: Flow Trigger & Variable Settings
*   **ID:** `TC-003` (Req: `REQ-001`, `FR-001`)
*   **Description:** Verify trigger parameters and extension variables.
*   **Steps:**
    1. Open `InboundDocumentGateway` in flow Edit mode.
    2. Check trigger folder. Verify it points to `/IncomingUploads`.
    3. Expand variables: Confirm `VarExtension` and `VarCategory` are type `String` with empty values.
*   **Expected Result:** Trigger monitors upload folder, and parameters initialize.
*   **Priority:** High

---

#### Test Case 4: Substring Extension Extraction
*   **ID:** `TC-004` (Req: `FR-003`, `TR-002`)
*   **Description:** Verify low-code file name extension extraction logic.
*   **Steps:**
    1. Inspect compose card `ExtractFileExtension`.
    2. Verify inputs match expression: `toLower(last(split(triggerBody()?['Name'], '.')))`.
*   **Expected Result:** Substring returns file extension (e.g. `'pdf'`) in lowercase.
*   **Priority:** High

---

#### Test Case 5: File Size & Format Validation Check Gates
*   **ID:** `TC-005` (Req: `FR-002`, `FR-004`, `TR-003`)
*   **Description:** Verify conditional checks for sizes and allowed formats.
*   **Steps:**
    1. Expand condition card `CheckFileSizeAndFormat`.
    2. Verify it validates:
        *   Size >= 10000 bytes.
        *   Size <= 5000000 bytes.
        *   Allowed array `createArray('pdf', 'txt', 'docx', 'xlsx')` contains the extracted extension.
*   **Expected Result:** Conditional logic checks file boundaries and extension list.
*   **Priority:** High

---

#### Test Case 6: Switch Category Sorting & Archiving
*   **ID:** `TC-006` (Req: `FR-005`, `FR-006`)
*   **Description:** Verify switch cases branching and folder movements.
*   **Steps:**
    1. Expand **Switch** block. Confirm it evaluates `VarExtension`.
    2. Verify cases:
        *   `xlsx` -> sets category to `Data`, copies to `/Archive/DataSheets`.
        *   `pdf` -> sets category to `Reports`, copies to `/Archive/Reports`.
        *   `txt` -> sets category to `Documents`, copies to `/Archive/Texts`.
        *   `docx` -> sets category to `Documents`, copies to `/Archive/Texts`.
    3. Verify **Delete file** runs after Switch to delete source files.
*   **Expected Result:** Switch routes categories, and copy/delete steps archive files.
*   *Reference:* [OneDrive Connector Reference Guide](https://learn.microsoft.com/en-us/connectors/onedriveforbus/).

---

#### Test Case 7: End-to-End Document Ingestion Run
*   **ID:** `TC-007` (Req: `FR-001`, `FR-006`, `FR-007`, `FR-008`, `FR-009`, `FR-010`)
*   **Description:** Upload valid, oversized, empty, and unsupported files, auditing directories, SharePoint entries, emails, and logs.
*   **Steps:**
    1.  Inside designer, click **Test** -> select **Manually** -> click **Test**.
    2.  Upload sample text file (e.g. `notes.txt`, size 15KB) to OneDrive `/IncomingUploads/`.
    3.  Confirm flow trace executes. Verify file moves to `/Archive/Texts/`, deleted from queue, SharePoint list adds record, and uploader receives success confirmation email.
    4.  **Test Format Rejection:** Upload `image.png` (unsupported format). Confirm file is moved to `/Archive/Corrupt/`, deleted from queue, and rejection email is sent.
    5.  **Test Size Rejection:** Upload a blank text file (0 bytes). Confirm file is rejected and rejection email sent.
    6.  *Test Failure:* Disconnect SharePoint. Upload valid text file. Verify OneDrive `processing_errors.txt` logs the exception.
*   **Expected Result:** Valid files index and move, rejected sheets route corrupt folders and alert uploaders, and outages log exceptions.
*   **Priority:** High
