# Implementation Plan: Microsoft Copilot Studio Hands-On Course
## Topic 9: Sales Inquiry & Lead Qualification Copilot (First-Time User Guide)

This step-by-step guide is designed for **first-time users** learning how to build an enterprise **Sales Lead Qualification Copilot** in Microsoft Copilot Studio. It details everything from **creating and provisioning the Copilot agent from scratch**, configuring its sales persona, creating a relational table in **Microsoft Dataverse**, authoring **BANT qualification dialogues**, calculating dynamic lead scores (`HOT` vs `STANDARD`), and executing backend inserts via **Power Automate**.

---

### Phase 1: Create and Provision the Copilot Agent in Microsoft Copilot Studio

We start by creating and provisioning the dedicated conversational AI agent inside Microsoft Copilot Studio.

#### 1.1 Sign In & Verify Your Environment
1. Open your web browser (Edge or Chrome).
2. Navigate to: [`https://copilotstudio.microsoft.com/`](https://copilotstudio.microsoft.com/).
3. Sign in with your Work or School Microsoft 365 / Power Platform account.
4. **Check the Environment Picker** in the top-right header (next to the gear icon):
   * Ensure your environment is set to your designated **Developer** or **Sandbox** environment (e.g., *"Dev Sandbox"* or *"[Your Name]'s Environment"*).
   > [!IMPORTANT]
   > Do **NOT** use the `Default` environment. The Default environment restricts custom table creation and solution dependencies.

#### 1.2 Launch the Agent Creation Wizard
1. In the left-hand navigation pane, click on **Agents** (in some portal versions, this is labeled **Copilots**).
2. Look at the top toolbar and click the purple button: **+ New agent** (or **+ Create**).

3. The wizard will appear with an AI prompt asking: *"What would you like your agent to do?"* and displaying agent starter templates.

4. Look in the **bottom-right corner** of that screen and click:
   👉 **Skip to configure** (or **Configure manually**).
   *(This gives you complete manual control over the agent's name, settings, and instructions without automated AI interference).*

#### 1.3 Configure Agent Identity & Persona
1. In the **Name** field, enter the exact title:
   ```text
   Inbound Sales & Lead Qualification Copilot
   ```
2. In the **Description** field, enter:
   ```text
   An autonomous commercial assistant that engages website visitors, qualifies inbound prospects using BANT criteria, and logs priority leads in Microsoft Dataverse.
   ```
3. In the **Instructions** (System Prompt) field, copy and paste the following commercial persona:
   ```text
   You are the Contoso Commercial AI Concierge.
   Your primary objective is to warmly greet prospective enterprise clients, understand their project scope, and capture their business requirements.
   Gather the following details politely: Full Name, Corporate Email, Company Name, Project Budget, and Launch Timeline.
   Maintain an enthusiastic, professional, consultative tone.
   Never quote official binding contracts or legal guarantees.
   ```
4. In the **Primary Language** dropdown, ensure **English (US)** is selected.
5. In the **Icon / Avatar** section, select a commercial chart or briefcase icon.
6. Click the purple **Create** button in the bottom-right corner.
7. Wait 15–30 seconds while the Power Platform provisions your agent runtime in Microsoft Dataverse.
8. Once provisioning completes, you will land directly on the **Agent Overview** dashboard.
9. **Your Copilot Agent is now officially created and ready!**

---

### Phase 2: Customize the Greeting System Topic for Sales

Now that your agent is provisioned, let's configure its greeting so prospective clients receive a commercial welcome with quick-reply buttons.

1. On the top navigation bar, click on **Topics**.
2. Click on the **System** sub-tab.
3. Click on the **Greeting** topic to open the authoring canvas.
4. Locate the **Message** card connected below *Conversation Start*.
5. Click inside the text box and replace the default greeting with:
   ```text
   👋 Welcome to Contoso Enterprise Solutions!
   I am your virtual commercial advisor. Whether you are exploring our enterprise AI platform, requesting a custom price quote, or scheduling a live product demo, I'm here to assist you.
   ```
6. Below the Message card, click the **+ (Insert node)** icon -> select **Ask a question**:
   * Text: `How can our solutions team assist you today?`
   * Identify: `Multiple choice options`
   * Add 3 options:
     * `Request Pricing & Quote`
     * `Schedule Product Demo`
     * `Speak with Sales`
7. For all three options, click **+** -> **Topic management** -> **Go to another topic** (we will connect them to our custom sales topic in Phase 6).
8. Click **Save** in the top-right toolbar.

---

### Phase 3: Create the Relational Lead Table in Microsoft Dataverse

Microsoft Dataverse is the relational database where qualified prospect records are committed.

#### 3.1 Navigate to Power Apps Tables
1. Open a new browser tab and navigate to: [`https://make.powerapps.com/`](https://make.powerapps.com/).
2. Verify your top-right **Environment** matches the sandbox chosen in Phase 1.
3. In the left navigation pane, click **Solutions** -> open `Copilot_Studio_HandsOn_L1` (or click **+ New solution** to create it if starting fresh).
4. Inside your solution, click **+ New** in the top toolbar -> select **Table** -> select **Table (advanced)** or **Set properties**.

#### 3.2 Configure Table Properties
1. In the properties panel on the right:
   * **Display name:** `Sales Lead Record`
   * **Plural name:** `Sales Lead Records`
   * **Primary column Display name:** `Prospect Name`
2. Click the purple **Save** button in the bottom-right corner.
3. Wait 15–30 seconds while Dataverse creates the table schema.

#### 3.3 Add Custom Typed Columns
1. In the table designer, click on the **Columns** tab.
2. Click **+ New column** in the top toolbar to add each of the following 5 columns:
   * **Column 1: Work Email**
     * Display name: `Work Email`
     * Data type: Select **Email**
     * Click **Save**.
   * **Column 2: Company Name**
     * Display name: `Company Name`
     * Data type: Select **Single line of text**
     * Click **Save**.
   * **Column 3: Budget Tier**
     * Display name: `Budget Tier`
     * Data type: Select **Single line of text**
     * Click **Save**.
   * **Column 4: Deployment Timeline**
     * Display name: `Deployment Timeline`
     * Data type: Select **Single line of text**
     * Click **Save**.
   * **Column 5: Lead Classification**
     * Display name: `Lead Classification`
     * Data type: Select **Single line of text**
     * Click **Save**.
3. In the bottom-right corner of the table designer, click **Save Table**.
*(Tip: You can view [`sample_data/sample_leads.csv`](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Copilot_Studio_Hands_on%20Level%201/sample_data/sample_leads.csv) to inspect the structure of records that will populate this table).*

---

### Phase 4: Build the Dataverse Ingestion Flow in Power Automate

#### 4.1 Create the Flow Inside Your Solution
1. In [`https://make.powerautomate.com/`](https://make.powerautomate.com/), open solution `Copilot_Studio_HandsOn_L1`.
2. Click **+ New** -> **Automation** -> **Cloud flow** -> **Instant**.
3. Configure the parameters:
   * **Flow name:** `Capture_Dataverse_Lead_Flow`
   * **Trigger:** Select **When Microsoft Copilot Studio calls a flow** (or **When Power Virtual Agents calls a flow**).
   * Click **Create**.

#### 4.2 Configure the 6 Trigger Inputs
1. Click on the trigger card.
2. In the configuration panel on the left, add 6 text inputs by clicking **+ Add an input** -> **Text**:
   * Input 1: `ProspectName`
   * Input 2: `WorkEmail`
   * Input 3: `CompanyName`
   * Input 4: `BudgetTier`
   * Input 5: `DeploymentTimeline`
   * Input 6: `LeadRating`

#### 4.3 Add the Dataverse "Add a new row" Action
1. Below the trigger card, click the **+ (Insert action)** button.
2. In the action search drawer on the left, search for `Microsoft Dataverse` -> select the connector **Microsoft Dataverse** (or search for AI Builder actions when adding intelligence).

3. In the actions list, select: **Add a new row**.
4. Configure the fields:
   * **Table name:** Search and select **Sales Lead Records**.
   * Map table columns to trigger dynamic content:
     * **Prospect Name:** Select dynamic content `ProspectName`
     * **Work Email:** Select dynamic content `WorkEmail`
     * **Company Name:** Select dynamic content `CompanyName`
     * **Budget Tier:** Select dynamic content `BudgetTier`
     * **Deployment Timeline:** Select dynamic content `DeploymentTimeline`
     * **Lead Classification:** Select dynamic content `LeadRating`

#### 4.4 Send Sales Alert Email via Office 365 Outlook
1. Below the Dataverse card, click **+** -> select **Send an email (V2)** (Office 365 Outlook).
2. Configure the notification email:
   * **To:** Enter your test email address (representing the Sales Leadership inbox).
   * **Subject:** `🚨 INBOUND LEAD [@{triggerBody()?['text_5']}]: @{triggerBody()?['text_2']}`
   * **Body:**
     ```html
     <h3>New Inbound Sales Lead Captured via Copilot</h3>
     <p>An enterprise prospect has completed conversational qualification:</p>
     <ul>
       <li><strong>Prospect:</strong> @{triggerBody()?['text']}</li>
       <li><strong>Email:</strong> @{triggerBody()?['text_1']}</li>
       <li><strong>Company:</strong> @{triggerBody()?['text_2']}</li>
       <li><strong>Budget:</strong> @{triggerBody()?['text_3']}</li>
       <li><strong>Timeline:</strong> @{triggerBody()?['text_4']}</li>
       <li><strong>Lead Priority:</strong> @{triggerBody()?['text_5']}</li>
     </ul>
     <p>Please review and initiate outreach in accordance with lead SLA.</p>
     ```

#### 4.5 Advanced Action Governance: Timeouts, Retries & Data Protection (Masking Lead PII)
When handling prospective customer contact details (corporate email, prospect name, budget estimates), enterprise governance standards require securing sensitive personal identifiable information (PII):
1. Click on the action card (e.g., *Add a new row* or *Send an email*).
2. In the properties drawer on the left, switch to the **Settings** tab.
3. Configure the settings:
   * **Action timeout:** Set to `PT15M` (15 minutes) or `P1D` to prevent runaway executions.
   * **Retry policy:** Keep at `Default` (handles HTTP 429 and transient network failures).
   * **Secure inputs:** Toggle to **On** to mask incoming prospect data in run history.
   * **Secure outputs:** Toggle to **On** to prevent customer PII from displaying in plain text in execution audit logs.

#### 4.6 Enterprise Architecture: AI Sentiment Analysis & Predictive Scoring (Optional Enrichment)
In advanced sales automation, cloud flows can augment lead qualification using Microsoft AI Builder:
* **Sentiment Analysis:** Ingest prospect conversational remarks and evaluate purchase enthusiasm using the **Analyze sentiment** action card.
* **Predictive Lead Conversion:** Pass BANT parameters into an AI Builder custom prediction model using the **Predict by field** action card to calculate a mathematical close probability score (0.00 to 1.00).

#### 4.7 Configure Return Outputs & Save
1. Click on the final step: **Return value(s) to Power Virtual Agents**.
2. Click **+ Add an output** -> select **Text**:
   * Name: `LeadReferenceID`
   * Value: Click the Expression (fx) tab -> enter:
     ```text
     concat('LEAD-', utcNow('yyMMdd-HHmm'))
     ```
3. Click **+ Add an output** -> select **Text**:
   * Name: `AssignedRep`
   * Value: Enter `Enterprise Solutions Advisory Team`.
4. Click **Save** in the top-right toolbar. Verify 0 errors in Flow Checker.

---

### Phase 5: Build the Sales Inquiry & BANT Qualification Topic

Now switch back to your agent **Inbound Sales & Lead Qualification Copilot** in Copilot Studio.

#### 5.1 Create the Topic & Add Triggers
1. Switch to your Copilot Studio tab: [`https://copilotstudio.microsoft.com/`](https://copilotstudio.microsoft.com/).
2. Inside your agent, click on the **Topics** tab on the top navigation bar.
3. Select the **Custom** sub-tab.
4. Click **+ Add a topic** -> **From blank**.
5. Rename the topic from *Untitled* to:
   ```text
   Sales Inquiry & Lead Capture
   ```
6. In the **Trigger Phrases** panel on the right, add these 6 trigger phrases:
   * `I want to purchase your software`
   * `Sales inquiry`
   * `Pricing and quotes`
   * `Schedule an enterprise demo`
   * `Request a price quote`
   * `Contact sales`

#### 5.2 Capture Prospect Contact Details
1. Click **+ (Insert node)** below the trigger -> select **Ask a question**:
   * Text: `Thank you for considering Contoso! What is your full name?`
   * Identify: `Person name` (System Entity)
   * Save response as: `varProspectName`
2. Below that, click **+** -> select **Ask a question**:
   * Text: `What is your corporate business email address?`
   * Identify: `Email` (System Entity)
   * Save response as: `varWorkEmail`
3. Below that, click **+** -> select **Ask a question**:
   * Text: `What company or organization do you represent?`
   * Identify: `User's entire response`
   * Save response as: `varCompanyName`

#### 5.3 Capture BANT Budget & Timeline
1. Below the company name question, click **+** -> select **Ask a question**:
   * Text: `What is your estimated project budget for this initiative?`
   * Identify: `Multiple choice options`
   * Add 3 options:
     * `Under $10,000`
     * `$10,000 to $50,000`
     * `Over $50,000`
   * Save response as: `varBudgetTier`
2. Below that, click **+** -> select **Ask a question**:
   * Text: `What is your targeted deployment timeline?`
   * Identify: `Multiple choice options`
   * Add 3 options:
     * `Immediately (< 1 month)`
     * `1 to 3 months`
     * `6+ months`
   * Save response as: `varTimeline`

#### 5.4 Configure Algorithmic Lead Scoring
1. Below the timeline question, click **+** -> select **Branching** -> select **Add a condition**.
2. Configure the condition rule:
   * Select variable `varBudgetTier` -> `is equal to` -> Value: `Over $50,000`
   * Click **+ Add condition** -> select `varTimeline` -> `is equal to` -> Value: `Immediately (< 1 month)`
3. **If Both Conditions are True (HOT LEAD Branch):**
   * Click **+** on this branch -> select **Variable management** -> select **Set variable value**:
     * Variable: Create `varRating`
     * Value: `"HOT"`
4. **Else (STANDARD LEAD Branch):**
   * Under the Else branch, click **+** -> select **Variable management** -> select **Set variable value**:
     * Variable: `varRating`
     * Value: `"STANDARD"`
5. Click **Save** in the top-right toolbar.

---

### Phase 6: Connect the Flow via "Call an action" & Render Confirmation

1. Below the scoring condition branches, merge the paths and click **+** -> select **Call an action**.
2. In the right-hand panel, select: **Capture_Dataverse_Lead_Flow**.
3. Map the 6 inputs:
   * `ProspectName` $\leftarrow$ `varProspectName`
   * `WorkEmail` $\leftarrow$ `varWorkEmail`
   * `CompanyName` $\leftarrow$ `varCompanyName`
   * `BudgetTier` $\leftarrow$ `varBudgetTier`
   * `DeploymentTimeline` $\leftarrow$ `varTimeline`
   * `LeadRating` $\leftarrow$ `varRating`
4. The outputs will store in `varRefID` and `varRep`.

5. Below the action card, click **+** -> select **Branching** -> **Add a condition**:
   * Condition: `varRating` is equal to `HOT`.

6. **Under the HOT Lead Branch:**
   * Click **+** -> select **Send a message**:
     ```text
     🔥 Priority Inquiry Confirmed!
     
     Thank you, {varProspectName} from {varCompanyName}.
     Your request has been registered under Reference ID: {varRefID}.
     
     Because of your immediate launch timeline, an Executive Solutions Director will contact you at {varWorkEmail} within 2 business hours!
     ```

7. **Under the STANDARD Lead Branch:**
   * Click **+** -> select **Send a message**:
     ```text
     ✅ Inquiry Received!
     
     Thank you, {varProspectName}.
     Your request has been registered under Reference ID: {varRefID}.
     
     Our Sales Advisory team will review your requirements and follow up shortly with custom pricing and demo materials.
     ```

8. Below both branches, click **+** -> **Topic management** -> **End of conversation**.
9. Click **Save** in the top-right toolbar. Verify 0 errors in the Topic Checker.

---

### Phase 7: Test Inbound Lead Capture & Verify Dataverse Records

1. Open the **Test** pane (bottom-left) and toggle **Track between topics** to **ON**.
2. Click the circular **Reset** button.
3. In the chat box, type:
   ```text
   I would like to get a price quote for my company
   ```
4. Follow the interactive prompts:
   * Name: `Elena Rostova`
   * Email: Enter your real email address.
   * Company: `AeroTech Dynamics`
   * Budget: Select `Over $50,000`
   * Timeline: Select `Immediately (< 1 month)`
5. Watch the flow execution animation.
6. Verify the copilot displays the **🔥 Priority Inquiry Confirmed** message with the dynamic Lead Reference ID.
7. Switch to your Power Apps tab: [`https://make.powerapps.com/`](https://make.powerapps.com/).
8. Navigate to **Tables** -> click **Sales Lead Records** -> click the **Data** tab.
9. **Verify that a new row exists** with Elena Rostova, AeroTech Dynamics, and Lead Classification `HOT`!
10. Check your Outlook mailbox to confirm the arrival of the high-priority sales alert email!

---

### Phase 8: Publish to the Web Demo Page for Your Portfolio

1. In Copilot Studio, click the purple **Publish** button on the top navigation bar.
2. Confirm the publishing prompt and wait for the green success banner.
3. In the left navigation menu, click **Channels**.
4. Click on **Demo website**.
5. Customize the demo title: `Contoso Inbound Sales & Lead Portal`.
6. Click **Save**.
7. Copy the generated link and open it in a new browser tab to test your live, public sales agent!

---

### Phase 9: First-Time User Troubleshooting

| Issue | Root Cause | Exact Fix |
| :--- | :--- | :--- |
| **Dataverse "Add a new row" shows red error in Flow** | A custom column was marked as "Business Required" in Dataverse but left unmapped in Power Automate. | Open Power Apps -> Tables -> `Sales Lead Records` -> Columns. Ensure all required columns have mapped values in the flow. |
| **Lead Rating always evaluates to "STANDARD"** | Text in the condition does not match the Multiple Choice option text. | Ensure the condition matches the option string character-for-character, including spaces: `Over $50,000` and `Immediately (< 1 month)`. |
| **Data tab in Power Apps displays 0 rows** | View is filtered to "My Active Records" while the flow created the row as the connection identity. | Change the view selector in the top-right of the table grid from "My Active Records" to **All Records**. |
| **Flow does not appear in "Call an action" list** | Flow was created outside the Solution or does not use the Copilot trigger. | Verify that `Capture_Dataverse_Lead_Flow` is listed inside `Copilot_Studio_HandsOn_L1` in Power Automate. |

---

### Phase 10: Portfolio Showcase Deliverable Checklist

Capture these 4 proof-of-work artifacts to include in your portfolio case study:
* [ ] **Screenshot 1: Dataverse Table Schema** showing the custom typed columns in Power Apps (`Sales Lead Records` columns).
* [ ] **Screenshot 2: Dataverse Table Data View** displaying the newly inserted lead record from the bot conversation.
* [ ] **Screenshot 3: Copilot Studio Authoring Canvas** displaying the BANT qualification questions and conditional scoring logic.
* [ ] **Screenshot 4: Interactive Test Canvas** showing the Hot Lead confirmation card with dynamic variables and reference ID.

#### Visual Implementation Deliverables Reference
The key architectural and runtime visual checkpoints verified in this implementation include:

1. **Copilot Studio Agent Dashboard & Provisioning:**
   

2. **Copilot Studio Agent Creation Wizard & Templates:**
   

3. **Power Automate Cloud Flow Ingestion Canvas:**
   

4. **Action Governance & Sensitive Lead PII Masking (Secure Inputs/Outputs):**
   

