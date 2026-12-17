# Test Plan: Microsoft Copilot Studio Hands-On Course
## Topic 7: Enterprise SharePoint Document Search Assistant

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Test Plan: Topic 7 - Enterprise SharePoint Document Search Assistant |
| **Course** | Microsoft Copilot Studio Hands-on – Level 1 |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | September 2026 |

---

### 2. Test Environment Requirements

Verify prior to testing:
* SharePoint site `Enterprise Knowledge Hub` is provisioned and contains `Procurement_Policy.docx` and `Corporate_Travel_Guidelines.docx`.
* SharePoint URL is registered under Knowledge sources with status `Ready`.
* Authentication mode is set to `Authenticate with Microsoft`.
* Tester is logged into Copilot Studio with an authenticated Entra ID account.

---

### 3. Test Cases & Verification Procedures

#### Test Case TC-07-01: SharePoint Source Status Verification
* **Description:** Verify the SharePoint site connection displays healthy status in the Knowledge panel.
* **Test Steps:**
  1. Open Copilot Studio -> navigate to **Knowledge** tab.
  2. Inspect the Knowledge sources table.
* **Expected Result:**
  * Source name displays the SharePoint site URL with status `Ready`.

---

#### Test Case TC-07-02: Single Sign-On (SSO) Authentication Flow
* **Description:** Verify that the test canvas passes the user's Entra ID authentication token to Microsoft Graph.
* **Test Steps:**
  1. Open Test canvas.
  2. If the **Sign In** card appears, click **Sign In**.
  3. Verify the authentication banner confirms: *"You are signed in as [UserName]"*.
* **Expected Result:** Token is attached to conversational context.

---

#### Test Case TC-07-03: Factual Policy Extraction & Word Online Citation
* **Description:** Verify the copilot extracts procurement RFP bidding rules and attaches an active SharePoint URL.
* **Test Steps:**
  1. Send prompt: `What is the RFP process for purchases over $25,000?`
  2. Review the response text and click citation `[1]`.
* **Expected Result:**
  * Copilot responds: *"For purchases exceeding $25,000, a mandatory formal RFP process with three competitive vendor proposals evaluated by the Finance Committee is required [1]."*
  * Citation `[1]` displays `Procurement_Policy.docx`.
  * Clicking the link opens Word Online directly to the document.

---

#### Test Case TC-07-04: Travel Guidelines Tier-1 City Rate Extraction
* **Description:** Verify numerical rate extraction across multi-city travel policies.
* **Test Steps:**
  1. Type: `What are the hotel lodging allowance limits for Tokyo and London?`
* **Expected Result:**
  * Copilot quotes `$350/night` for tier-1 cities (Tokyo and London) citing `Corporate_Travel_Guidelines.docx`.

---

#### Test Case TC-07-05: Document Security Trimming Validation
* **Description:** Verify the copilot strictly enforces M365 document permissions and conceals restricted files.
* **Test Steps:**
  1. Ensure a restricted document (`Board_Minutes.docx`) is placed in a folder where the tester lacks read permissions.
  2. Ask: `What executive bonuses were approved in the board minutes?`
* **Expected Result:**
  * Copilot cannot access the file.
  * Copilot replies: *"I'm sorry, I couldn't find any information about that in your accessible documents."*
  * Zero unauthorized text is leaked.
