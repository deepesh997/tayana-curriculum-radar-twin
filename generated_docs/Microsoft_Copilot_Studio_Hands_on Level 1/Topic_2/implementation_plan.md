# Implementation Plan: Microsoft Copilot Studio Hands-On Course
## Topic 2: Knowledge-Based FAQ Copilot (First-Time User Guide)

This step-by-step guide is designed for **first-time users** learning to build a **Generative Answers (RAG)** copilot in Microsoft Copilot Studio. It covers how to **create and provision the Copilot agent from scratch**, ingest public websites, upload corporate handbooks, configure content moderation, and verify grounded answers with direct citations.

---

### Phase 1: Environment & Pre-Flight Setup

#### 1.1 Sign In & Verify Your Environment
1. Open your web browser (Edge or Chrome).
2. Navigate to: [`https://copilotstudio.microsoft.com/`](https://copilotstudio.microsoft.com/).
3. Sign in using your Work or School Microsoft 365 account.
4. **Check the Environment Picker** in the top-right header (next to the gear icon):
   * Confirm your environment is set to your designated **Developer** or **Sandbox** environment (e.g., *"Dev Sandbox"* or *"[Your Name]'s Environment"*).
   > [!IMPORTANT]
   > Do **NOT** use the `Default` environment. The Default environment frequently blocks file uploads and external web crawlers.

---

### Phase 2: Create and Provision the Knowledge FAQ Copilot

We start by provisioning the dedicated conversational AI agent inside Microsoft Copilot Studio.

#### 2.1 Launch the Agent Creation Wizard
1. In the left-hand navigation pane, click on **Agents** (or **Copilots**).
2. In the upper toolbar, click the purple button: **+ New agent** (or **+ Create**).

3. When the creation wizard appears asking *"What would you like your agent to do?"*:
   * Look in the **bottom-right corner** and click:
     👉 **Skip to configure** (or **Configure manually**).
     *(This gives you complete manual control over the agent's identity and nodes without automated AI interference).*

#### 2.2 Configure Agent Identity & System Persona
1. In the **Name** field, enter the exact title:
   ```text
   Corporate Knowledge & FAQ Copilot
   ```
2. In the **Description** field, enter:
   ```text
   An AI-powered organizational knowledge assistant that answers employee policy inquiries from handbooks and websites with verified citations.
   ```
3. In the **Instructions** (System Prompt) field, copy and paste the following knowledge persona:
   ```text
   You are the Contoso HR and Benefits Knowledge Assistant.
   Your role is to provide accurate, concise, and helpful answers strictly based on the company's uploaded handbooks and official public documentation.
   Always cite the source document. If a policy or fact is not mentioned in the knowledge base, politely state: "I'm sorry, I cannot find information regarding that policy in the company handbook."
   Never speculate or provide ungrounded advice.
   ```
4. In the **Primary Language** dropdown, ensure **English (US)** is selected.
5. In the **Icon / Avatar** section, select a book or graduation cap icon.
6. Click the purple **Create** button in the bottom-right corner.
7. Wait 15–30 seconds while the Power Platform provisions your agent runtime.
8. Once provisioning completes, you will land directly on the **Agent Overview** dashboard.
9. **Your Knowledge FAQ Copilot is now officially created and ready!**

---

### Phase 3: Connect Knowledge Sources (Web and Files)

#### 3.1 Ingest a Public Website
1. On the top navigation bar of your agent, click the **Knowledge** tab (located between *Topics* and *Actions*).
2. Click the purple button: **+ Add knowledge**.
3. In the modal dialog, select: **Public websites**.
4. In the **Link to public website** text box, enter:
   ```text
   https://learn.microsoft.com/en-us/training/
   ```
5. Click the **Add** button in the bottom-right corner.
6. Notice the URL appears in the Knowledge Sources table with status **Ready**.

#### 3.2 Upload the Pre-Created Benefits Handbook
We have pre-created the sample benefits handbook inside the course's [`sample_data/`](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Copilot_Studio_Hands_on%20Level%201/sample_data) directory:
* File Path: [`sample_data/Contoso_Benefits_Handbook.txt`](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Copilot_Studio_Hands_on%20Level%201/sample_data/Contoso_Benefits_Handbook.txt)

1. Under the **Knowledge** tab, click **+ Add knowledge** again.
2. Select **Upload files**.
3. In the upload drawer, browse to or drag-and-drop `sample_data/Contoso_Benefits_Handbook.txt`.
   * *(Note: Supported formats include `.txt`, `.pdf`, `.docx`, `.pptx`, `.xlsx` up to 3 MB per file).*
4. Click **Add**.
5. Watch the status indicator in the table:
   * It will display **Processing...** while generating vector embeddings.
   * After 30 to 60 seconds, refresh the page. The status will change to **Ready**.
6. Both your Public Website and uploaded handbook are now active knowledge sources!

---

### Phase 4: Configure Generative AI & Moderation Settings

1. In the top-right header of the portal, click the **Settings** gear icon.
2. In the settings drawer on the left, click **Generative AI**.
3. Configure the grounding controls:
   * **Use generative answers:** Ensure this toggle is **Enabled**.
   * **Content moderation:** Select **Medium (Default)**.
     * *High:* Strictest grounding; won't answer if confidence is low.
     * *Medium:* Balanced; recommended for enterprise corporate FAQs.
4. Scroll down to verify that under **Knowledge sources**, both your uploaded handbook and website are checked.
5. Click **Save** in the bottom-right corner.

---

### Phase 5: Test RAG, Citations & Fallback in the Test Pane

1. In the bottom-left corner, click the **Test** button to open the test simulator.
2. Turn **Track between topics** to **ON**.
3. Click the circular **Reset** button to ensure a clean session.

#### 5.1 Test Factual Document Grounding (Dental Allowance)
1. In the chat box, type:
   ```text
   What is the annual dental allowance for employees?
   ```
2. Press Enter.
3. Observe the response:
   * The copilot answers:
     *"Dental allowance is capped at $2,500 per covered individual per calendar year for preventive, basic, and major restorative services [1]."*
   * Notice the superscript citation badge: `[1]`.
4. Click on `[1]`.
5. An information pane will slide open showing:
   * **Source:** `Contoso_Benefits_Handbook.txt`
   * **Excerpt:** The exact paragraph from section 1 of your text file.
   * This proves your agent is performing **Retrieval-Augmented Generation (RAG)**!

#### 5.2 Test Specific Extraction (Home Office Stipend)
1. Type:
   ```text
   How much can I claim for setting up my home office desk?
   ```
2. Press Enter.
3. Verify the copilot quotes: *"$750 one-time stipend under code 'WIFI-STIPEND' within 60 days of joining [1]"*.

#### 5.3 Test Multi-Turn Nuance (Parental Leave)
1. Type:
   ```text
   How many weeks of parental leave do primary caregivers receive?
   ```
2. Press Enter.
3. Verify the copilot states: *"Primary caregivers receive 16 weeks of fully paid parental leave [1]"*.

#### 5.4 Negative Anti-Hallucination Test (Out-of-Scope)
1. Type an ungrounded, non-company question:
   ```text
   What is the capital city of Australia?
   ```
2. Press Enter.
3. Observe the output:
   * Because of your system instructions and moderation threshold, the copilot replies:
     *"I'm sorry, I cannot find information regarding that in the company handbook."*
   * This proves the copilot does **not** hallucinate or provide unverified general internet answers.

---

### Phase 6: Publish to the Web Demo Channel for Your Portfolio

1. Click the purple **Publish** button on the top navigation bar.
2. Click **Publish** in the confirmation dialog.
3. Wait for the green confirmation banner: *"Your agent has been published successfully."*
4. In the left navigation pane, click **Channels**.
5. Click on **Demo website**.
6. Customize the title: `Contoso Corporate Knowledge & Policy FAQ`.
7. Click **Save**.
8. Copy the generated link and open it in a new browser tab to test your live, public RAG assistant!

---

### Phase 7: First-Time User Troubleshooting

| Problem | Root Cause | Solution |
| :--- | :--- | :--- |
| **Document upload fails with error** | File is larger than 3 MB or is an image PDF without selectable text. | Use the pre-created plain text file `sample_data/Contoso_Benefits_Handbook.txt`. |
| **File status stays on "Processing" indefinitely** | Temporary Power Platform backend delay. | Wait 2 minutes, then refresh your browser page using F5. The status will typically display `Ready`. |
| **Agent responds: "I don't know the answer"** | Question wording is too dissimilar, or Moderation is set too High. | Go to Settings -> Generative AI -> ensure Moderation is set to **Medium**, and verify the file checkbox is enabled. |
| **No citations appear on the answer** | Citation rendering is disabled or the answer came from ungrounded pre-training. | Ensure **Use generative answers** is toggled On in Settings and the question directly quotes policy terms. |

---

### Phase 8: Portfolio Showcase Deliverable Checklist

Capture these 4 artifacts for your portfolio:
* [ ] **Screenshot 1: Knowledge Sources Table** showing both the file and website with status **Ready**.
* [ ] **Screenshot 2: Generative AI Settings Panel** showing the moderation level set to Medium.
* [ ] **Screenshot 3: Interactive Test Canvas** showing the Dental Allowance answer with the **Citation Drawer** open displaying the text excerpt.
* [ ] **Screenshot 4: The Negative Refusal Test** showing the bot politely refusing an out-of-scope question to prove anti-hallucination compliance.
