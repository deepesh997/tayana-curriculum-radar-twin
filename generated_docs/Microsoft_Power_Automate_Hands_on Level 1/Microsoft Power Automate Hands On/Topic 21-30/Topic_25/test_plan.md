# Test Plan: Microsoft Power Automate Hands-On Course
## Topic 25: Gateway

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Test Plan: Topic 25 - Gateway |
| **Course** | Microsoft Power Automate Hands-on - Level 1 |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | August 21, 2026 |

---

### 2. Test Environment Requirements

Ensure the sandbox environment matches these criteria:
* **Gateway Install:** The On-premises data gateway client is installed and online on your local Windows PC.
* **Target Directories:** OneDrive folder `/PowerAutomateWork/` is created, and local directory `C:\GatewayIncoming\` exists on the local PC C: drive.
* **Connection Profile:** The File System connection is registered and reports "Connected" status in the portal.
* **Workflows Status:** The flow `Local_Gateway_Sync_Flow` is turned **On**.

---

### 3. Test Cases & Verification Procedures

#### Test Case 1: Gateway Status Validation
* **Description:** Verify that the registered gateway client is online and visible in the portal.
* **Test Steps:**
  1. Open the gateway client app on the local machine and verify the status reads "online".
  2. Navigate to the Power Automate portal, go to the gateways dashboard.
  3. Locate `TraineeLocalPCGateway`.
* **Expected Result:** The portal displays `TraineeLocalPCGateway` with status **Online**.

---

#### Test Case 2: Local File Monitoring Trigger Verification
* **Description:** Verify that adding a local text file triggers the cloud flow.
* **Test Steps:**
  1. Open OneDrive `/PowerAutomateWork/` and verify no `local_test.txt` file exists.
  2. On the local PC, navigate to `C:\GatewayIncoming\`.
  3. Create a new text file `local_test.txt`. Open it and write: `Gateway Test.` Save the file.
  4. Wait 60 seconds. Navigate to the flow details page. Open the run logs.
* **Expected Result:** The execution run trace completes successfully (green checkmark).

---

#### Test Case 3: Cloud Copy Output Verification
* **Description:** Verify that the gateway successfully transferred the file content from the local disk to OneDrive.
* **Test Steps:**
  1. Open OneDrive `/PowerAutomateWork/`.
  2. Locate and open the file `local_test.txt`.
  3. Verify the content.
* **Expected Result:** The file is created in OneDrive and contains the exact text: `Gateway Test.`

---

#### Test Case 4: Local Directory Cleanup Verification
* **Description:** Verify that the local filesystem delete action executes successfully after cloud copy completes.
* **Test Steps:**
  1. Open Windows File Explorer on the local PC.
  2. Open directory `C:\GatewayIncoming\`.
  3. Inspect the folder contents.
* **Expected Result:** The directory `C:\GatewayIncoming\` is empty (the file `local_test.txt` has been deleted).
 Richmond, USA
