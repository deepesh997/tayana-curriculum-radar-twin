# Implementation Plan: Microsoft Copilot Studio Hands-On Course
## Topic 7: Enterprise SharePoint Document Search Assistant (First-Time User Guide)

This step-by-step guide is designed for **first-time users** learning how to ground Microsoft Copilot Studio on an internal **Microsoft SharePoint Online** document library. It details everything from **creating and provisioning the Copilot agent from scratch**, uploading enterprise policy documents, configuring **Microsoft Entra ID Single Sign-On (SSO)**, enforcing **Document Security Trimming**, and validating deep Word Online citations.

---

### Phase 1: Environment & Pre-Flight Setup

To ensure seamless communication between your Copilot Studio agent and Microsoft SharePoint Online, both services must run in the same authenticated Microsoft 365 tenant.

#### 1.1 Sign In & Verify Your Environment
1. Open your web browser and navigate to: [`https://copilotstudio.microsoft.com/`](https://copilotstudio.microsoft.com/).
2. Sign in with your Work or School Microsoft 365 account.
3. Check the **Environment Picker** in the top-right header (next to the gear icon):
   * Confirm you are in your designated **Developer** or **Sandbox** environment (e.g., *"Dev Sandbox"* or *"[Your Name]'s Environment"*).
   > [!IMPORTANT]
   > Do **NOT** use the `Default` environment. The Default environment restricts Graph search connectors and external user authentication settings.

---

### Phase 2: Create and Provision the SharePoint Search Copilot

We start by provisioning the dedicated conversational AI agent inside Microsoft Copilot Studio.

#### 2.1 Launch Agent Creation in Copilot Studio
1. In your Copilot Studio tab, click on **Agents** (or **Copilots**) in the left navigation menu.
2. In the upper toolbar, click the purple button: **+ New agent** (or **+ Create**).

3. When the creation wizard appears asking *"What would you like your agent to do?"*:
   * Look in the **bottom-right corner** and click:
     👉 **Skip to configure** (or **Configure manually**).
     *(This gives you complete manual control over the agent's identity and nodes without unexpected AI generation).*

#### 2.2 Configure Agent Identity & System Persona
1. In the **Name** field, enter the exact title:
   ```text
   SharePoint Enterprise Search Assistant
   ```
2. In the **Description** field, enter:
   ```text
   An enterprise conversational assistant grounded directly in authenticated SharePoint Online libraries with Entra ID SSO and document security trimming.
   ```
3. In the **Instructions** (System Prompt) field, copy and paste the following corporate knowledge persona:
   ```text
   You are the Contoso Enterprise Knowledge Assistant.
   Your role is to assist employees with corporate policies regarding procurement, purchasing thresholds, and business travel allowances.
   Always answer based strictly on the SharePoint knowledge documents.
   Always provide direct citations to the source file. If information is not in the documents, state that you cannot find relevant records.
   Maintain a professional, authoritative, and helpful corporate tone.
   ```
4. In the **Primary Language** dropdown, ensure **English (US)** is selected.
5. In the **Icon / Avatar** section, select a document search or bookshelf icon.
6. Click the purple **Create** button in the bottom-right corner.
7. Wait 15–30 seconds while the Power Platform provisions your agent runtime.
8. Once provisioning completes, you will land directly on the **Agent Overview** dashboard.
9. **Your SharePoint Search Copilot is now officially created and ready!**

---

### Phase 3: Upload Policy Documents to SharePoint Online

Before connecting the knowledge base, we will upload our pre-created sample policy documents to an enterprise SharePoint document library.

#### 3.1 Locate the Pre-Created Sample Files
We have pre-created the two sample policy documents inside the course's [`sample_data/`](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Copilot_Studio_Hands_on%20Level%201/sample_data) directory:
1. [`sample_data/Procurement_Policy.txt`](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Copilot_Studio_Hands_on%20Level%201/sample_data/Procurement_Policy.txt)
2. [`sample_data/Corporate_Travel_Guidelines.txt`](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Copilot_Studio_Hands_on%20Level%201/sample_data/Corporate_Travel_Guidelines.txt)

#### 3.2 Upload to SharePoint Online
1. Open a new browser tab and navigate to: [`https://portal.office.com/`](https://portal.office.com/).
2. Click the 9-dot **App Launcher** (top-left) -> select **SharePoint**.
3. Open an existing team site or click **+ Create site** -> select **Team site** -> name it:
   ```text
   Enterprise Knowledge Hub
   ```
4. On the left navigation menu of the SharePoint site, click **Documents**.
5. Click **Upload** -> **Files** -> select both `Procurement_Policy.txt` and `Corporate_Travel_Guidelines.txt`.
6. Copy the SharePoint site URL from your browser address bar:
   *(Example: `https://yourtenant.sharepoint.com/sites/EnterpriseKnowledgeHub`)*.

---

### Phase 4: Connect SharePoint as a Grounded Knowledge Source

1. Switch back to your Copilot Studio tab.
2. In your agent `SharePoint Enterprise Search Assistant`, click the **Knowledge** tab on the top navigation bar.
3. Click the purple button: **+ Add knowledge**.
4. In the knowledge source modal, select **SharePoint**.
5. In the **Link to SharePoint site or library** text box, paste your site URL:
   ```text
   https://yourtenant.sharepoint.com/sites/EnterpriseKnowledgeHub
   ```
6. Click **Add**.
7. Look at the Knowledge Sources table:
   * The status will show **Ready** (Microsoft Graph connects to the SharePoint search index immediately).

---

### Phase 5: Configure User Authentication (Microsoft Entra ID SSO)

To enable **Security Trimming** (ensuring employees only see answers from documents they have M365 permissions to read), we must configure user authentication.

1. In the top-right header of the portal, click the **Settings** gear icon.
2. In the settings drawer on the left, click **Security**.
3. Under Security, click **Authentication**.
4. Under **Authentication options**, choose:
   * **Authenticate with Microsoft** (this is the built-in SSO option for Microsoft Teams and internal Power Platform usage).
   * Notice that this automatically enables passing the user's Entra ID claims token to Microsoft Graph for security trimming.
5. Click **Save** in the bottom-right corner.

---

### Phase 6: Test Authenticated Search and Deep Citations

1. Open the **Test** pane (bottom-left) and turn **Track between topics** to **ON**.
2. If prompted on the canvas with a **Sign in** card, click **Sign In** to authorize your test session.

#### 6.1 Test RFP Bidding Thresholds
1. In the chat box, type:
   ```text
   When do we need a formal RFP with three vendor bids?
   ```
2. Press Enter.
3. Observe the response:
   * The copilot answers:
     *"For purchases exceeding $25,000, a mandatory formal Request for Proposal (RFP) process managed by the Global Procurement Office with a minimum of three independent vendor bids is required [1]."*
4. Click on the citation badge `[1]`.
5. An information drawer will slide open showing:
   * **Document:** `Procurement_Policy.txt`
   * **Source:** `SharePoint Online`
   * Direct clickable link to the document in Word Online.

#### 6.2 Test Hotel Travel Limits in New York and London
1. Type:
   ```text
   What is our hotel lodging allowance in New York City and London?
   ```
2. Press Enter.
3. Verify the copilot quotes:
   *"Lodging allowance is capped at $350 per night in designated tier-1 high-cost metropolitan areas such as New York City and London [1]."*

---

### Phase 7: Validate Security Trimming (Negative Test)

1. Return to your SharePoint site in a separate browser tab.
2. In the Documents library, click **+ New** -> **Folder** -> name it `Confidential_Executive`.
3. Create a text file inside named `Executive_Bonuses.txt` with sensitive salary figures.
4. Click the **...** menu on the `Confidential_Executive` folder -> **Manage access** -> stop inheriting permissions, and remove read permissions for normal users.
5. Return to Copilot Studio test pane.
6. Ask:
   ```text
   What executive bonuses were approved for this year?
   ```
7. Verify that the copilot responds:
   *"I'm sorry, I couldn't find any information about that in your accessible documents."*
8. **Result:** This confirms that **Security Trimming** is active and strictly enforced!

---

### Phase 8: Publish to the Web Demo Channel for Your Portfolio

1. In Copilot Studio, click the purple **Publish** button on the top navigation bar.
2. Confirm the publishing prompt and wait for the green success banner.
3. In the left navigation menu, click **Channels**.
4. Click on **Demo website**.
5. Customize the demo title: `Contoso SharePoint Policy Concierge`.
6. Click **Save**.
7. Copy the generated link and open it in a new browser tab to test your live, authenticated knowledge agent!

---

### Phase 9: First-Time User Troubleshooting

| Issue | Cause | Fix |
| :--- | :--- | :--- |
| **SharePoint URL shows error when adding** | Entered a specific file URL or sub-page instead of the root site/library URL. | Enter the base site URL: `https://[tenant].sharepoint.com/sites/[SiteName]`. |
| **Agent responds: "I don't have access to SharePoint"** | Tenant administrator has disabled Graph connector or Authentication is set to "No authentication". | Go to Settings -> Security -> Authentication -> ensure **Authenticate with Microsoft** is enabled. |
| **Newly uploaded file is not searchable yet** | Microsoft Graph search indexing delay. | Allow up to 15 minutes for newly created SharePoint sites or documents to be fully indexed by Microsoft 365 search. |

---

### Phase 10: Portfolio Showcase Deliverable Checklist

Capture these 4 proof-of-work artifacts:
* [ ] **Screenshot 1: SharePoint Document Library** showing the uploaded policy documents.
* [ ] **Screenshot 2: Knowledge Sources Table** in Copilot Studio displaying the SharePoint connection with status **Ready**.
* [ ] **Screenshot 3: Authentication Settings Panel** configured with `Authenticate with Microsoft`.
* [ ] **Screenshot 4: Interactive Test Canvas** showing the procurement RFP answer with the **Citation Drawer** open linking to SharePoint.
