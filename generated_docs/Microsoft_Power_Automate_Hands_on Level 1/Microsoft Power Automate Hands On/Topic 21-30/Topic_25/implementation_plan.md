# Implementation Plan: Microsoft Power Automate Hands-On Course
## Topic 25: Gateway (Step-by-Step Guide)

This step-by-step guide walks you through setting up an **On-Premises Data Gateway** to connect cloud workflows to your local machine's filesystem. You will build a hands-on project to practice:
1. Downloading and installing the personal gateway client.
2. Creating a Gateway Connection inside the Power Automate portal.
3. Building a cloud flow that monitors a local directory (`C:\GatewayIncoming\`) and copies files to OneDrive.

---

### Step 1: Install the On-Premises Data Gateway

Install the gateway client on your local Windows PC to establish a secure tunnel.

1. Open the Power Automate portal: `https://make.powerautomate.com/`.
2. Click the **Gear Settings** icon in the top-right toolbar -> select **Developer resources**.
3. Under **On-premises data gateway**, click **Download**. (This downloads the gateway installation executable).
4. Run the installer (`GatewayInstall.exe`):
   * Select **On-premises data gateway (personal mode)**.
   * Click **Next** -> accept terms -> click **Install**.
5. Once installation is complete, the wizard will prompt you to log in:
   * Enter your M365 sandbox or developer credentials.
6. Register the gateway:
   * Provide a name, e.g. `TraineeLocalPCGateway`.
   * Click **Configure**.
7. Confirm the status displays: *“The gateway TraineeLocalPCGateway is online and ready to be used.”* Close the wizard.

---

### Step 2: Set Up Local directories and Mock Files

Create the monitored directory on your local disk.

1. Open Windows File Explorer.
2. Open your C: drive.
3. Create a new folder named `GatewayIncoming` (the local path will be `C:\GatewayIncoming`).
4. Keep File Explorer open.

---

### Step 3: Create Gateway Connection in Power Automate

Establish the File System connector profile.

1. Navigate to the Power Automate portal. Click **Connections** under the **Data** tab in the sidebar (or search inside portal options).
2. Click **+ New connection**.
3. Search and select: **File System**.
4. Configure parameters:
   * **Root folder:** Type: `C:\GatewayIncoming`
   * **Authentication Type:** Select **Windows Authentication**.
   * **Gateway:** Select **TraineeLocalPCGateway** from the dropdown list.
   * **Username:** Enter your Windows username. *(Format must be: DOMAIN\Username or MACHINE_NAME\Username. To find this, open Command Prompt and type `whoami`)*.
   * **Password:** Enter your Windows account password.
5. Click **Create**.
6. Verify the File System connection displays as "Connected".

---

### Step 4: Build Flow to Monitor the Local Folder

Create a flow inside your solution sandbox.

1. Open solutions -> `FlowFundamentalsSandbox`.
2. Click **+ New** -> **Automation** -> **Cloud flow** -> **Automated**.
3. Configure parameters:
   * **Flow name:** `Local_Gateway_Sync_Flow`
   * **Trigger:** Search and select **When a file is created - File System**.
   * Click **Create**.
4. **Configure Trigger Settings:**
   * **Folder:** Select `/` (the root representing `C:\GatewayIncoming`).
5. Click **Add an action** below the trigger.
6. Search and select: **Create file - OneDrive for Business**. Set parameters:
   * **Folder Path:** Select `/PowerAutomateWork`.
   * **File Name:** Select the **File name** token from the File System trigger outputs.
   * **File Content:** Select the **File content** token from the File System trigger outputs.
7. Click **Add an action** below the OneDrive card.
8. Search and select: **Delete file - File System**.
   * **File:** Select the **File path** token from the trigger outputs.
9. Click **Save** in the top-right toolbar. Return to the solution page.

---

### Step 5: Test and Verify Cloud-to-Local Synchronization

Perform a test run to check gateway operations.

1. Open the details page of `Local_Gateway_Sync_Flow` and verify it is turned **On**.
2. Click **Test** -> select **Manually** -> click **Test**. (The flow will begin polling).
3. **Trigger File Arrival:**
   * Go to your Windows machine. Open File Explorer.
   * Inside `C:\GatewayIncoming\`, create a new text document named `local_test.txt`.
   * Open the file and write: `Hello from my local machine filesystem.` Save the file.
4. **Audit Flow Run Trace:**
   * Return to the Power Automate portal.
   * Within 60 seconds, the flow trigger will detect the file.
   * The execution trace will load. Confirm all cards (Trigger, Create file OneDrive, Delete file File System) show a green checkmark.
5. **Verify File Outputs:**
   * Go to OneDrive `/PowerAutomateWork/`. Confirm `local_test.txt` was copied.
   * Go to your local machine folder `C:\GatewayIncoming\`. Confirm that `local_test.txt` has been automatically deleted.
   * *This confirms your On-Premises Data Gateway establishes a secure tunnel and syncs local files to the cloud successfully.*
 Richmond, USA

---

### Step 6: Detailed Troubleshooting Reference

| Issue | Root Cause | Detailed Solution |
| :--- | :--- | :--- |
| **File System gateway reports offline** | Gateway service stopped. | Open the gateway client application on your local Windows PC and verify connection status reads online. |
