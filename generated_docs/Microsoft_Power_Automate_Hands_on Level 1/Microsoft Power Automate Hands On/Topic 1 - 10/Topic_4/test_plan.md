# Test Plan: Microsoft Power Automate Hands-On Course
## Topic 4: Dynamic Content

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Test Plan: Topic 4 - Dynamic Content |
| **Course** | Microsoft Power Automate Hands-on - Level 1 |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | August 21, 2026 |

---

### 2. Test Environment Requirements

Ensure the sandbox environment matches these criteria:
* **Target Directories:** OneDrive folder `/PowerAutomateWork/DynamicIncoming/` is created.
* **Workflows Status:** The flow `Dynamic_Content_Explorer` is turned **On**.
* **OAuth Connections:** OneDrive connections are active.

---

### 3. Test Cases & Verification Procedures

#### Test Case 1: Automated File Metadata Extraction (Visual Tokens)
* **Description:** Verify that the visual dynamic content tokens (File Name and Path) parse and resolve correctly.
* **Test Steps:**
  1. Open OneDrive and navigate to `/PowerAutomateWork/DynamicIncoming/`.
  2. Upload a text file named `data_sheet.csv`. Write some placeholder text inside.
  3. Wait 60 seconds for the flow to execute.
  4. Open the Power Automate portal, go to Solutions -> `FlowFundamentalsSandbox` -> open the latest run for `Dynamic_Content_Explorer`.
  5. Expand the **CompileMetadata** card.
* **Expected Result:** The `CompileMetadata` outputs block displays:
  `File Name: data_sheet.csv`
  `Path: /PowerAutomateWork/DynamicIncoming/data_sheet.csv`

---

#### Test Case 2: Manual Expression Outputs Reference Verification
* **Description:** Verify that the manually written expression successfully retrieves the nested `Size` parameter from the action's output payload.
* **Test Steps:**
  1. Inspect the same execution trace from Test Case 1.
  2. Scroll down to the **CompileMetadata** output block.
  3. Locate the `Size in Bytes` line.
  4. Go to OneDrive, right-click `data_sheet.csv` -> select **Details**. Verify the size in bytes matches the flow outputs.
* **Expected Result:** The `CompileMetadata` outputs block displays a line matching:
  `Size in Bytes: [exact file size, e.g. 24]`
  This verifies that the expression `outputs('Get_file_metadata')?['body/Size']` successfully bypassed the lack of dynamic panel token.

---

#### Test Case 3: Action Name Space-to-Underscore Evaluation
* **Description:** Verify that the expression compiler executes successfully when spaces are replaced with underscores.
* **Test Steps:**
  1. Open the flow in edit mode.
  2. Double-click the `Get file metadata` card. Rename the action to `Get File Metadata SpaceTest`.
  3. Verify that the expression on the `CompileMetadata` card is updated by the compiler or manually change the expression to:
     `outputs('Get_File_Metadata_SpaceTest')?['body/Size']`
  4. Save the flow and test run.
* **Expected Result:** The flow compiles successfully and executes without throwing a runtime expression syntax error.
