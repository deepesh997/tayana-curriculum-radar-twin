# Implementation Plan: Microsoft Copilot Studio Hands-On Course
## Topic 4: IT Service Desk Copilot with Power Automate (First-Time User Guide)

This step-by-step guide is designed for **first-time users** learning how to build an enterprise **IT Service Desk Copilot** in Microsoft Copilot Studio connected to **Power Automate**. It details everything from **creating and provisioning the Copilot agent from scratch**, customizing its IT helpdesk persona and greeting, building an automated cloud flow that generates unique ticket numbers, calculating SLAs, and dispatching email receipts.

---

### Phase 1: Environment & Solution Preparation

To ensure seamless communication between your Copilot Studio agent and Power Automate cloud flow, both components must reside in the same **Power Platform Solution**.

#### 1.1 Sign In & Verify Your Environment
1. Open your web browser and navigate to: [`https://copilotstudio.microsoft.com/`](https://copilotstudio.microsoft.com/).
2. Sign in with your Work or School Microsoft 365 / Power Platform account.
3. Look at the **top-right header bar** and locate the **Environment Picker** (next to the gear icon).
4. Confirm you are in your designated **Developer** or **Sandbox** environment (e.g., *"Dev Sandbox"* or *"[Your Name]'s Environment"*).
   > [!IMPORTANT]
   > Do **NOT** use the `Default` environment. The Default environment restricts cloud flow execution and solution packaging.

#### 1.2 Verify Your Solution in Power Apps
1. In another browser tab, open: [`https://make.powerapps.com/`](https://make.powerapps.com/).
2. Ensure the same sandbox environment is selected in the top-right header.
3. In the left navigation pane, click on **Solutions** (if hidden, click **... More** -> **Solutions**).
4. Confirm your course solution `Copilot_Studio_HandsOn_L1` exists (or click **+ New solution** to create it if starting fresh).

---

### Phase 2: Create and Provision the IT Service Desk Agent

We start by provisioning the dedicated conversational AI agent inside Microsoft Copilot Studio.

#### 2.1 Launch Agent Creation in Copilot Studio
1. In your Copilot Studio browser tab, click on **Agents** (or **Copilots**) in the left navigation menu.
2. In the upper toolbar, click the purple button: **+ New agent** (or **+ Create**).

3. When the creation wizard appears asking *"What would you like your agent to do?"*:
   * Look in the **bottom-right corner** of that screen and click:
     👉 **Skip to configure** (or **Configure manually**).
     *(This gives you full manual control over the agent's identity and nodes without unexpected AI generation).*

#### 2.2 Configure Agent Identity & System Persona
1. In the **Name** field, enter the exact title:
   ```text
   IT Service Desk Copilot
   ```
2. In the **Description** field, enter:
   ```text
   An automated enterprise IT incident intake and support assistant that logs priority tickets, assigns SLAs, and triggers email confirmations via Power Automate.
   ```
3. In the **Instructions** (System Prompt) field, copy and paste the following IT helpdesk persona:
   ```text
   You are the Contoso IT Service Desk Assistant.
   Your job is to assist employees with technical hardware, software, VPN, and network incidents.
   Capture the user's issue description, urgency level (High, Medium, Low), and corporate email address politely and accurately.
   Never promise immediate physical hardware replacement without technician triage.
   Always maintain a patient, reassuring, and technically accurate tone.
   ```
4. In the **Primary Language** dropdown, ensure **English (US)** is selected.
5. In the **Icon / Avatar** section, select a technical computer or wrench icon.
6. Click the purple **Create** button in the bottom-right corner.
7. Wait 15–30 seconds while the Power Platform provisions your agent runtime.
8. Once provisioning completes, you will land directly on the **Agent Overview** dashboard.
9. **Your IT Service Desk Agent is now officially created and ready!**

---

### Phase 3: Customize the Greeting System Topic for IT Support

Let's configure the agent's greeting so employees encountering technical issues receive an immediate, professional triage welcome.

1. On the top navigation bar, click on **Topics**.
2. Click on the **System** sub-tab.
3. Click on the **Greeting** topic to open the authoring canvas.
4. Locate the **Message** card connected below *Conversation Start*.
5. Click inside the text box and replace the default text with:
   ```text
   👋 Hello! Welcome to the Contoso IT Service Desk.
   I can help you report technical issues, log priority incident tickets, check system status, and reset passwords.
   ```
6. Below the Message card, click the **+ (Insert node)** icon -> select **Ask a question**:
   * Text: `How can our IT team assist you today?`
   * Identify: `Multiple choice options`
   * Add 3 options:
     * `Report IT Issue / Broken Hardware`
     * `Password Reset Self-Service`
     * `Software Request`
7. For the first option (`Report IT Issue / Broken Hardware`), click **+** -> **Topic management** -> **Go to another topic** (we will connect it to our custom ticketing topic in Phase 5).
8. Click **Save** in the top-right toolbar.

---

### Phase 4: Build the IT Ticketing Cloud Flow in Power Automate

Now we build the backend cloud flow that generates dynamic ticket IDs, calculates resolution SLAs, and dispatches email confirmations.

#### 4.1 Create the Flow Inside Your Solution
1. Open [`https://make.powerautomate.com/`](https://make.powerautomate.com/).
2. In the left navigation, click **Solutions** -> open `Copilot_Studio_HandsOn_L1`.
3. Click **+ New** -> **Automation** -> **Cloud flow** -> **Instant**.
4. Configure parameters:
   * **Flow name:** `Create_IT_Support_Ticket_Flow`
   * **Trigger:** Select **When Microsoft Copilot Studio calls a flow** (or **When Power Virtual Agents calls a flow**).
   * Click **Create**.

#### 4.2 Define 3 Text Inputs on Trigger
1. Click on the trigger card.
2. In the left panel, add 3 text inputs by clicking **+ Add an input** -> **Text**:
   * Input 1: `TicketSubject`
   * Input 2: `UrgencyLevel`
   * Input 3: `RequesterEmail`

#### 4.3 Generate a Unique Dynamic Ticket Number
1. Below the trigger card, click the **+ (Insert action)** button.
2. The action selection drawer opens on the left:

3. Search for `Initialize variable` -> select **Initialize variable**.
4. In the action properties panel:
   * **Name:** `varTicketID`
   * **Type:** Select `String`.
   * **Value:** Click field -> select the **Expression (fx)** tab -> enter:
     ```text
     concat('INC-', utcNow('yyMMdd-HHmmss'))
     ```
     Click **Add**. *(Generates codes like `INC-260902-143510`).*

#### 4.4 Calculate SLA Based on Urgency Level
1. Below the first variable card, click **+** -> select **Initialize variable**.
2. In the panel:
   * **Name:** `varResolutionSLA`
   * **Type:** Select `String`.
   * **Value:** Click the field -> select **Expression (fx)** -> enter:
     ```text
     if(equals(triggerBody()?['text_1'], 'High'), '4 Hours', if(equals(triggerBody()?['text_1'], 'Medium'), '24 Hours', '48 Hours'))
     ```
     Click **Add**.

#### 4.5 Send Confirmation Email via Office 365 Outlook
1. Below the SLA variable, click **+** -> select **Send an email (V2)** (Office 365 Outlook).
2. Configure the email fields:
   * **To:** Click field -> select dynamic content `RequesterEmail`.
   * **Subject:** `IT Incident Registered: @{variables('varTicketID')}`
   * **Body:**
     ```html
     <h3>IT Incident Registered Successfully</h3>
     <p>Dear Colleague,</p>
     <p>Your technical service request has been registered in the Contoso Helpdesk queue:</p>
     <ul>
       <li><strong>Ticket ID:</strong> @{variables('varTicketID')}</li>
       <li><strong>Subject:</strong> @{triggerBody()?['text']}</li>
       <li><strong>Urgency:</strong> @{triggerBody()?['text_1']}</li>
       <li><strong>Target SLA:</strong> @{variables('varResolutionSLA')}</li>
     </ul>
     <p>A desktop support technician will reach out within your SLA window.</p>
     ```

#### 4.6 Action Governance & Data Protection (Masking Incident Details)
In corporate enterprise environments, incident descriptions can contain sensitive employee data. Configure the action properties to enforce secure execution:
1. Click on the action card (e.g. *Send an email*).
2. Open the **Settings** tab in the properties drawer.
3. Configure the **Action timeout** (e.g., `PT15M`) and **Retry policy** (`Default`).
4. Toggle **Secure inputs** and **Secure outputs** to **On** to mask sensitive employee incident details from execution run history logs.

#### 4.7 Configure Return Outputs & Save
1. Click on the final step: **Return value(s) to Power Virtual Agents**.
2. Click **+ Add an output** -> select **Text**:
   * Name: `AssignedTicketID`
   * Value: Select dynamic content `varTicketID`.
3. Click **+ Add an output** -> select **Text**:
   * Name: `ResolutionTargetHours`
   * Value: Select dynamic content `varResolutionSLA`.
4. Click **Save** in the top-right toolbar. Verify 0 errors in Flow Checker.

---

### Phase 5: Build the "Log IT Incident" Topic in Copilot Studio

Switch back to your agent **IT Service Desk Copilot** in Copilot Studio.

#### 5.1 Create the Topic & Add Trigger Phrases
1. In your agent, click on the **Topics** tab on the top navigation bar.
2. Select the **Custom** sub-tab.
3. Click **+ Add a topic** -> **From blank**.
4. Rename the topic from *Untitled* to:
   ```text
   Log IT Incident
   ```
5. In the **Trigger Phrases** panel on the right, add 5 phrases:
   * `Create an IT ticket`
   * `Report a broken computer`
   * `My VPN is down`
   * `Log a support ticket`
   * `Need hardware assistance`

#### 5.2 Add Sequential Question Nodes
1. **Question 1 (Issue Description):**
   * Click **+** below the trigger -> select **Ask a question**.
   * Text: `Please provide a brief description of your technical issue:`
   * Identify: `User's entire response`
   * Save response as: `varSubject`
2. **Question 2 (Urgency Level):**
   * Click **+** -> select **Ask a question**.
   * Text: `What is the urgency level of this incident?`
   * Identify: `Multiple choice options`
   * Add 3 options: `High`, `Medium`, `Low`
   * Save response as: `varUrgency`
3. **Question 3 (Requester Email):**
   * Click **+** -> select **Ask a question**.
   * Text: `Please confirm your corporate email address for ticket updates:`
   * Identify: Select **Email** (System Entity)
   * Save response as: `varEmail`

---

### Phase 6: Connect the Flow via "Call an action" & Display Output

1. Below the email question card, click **+ (Insert node)** -> select **Call an action**.
2. In the right-side panel, select: **Create_IT_Support_Ticket_Flow**.
3. Map the 3 inputs:
   * `TicketSubject` $\leftarrow$ Select `varSubject`.
   * `UrgencyLevel` $\leftarrow$ Select `varUrgency`.
   * `RequesterEmail` $\leftarrow$ Select `varEmail`.
4. The outputs will automatically map to `varTicketOutput` and `varSLAOutput`.

5. Below the action card, click **+** -> select **Send a message**:
   ```text
   🎉 Incident Ticket Successfully Logged!
   
   • Ticket ID: {varTicketOutput}
   • Resolution SLA: {varSLAOutput}
   • Notification: A confirmation receipt has been emailed to {varEmail}.
   
   An IT technician has been notified and will assist you shortly.
   ```
6. Below the message, click **+** -> **Topic management** -> **End of conversation**.
7. Click **Save** in the top-right toolbar. Verify 0 errors in Topic Checker.

---

### Phase 7: Test the End-to-End Workflow

1. Open the **Test** pane (bottom-left) and toggle **Track between topics** to **ON**.
2. Click the circular **Reset** button to start a clean session.
3. In the chat box, type:
   ```text
   I need to log an IT ticket for my broken monitor
   ```
4. Follow the interactive prompts:
   * Description: `Dell 27-inch external monitor will not power on after power surge`
   * Urgency: Click `High`
   * Email: Enter your real testing email address.
5. Watch the test pane:
   * The copilot displays a brief thinking animation while the cloud flow runs.
   * The copilot prints the response:
     *"🎉 Incident Ticket Successfully Logged! • Ticket ID: INC-260902-... • Resolution SLA: 4 Hours..."*
6. Open your Outlook mailbox:
   * Confirm that an email arrived with subject `IT Incident Registered: INC-...` containing the full formatted table!
7. Switch to Power Automate -> click **Run history** -> verify the run status shows **Succeeded**.

---

### Phase 8: Publish to the Web Demo Channel for Your Portfolio

1. In Copilot Studio, click the purple **Publish** button on the top navigation bar.
2. Confirm the publishing prompt and wait for the green success banner.
3. In the left navigation menu, click **Channels**.
4. Click on **Demo website**.
5. Customize the demo title: `Contoso IT Incident Support Desk`.
6. Click **Save**.
7. Copy the generated link and open it in a new browser tab to test your live, public IT copilot!

---

### Phase 9: First-Time User Troubleshooting

| Issue | Cause | Fix |
| :--- | :--- | :--- |
| **Flow does not appear in "Call an action" list** | Flow was created outside the Solution or trigger card is not the PVA/Copilot trigger. | Ensure flow is inside `Copilot_Studio_HandsOn_L1` solution and uses `When Copilot Studio calls a flow`. |
| **Flow action shows error: "Failed to execute"** | Outlook connection is unauthenticated or user email was invalid. | Open Power Automate -> click on the failed run -> check which card shows a red X. Re-authenticate your Outlook connection. |
| **Flow output variables are blank in the message** | The Return action was not mapped to variables in Power Automate. | Open the flow -> verify the `Return value(s)` card has values assigned to `AssignedTicketID` and `ResolutionTargetHours`. |

---

### Phase 10: Portfolio Showcase Deliverable Checklist

Capture these 4 proof-of-work artifacts:
* [ ] **Screenshot 1: Power Automate Flow Designer** showing the complete 4-step workflow.
* [ ] **Screenshot 2: Copilot Studio Canvas** showing the **Call an action** card with all input/output mappings.
* [ ] **Screenshot 3: The Interactive Test Canvas** showing the completed conversation with the generated Ticket ID and SLA.
* [ ] **Screenshot 4: The Outlook Confirmation Email** showing the arrival of the automated notification email.
