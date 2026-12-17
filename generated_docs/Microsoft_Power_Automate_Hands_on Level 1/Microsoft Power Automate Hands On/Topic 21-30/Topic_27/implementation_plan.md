# Implementation Plan: Microsoft Power Automate Hands-On Course
## Topic 27: Static Results (Step-by-Step Guide)

This step-by-step guide walks you through configuring **Static Results** to mock action outputs in Power Automate. You will build a hands-on project to practice:
1. Turning Static Results ON for a OneDrive action card.
2. Defining custom mock headers and JSON response bodies.
3. Testing downstream conditions using mocked data payloads.

---

### Step 1: Pre-Create the Folder Path in OneDrive

Create folders for logs.

1. Open **OneDrive** via the App Launcher.
2. Navigate to: `My files > PowerAutomateWork`.
3. Create a new folder named `StaticLogs`.
4. Verify the folder path is `/PowerAutomateWork/StaticLogs`.

---

### Step 2: Initialize the Static Sandbox Flow

Create a new flow inside your solution sandbox.

1. Navigate to the Power Automate Portal: `https://make.powerautomate.com/`.
2. Click **Solutions** -> open `FlowFundamentalsSandbox`.
3. Click **+ New** -> **Automation** -> **Cloud flow** -> **Instant**.
4. Configure parameters:
   * **Flow name:** `Static_Results_Sandbox`
   * **Trigger:** Select **Manually trigger a flow**.
   * Click **Create**.

---

### Step 3: Add Get File Metadata Action

Add the OneDrive action card that we will mock.

1. Click **+** -> **Add an action** below the trigger.
2. Search and select: **Get file metadata - OneDrive for Business**. Rename this action to: `MockFileMetadata`.
3. **Configure File Parameter:**
   * **File:** Type `dummy_file_id` manually in the path field.
   * *Note: Since this file does not exist, running the flow normally would crash. Mocking will allow it to bypass this check and succeed.*

---

### Step 4: Configure Static Results (Mocking outputs)

Toggle Static Results ON to define the mock JSON payload.

1. Click the three dots (`...`) in the top-right corner of the `MockFileMetadata` card -> select **Static Result**.
2. In the configuration panel:
   * Toggle **Enable Static Result** to **On** (checked).
   * **Status:** Select **Succeeded** from the dropdown list.
   * **Name:** Type: `mock_invoice.pdf`
   * **Size:** Type: `500000` *(representing 500 KB)*.
   * **Is Folder?**: Select **No**.
3. Click **Done**.
4. *Note: A beaker icon (chemistry flask) will appear on the card header, indicating that the card's real execution is disabled and mocked outputs are active.*

---

### Step 5: Add Condition Checking Mocked Data

Add downstream logic referencing the mock values.

1. Click **Add an action** below the mocked card.
2. Search and select: **Condition - Control**.
3. **Configure Condition Parameters:**
   * **Choose a value (Left):** Select the **Size** token under `MockFileMetadata` dynamic content.
   * **Operator:** Select **is greater than**.
   * **Choose a value (Right):** Type `100000`.
4. **Configure the True Branch (Yes):**
   * Click **Add an action** inside **If yes**.
   * Search and select: **Create file - OneDrive for Business**. Set parameters:
     * **Folder Path:** Select `/PowerAutomateWork/StaticLogs`.
     * **File Name:** `mock_receipt.txt` (overwrite is enabled).
     * **File Content:** Type: `Mock Execution Succeeded. File evaluated: [Select "Name" token from MockFileMetadata]. Size: [Select "Size" token] bytes.`
5. Click **Save** in the top-right toolbar. Return to the solution explorer.

---

### Step 6: Test and Verify Mocked Operations

Perform a manual run to test the static configurations.

1. **Trigger the Run:**
   * Open `Static_Results_Sandbox` details page -> click **Run** (or Test -> Manually).
   * Click **Run flow** -> **Done**.
2. **Audit Execution Trace & Beaker Icon:**
   * Open the successful run trace.
   * **Verify:**
     * The `MockFileMetadata` card displays a green checkmark and a **beaker icon** next to it.
     * Expand the card. Confirm the Outputs body shows the mock values: Name: `mock_invoice.pdf` and Size: `500000`.
     * The card executed instantly without actually checking OneDrive storage.
     * The downstream **Condition** successfully evaluated to `True` (Yes).
3. **Verify File Receipt in OneDrive:**
   * Go to OneDrive `/PowerAutomateWork/StaticLogs/` and open `mock_receipt.txt`.
   * Confirm the content matches: `Mock Execution Succeeded. File evaluated: mock_invoice.pdf. Size: 500000 bytes.`
   * *This confirms your static mocks behave exactly like real connectors during workflow logic runs.*
 Richmond, USA

---

### Step 7: Detailed Troubleshooting Reference

| Issue | Root Cause | Detailed Solution |
| :--- | :--- | :--- |
| **Bypassed action runs live connection code** | Static results toggled Off. | Open Settings, click Static Result, and toggle Enable Static Result to On. |
