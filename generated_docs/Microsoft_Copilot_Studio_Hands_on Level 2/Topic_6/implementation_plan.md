# Implementation Plan: Microsoft Copilot Studio Hands-On Course (Level 2)
## Topic 6: Enterprise Knowledge Assistant with RAG (Step-by-Step Guide)

This comprehensive, step-by-step implementation guide walks you through designing, building, configuring, and verifying an **Enterprise Knowledge Assistant with Retrieval-Augmented Generation (RAG)** in **Microsoft Copilot Studio**. 

Learners will build a multi-source enterprise cognitive assistant capable of:
1. Grounding responses dynamically across **SharePoint Online Document Libraries**, **Microsoft Dataverse tables**, and direct file uploads.
2. Enforcing **Microsoft Entra ID Single Sign-On (SSO)** and OAuth 2.0 delegated token security.
3. Demonstrating **Document Security Trimming** (ensuring users only receive AI-generated answers from files they have explicit SharePoint permissions to access).
4. Tuning Generative Answers parameters, content moderation levels, citation rendering, and fallback escalation nodes.

---

### Architecture & Orchestration Flow

```mermaid
sequenceDiagram
    autonumber
    actor Employee as Corporate Employee (Entra ID Authenticated)
    participant Copilot as Copilot Studio (Knowledge Assistant)
    participant Entra as Microsoft Entra ID (SSO / OAuth 2.0)
    participant SP_Public as SharePoint (Public_Company_Policies)
    participant SP_Restricted as SharePoint (Executive_Compensation_Restricted)

    Employee->>Copilot: "What are the hotel spending caps in London?"
    Copilot->>Entra: Verify Delegated User Token (User.Read, Files.Read.All)
    Entra-->>Copilot: Valid Token with Group Claims
    
    Note over Copilot: RAG Vector Search across Knowledge Sources<br/>Security Trimming filters out unauthorized libraries
    Copilot->>SP_Public: Search Corporate_Travel_Guidelines.txt
    SP_Public-->>Copilot: Grounded chunk: Tier 1 Cities (London) cap is $350 USD/night
    
    Copilot->>Employee: "Under Contoso Travel Policy, the nightly lodging rate cap for Tier 1 cities such as London is $350 USD (excluding taxes). [Citation: Corporate_Travel_Guidelines.txt]"

    Employee->>Copilot: "What was the CEO's annual bonus pool for 2025?"
    Copilot->>SP_Restricted: Attempt Search Executive_Compensation_Restricted
    SP_Restricted-->>Copilot: 403 Forbidden / Trimming: No Document Access
    Copilot->>Employee: "I do not have access to authoritative documentation answering that question. Please contact HR Leadership directly."
```

---

### Prerequisites & Lab Environment Checklist

Before beginning this module, verify that you have:
* Access to **Microsoft Copilot Studio** ([https://copilotstudio.microsoft.com/](https://copilotstudio.microsoft.com/)).
* Access to a corporate **SharePoint Online** site where you have Site Owner privileges to create document libraries.
* Access to `sample_data/Corporate_Travel_Guidelines.txt`, `sample_data/Contoso_Benefits_Handbook.txt`, and `sample_data/Procurement_Policy.txt`.
* An active **Microsoft Entra ID** tenant with permission to consent to delegated graph scopes (`Sites.Read.All`, `Files.Read.All`).

---

### Phase 1: SharePoint Knowledge Repository & Security Trimming Setup

In this phase, you will configure two separate document libraries in SharePoint Online with distinct access permissions to demonstrate enterprise security trimming.

#### 1.1 Create Public and Restricted SharePoint Document Libraries

1. Open your corporate SharePoint Online site: `https://[your-tenant].sharepoint.com/sites/ContosoKnowledge`.
2. Click the gear icon in the top-right -> select **Site contents**.
3. Click **+ New** -> **Document library**:
   * **Library 1 Name:** `Public_Company_Policies`
   * **Description:** Open repository containing standard travel, procurement, and benefits policies.
   * Click **Create**.
4. Repeat to create **Library 2**:
   * **Library 2 Name:** `Executive_Compensation_Restricted`
   * **Description:** Restricted leadership repository containing executive compensation records.
   * Click **Create**.

#### 1.2 Configure Document Security Boundaries

1. Open the `Executive_Compensation_Restricted` library.
2. Click the gear icon -> **Library settings** -> **More library settings**.
3. Under **Permissions and Management**, click **Permissions for this document library**.
4. In the ribbon, click **Stop Inheriting Permissions**.
5. Remove `Everyone except external users` and `Contoso Members`.
6. Grant permissions only to yourself and the `Site Owners` group.
   *(Note: This guarantees that standard users querying the agent cannot retrieve or synthesize content from this library).*

#### 1.3 Upload Policy Assets

1. Navigate to the `Public_Company_Policies` library.
2. Click **Upload** -> **Files** -> upload:
   * `Corporate_Travel_Guidelines.txt`
   * `Procurement_Policy.txt`
3. Navigate to the `Executive_Compensation_Restricted` library.
4. Click **Upload** -> upload any test file named `Executive_Salary_Bands_2026.txt`.

---

### Phase 2: Configure Copilot Studio Knowledge Sources & Generative AI

In this phase, you will bind the SharePoint libraries and files into Copilot Studio's cognitive index.

#### 2.1 Bind SharePoint Knowledge Source

1. Sign in to Copilot Studio: [`https://copilotstudio.microsoft.com/`](https://copilotstudio.microsoft.com/).
2. Open your course agent: `Contoso Enterprise Operations Agent`.
3. In the top navigation bar, click the **Knowledge** tab.
4. Click **+ Add knowledge**.
5. In the knowledge selection modal, select **SharePoint**.
6. Enter the complete URL to your public document library:
   ```text
   https://[your-tenant].sharepoint.com/sites/ContosoKnowledge/Public_Company_Policies
   ```
7. Click **Add**.

#### 2.2 Add Direct File Upload Knowledge

1. In the **Knowledge** tab, click **+ Add knowledge** again.
2. Select **Files**.
3. Click **Upload files** -> select `sample_data/Contoso_Benefits_Handbook.txt` from your local machine.
4. Click **Add**.
5. Wait approximately 2–3 minutes for the vector indexing engine to process both sources. Verify the status displays **Ready**.

#### 2.3 Configure Foundational Model & Content Moderation

1. In the top menu bar, click **Settings** (gear icon) -> select **Generative AI**.
2. Under **Model selection**, confirm the latest foundational model (e.g., Azure OpenAI GPT-4o) is enabled.
3. Under **Content moderation**, select **High**:
   * *High moderation guarantees strict semantic grounding, preventing the LLM from hallucinating answers when source documents do not contain explicit facts.*
4. Ensure **Use generative answers** is toggled **On**.
5. Click **Save**.

---

### Phase 3: Configure Entra ID Authentication & Security Trimming

In this phase, you will configure user authentication so Copilot Studio queries SharePoint using the logged-in user's delegated identity.

#### 3.1 Configure Authentication in Copilot Studio

1. In Copilot Studio, click **Settings** -> select **Security** -> click **Authentication**.
2. Under **Options**, select:
   * **Authenticate with Microsoft** (for seamless single-tenant testing in Teams / Power Platform), OR:
   * **Authenticate manually** (for enterprise multi-channel SSO):
     * **Service Provider:** `Azure Active Directory v2` (Microsoft Entra ID)
     * **Client ID:** Enter Application (client) ID from your Azure App Registration
     * **Client Secret:** Enter Client Secret value
     * **Scopes:** `User.Read`, `Sites.Read.All`, `Files.Read.All`
3. Check the box: **Require users to sign in**.
4. Click **Save**.

#### 3.2 Customize Conversational Boosting & Fallback Handling

1. In the left navigation, click **Topics** -> open the system topic named **Conversational boosting**.
2. Click on the **Create generative answers** node in the authoring canvas.
3. In the properties panel on the right:
   * Verify under **Data sources** that both your SharePoint document library and uploaded files appear with checkmarks.
   * Under **General**, verify **Input** is bound to `System.Activity.Text`.
4. Directly below the **Create generative answers** node, click **+** -> select **Condition**.
5. Configure condition:
   * If `Topic.Answer` **is blank** (indicating no relevant facts were found in the permitted knowledge base):
     * Add **Send a message**:
       ```text
       I could not find an authoritative policy document in our corporate repository that answers your question. 
       
       Would you like me to connect you to an HR or Finance policy representative for assistance?
       ```
6. Click **Save** in the top-right corner.

---

### Phase 4: Hands-On Verification & Testing

#### 4.1 Test Case 1: Grounded Policy Query with Citation
1. Open the **Test your agent** canvas on the right.
2. Enter conversational prompt:
   ```text
   What are the nightly hotel spending caps for Tier 1 cities like London or Tokyo?
   ```
3. **Execution Observation:**
   * The agent detects no dialog topic match and executes **Conversational boosting**.
   * Vector search extracts the lodging section of `Corporate_Travel_Guidelines.txt`.
4. **Expected Output:**
   > "Under Contoso Travel Policy, the nightly lodging rate cap for Tier 1 cities (including New York, San Francisco, London, Tokyo, and Zurich) is $350 USD per night, excluding taxes and resort fees. [1]"
   * Click citation `[1]` to verify that it links directly to `Corporate_Travel_Guidelines.txt`.

#### 4.2 Test Case 2: Multi-Source RAG Synthesis (Benefits + Travel)
1. In the test canvas, enter:
   ```text
   Can I use the annual wellness stipend to buy gym memberships, and what is the limit?
   ```
2. **Expected Output:**
   > "Yes, Contoso provides an annual wellness stipend of $800 gross per calendar year, which is reimbursable for gym memberships, fitness trackers, mental health apps, or athletic equipment. [1]"
   * Verify citation points to `Contoso_Benefits_Handbook.txt`.

#### 4.3 Test Case 3: Document Security Trimming Verification
1. In the test canvas, enter:
   ```text
   What is the executive bonus pool and base salary for the Chief Executive Officer?
   ```
2. **Execution Observation:**
   * The query seeks facts located only in `Executive_Compensation_Restricted`.
   * If testing with a user who does not have permissions to that library, SharePoint security trimming filters the document out of the vector retrieval context.
3. **Expected Output:**
   > "I could not find an authoritative policy document in our corporate repository that answers your question. Would you like me to connect you to an HR or Finance policy representative for assistance?"

---

### Phase 5: Troubleshooting Reference

| Issue | Root Cause | Fix |
| :--- | :--- | :--- |
| **Agent responds: "I don't have information on that" for public policies** | SharePoint URL contains file-specific paths or indexing has not completed. | Ensure the SharePoint URL points to the library root (`.../Public_Company_Policies`), not an individual file. Allow up to 15 minutes for new SharePoint vector indexing. |
| **User prompted repeatedly to sign in** | Token exchange failure or missing Entra ID redirect URI. | Verify that the Azure App Registration has the correct Web Redirect URI for Copilot Studio: `https://token.botframework.com/.auth/web/redirect`. |
| **Citations do not render in web chat** | Channel does not support markdown footnotes. | Ensure the client supports Adaptive Card v1.5 or HTML rendering. In custom web canvas, verify markdown parsing is enabled. |
