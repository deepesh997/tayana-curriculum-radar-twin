# Implementation Plan: Microsoft Copilot Studio Hands-On Course
## Topic 5: Leave Request & HR Assistant with Adaptive Cards (First-Time User Guide)

This step-by-step guide is designed for **first-time users** learning how to build an enterprise **HR Leave Request Assistant** in Microsoft Copilot Studio. It details everything from **creating and provisioning the Copilot agent from scratch**, customizing its HR persona and greeting, building rich visual **Adaptive Cards**, and connecting to a live **Microsoft Teams Approval Workflow** via Power Automate.

---

### Phase 1: Environment & Solution Preparation

To ensure seamless communication between your Copilot Studio agent, Adaptive Cards, and Power Automate approvals, all components must reside in the same **Power Platform Solution**.

#### 1.1 Sign In & Verify Your Environment
1. Open your web browser and navigate to: [`https://copilotstudio.microsoft.com/`](https://copilotstudio.microsoft.com/).
2. Sign in with your Work or School Microsoft 365 account.
3. Check the **Environment Picker** in the top-right header (next to the gear icon):
   * Confirm you are in your designated **Developer** or **Sandbox** environment (e.g., *"Dev Sandbox"* or *"[Your Name]'s Environment"*).
   > [!IMPORTANT]
   > Do **NOT** use the `Default` environment. The Default environment restricts cloud flow execution and solution packaging.

#### 1.2 Verify Your Solution in Power Apps
1. In another browser tab, open: [`https://make.powerapps.com/`](https://make.powerapps.com/).
2. Confirm the same sandbox environment is selected.
3. In the left navigation pane, click **Solutions** -> confirm your course solution `Copilot_Studio_HandsOn_L1` exists (or click **+ New solution** to create it).

---

### Phase 2: Create and Provision the HR Leave Request Agent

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
   HR Leave Request & Approvals Copilot
   ```
2. In the **Description** field, enter:
   ```text
   An automated HR digital concierge that captures employee time-off requests, renders interactive Adaptive Cards, and orchestrates live manager approvals in Microsoft Teams.
   ```
3. In the **Instructions** (System Prompt) field, copy and paste the following HR persona:
   ```text
   You are the Contoso HR Time-Off Assistant.
   Your role is to help employees submit vacation, sick, and personal leave requests.
   Gather the leave type, start date, end date, and manager email politely.
   Ensure dates are verified before submitting. Never approve requests yourself—always route to managerial approval.
   Always maintain an encouraging, helpful, and organized workplace tone.
   ```
4. In the **Primary Language** dropdown, ensure **English (US)** is selected.
5. In the **Icon / Avatar** section, select a vacation calendar or palm tree icon.
6. Click the purple **Create** button in the bottom-right corner.
7. Wait 15–30 seconds while the Power Platform provisions your agent runtime.
8. Once provisioning completes, you will land directly on the **Agent Overview** dashboard.
9. **Your HR Assistant Agent is now officially created and ready!**

---

### Phase 3: Customize the Greeting System Topic for HR Services

Let's configure the agent's greeting so employees receive an HR-focused welcome with quick-reply buttons.

1. On the top navigation bar, click on **Topics**.
2. Click on the **System** sub-tab.
3. Click on the **Greeting** topic to open the authoring canvas.
4. Locate the **Message** card connected below *Conversation Start*.
5. Click inside the text box and replace the default text with:
   ```text
   👋 Hello! Welcome to Contoso People & Culture Services.
   I can assist you with booking paid time off, viewing company leave policies, and submitting time-off requests for manager approval.
   ```
6. Below the Message card, click the **+ (Insert node)** icon -> select **Ask a question**:
   * Text: `How can I help you with your time-off today?`
   * Identify: `Multiple choice options`
   * Add 3 options:
     * `🌴 Submit Leave Request`
     * `📋 View Leave Balance`
     * `📖 Company Holiday Calendar`
7. For the first option (`🌴 Submit Leave Request`), click **+** -> **Topic management** -> **Go to another topic** (we will connect it to our custom leave topic in Phase 5).
8. Click **Save** in the top-right toolbar.

---

### Phase 4: Build the Leave Approval Flow in Power Automate

Now we build the backend cloud flow that posts actionable approval cards into Microsoft Teams.

#### 4.1 Create the Flow Inside Your Solution
1. Open [`https://make.powerautomate.com/`](https://make.powerautomate.com/).
2. In the left navigation, click **Solutions** -> open `Copilot_Studio_HandsOn_L1`.
3. Click **+ New** -> **Automation** -> **Cloud flow** -> **Instant**.
4. Configure parameters:
   * **Flow name:** `HR_Leave_Approval_Flow`
   * **Trigger:** Select **When Microsoft Copilot Studio calls a flow** (or **When Power Virtual Agents calls a flow**).
   * Click **Create**.

#### 4.2 Define 5 Text Inputs on Trigger
1. Click on the trigger card.
2. In the left panel, add 5 text inputs by clicking **+ Add an input** -> **Text**:
   * Input 1: `EmployeeEmail`
   * Input 2: `ManagerEmail`
   * Input 3: `LeaveType`
   * Input 4: `StartDate`
   * Input 5: `EndDate`

#### 4.3 Add the "Start and wait for an approval" Action
1. Below the trigger card, click the **+ (Insert action)** button.
2. The action selection drawer opens on the left:

3. Search for `Approvals` -> select connector **Approvals**.
4. In the actions list, select: **Start and wait for an approval**.
   * *(Note: If this is the first time using Approvals in this sandbox, Power Automate may take 1 minute to initialize the Approvals database).*
5. Configure the Approval properties:
   * **Approval type:** Select **Approve/Reject - First to respond**.
   * **Title:** In the text box, enter:
     `Leave Request: ` -> insert dynamic content `EmployeeEmail` -> type ` - ` -> insert `LeaveType`.
   * **Assigned to:** Click field -> select dynamic content `ManagerEmail` (for testing, you will pass your own email address so the approval card comes to you).
   * **Details:** Paste the following formatted summary:
     ```text
     A new employee time-off request requires your managerial review:
     
     • Employee: @{triggerBody()?['text']}
     • Leave Category: @{triggerBody()?['text_2']}
     • Vacation Period: @{triggerBody()?['text_3']} to @{triggerBody()?['text_4']}
     
     Please select Approve or Reject below.
     ```

#### 4.4 Flow Action Governance: Timeouts, Retries & Data Privacy
To handle pending approvals that may span multiple days while protecting sensitive employee health/vacation data:
1. Click on the action card on the flow canvas.
2. Open the **Settings** tab in the properties drawer.
3. Configure the **Action timeout** (e.g., `P30D` for up to 30 days) and verify the **Retry policy** (`Default`).
4. Toggle **Secure inputs** and **Secure outputs** to **On** if vacation reasons or personal medical leave details should be masked in flow execution audit logs.

#### 4.5 Configure Flow Outputs & Save
1. Click on the final step: **Return value(s) to Power Virtual Agents**.
2. Click **+ Add an output** -> select **Text**:
   * Name: `ApprovalOutcome`
   * Value: Select dynamic content **Outcome** (from the *Start and wait for an approval* action).
3. Click **+ Add an output** -> select **Text**:
   * Name: `ApproverComments`
   * Value: Select dynamic content **Responses Comments**.
4. Click **Save** in the top-right toolbar. Verify 0 errors in Flow Checker.

---

### Phase 5: Build the "Submit Leave Request" Topic in Copilot Studio

Switch back to your agent **HR Leave Request & Approvals Copilot** in Copilot Studio.

#### 5.1 Create the Topic & Add Trigger Phrases
1. In your agent, click on the **Topics** tab on the top navigation bar.
2. Select the **Custom** sub-tab.
3. Click **+ Add a topic** -> **From blank**.
4. Rename the topic from *Untitled* to:
   ```text
   Submit Leave Request
   ```
5. In the **Trigger Phrases** panel on the right, add 5 phrases:
   * `I want to take leave`
   * `Request vacation time`
   * `Book paid time off`
   * `Apply for sick leave`
   * `Submit a leave request`

#### 5.2 Gather Booking Parameters with System Entities
1. **Question 1 (Leave Type):**
   * Click **+** below the trigger -> select **Ask a question**.
   * Text: `What type of leave would you like to request?`
   * Identify: `Multiple choice options`
   * Add options: `Annual Vacation`, `Sick Leave`, `Personal Leave`
   * Save response as: `varLeaveType`
2. **Question 2 (Start Date):**
   * Click **+** -> select **Ask a question**.
   * Text: `What is the first day of your leave? (e.g., October 12, 2026 or Next Monday)`
   * Identify: Select **Date and time** (System Entity)
   * Save response as: `varStartDate`
3. **Question 3 (End Date):**
   * Click **+** -> select **Ask a question**.
   * Text: `What is the last day of your leave?`
   * Identify: Select **Date and time** (System Entity)
   * Save response as: `varEndDate`
4. **Question 4 (Manager Email):**
   * Click **+** -> select **Ask a question**.
   * Text: `Please enter your reporting manager's corporate email address:`
   * Identify: Select **Email** (System Entity)
   * Save response as: `varManagerEmail`

#### 5.3 Validate Dates with Power Fx Condition
1. Click **+** below the manager email question -> select **Branching** -> select **Add a condition**.
2. Condition rule:
   * Select variable `varEndDate` -> `is less than` -> Variable: `varStartDate`
3. **Under the Error Branch (`varEndDate < varStartDate`):**
   * Click **+** -> **Send a message**:
     `⚠️ Invalid Dates: Your leave end date cannot occur earlier than your start date. Please restart your booking.`
   * Click **+** -> **Topic management** -> **End current topic**.
4. **Under the Valid Branch (All other conditions):**
   * Proceed to Phase 6.

---

### Phase 6: Author the Interactive Adaptive Card

An **Adaptive Card** transforms raw text into a modern, card-based interface with styled fonts, accent containers, and fact tables.

#### 6.1 Add an Adaptive Card Node
1. Under the valid branch, click **+** -> select **Send a message**.
2. In the message card's top toolbar, click **+ Add** (or the card icon) -> select **Adaptive Card**.
3. A placeholder card labeled *"Adaptive Card"* appears inside your message node.
4. Click directly on the Adaptive Card container.
5. In the card properties panel on the right, click: **Edit JSON**.

#### 6.2 Insert the Dynamic JSON Schema
1. In the JSON editor window, delete any existing placeholder code.
2. Paste the following complete Adaptive Card JSON (also available in [`sample_data/leave_request_card.json`](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Copilot_Studio_Hands_on%20Level%201/sample_data/leave_request_card.json)):
   ```json
   {
     "$schema": "http://adaptivecards.io/schemas/adaptive-card.json",
     "type": "AdaptiveCard",
     "version": "1.5",
     "body": [
       {
         "type": "Container",
         "style": "emphasis",
         "items": [
           {
             "type": "TextBlock",
             "text": "🌴 Leave Request Summary",
             "weight": "Bolder",
             "size": "Medium",
             "color": "Accent"
           }
         ]
       },
       {
         "type": "FactSet",
         "facts": [
           { "title": "Leave Category:", "value": "${Topic.varLeaveType}" },
           { "title": "Start Date:", "value": "${Topic.varStartDate}" },
           { "title": "End Date:", "value": "${Topic.varEndDate}" },
           { "title": "Reporting Manager:", "value": "${Topic.varManagerEmail}" }
         ]
       },
       {
         "type": "TextBlock",
         "text": "Please confirm the details above before submitting to your manager.",
         "isSubtle": true,
         "wrap": true
       }
     ]
   }
   ```
3. Click the purple **Save** button in the JSON editor window.
4. **Notice the preview:** Copilot Studio immediately renders a preview of the card with the styled accent header and tabular fact set!

---

### Phase 7: Connect the Teams Approval Flow & Handle Response

#### 7.1 Add Submission Confirmation Question
1. Below the Adaptive Card message, click **+** -> select **Ask a question**.
2. Text: `Would you like to submit this leave request to your manager now?`
3. Identify: `Multiple choice options`
4. Add 2 options: `Submit to Manager` and `Cancel Request`.

#### 7.2 Wire the Action Node
1. Under `Cancel Request`:
   * Click **+** -> **Send a message**: `Request canceled. Let me know if you need anything else!`
   * Click **+** -> **Topic management** -> **End current topic**.
2. Under `Submit to Manager`:
   * Click **+** -> select **Call an action**.
   * Choose your flow: **HR_Leave_Approval_Flow**.
   * Map the 5 inputs:
     * `EmployeeEmail` $\leftarrow$ Enter your test email.
     * `ManagerEmail` $\leftarrow$ Select `varManagerEmail`.
     * `LeaveType` $\leftarrow$ Select `varLeaveType`.
     * `StartDate` $\leftarrow$ Select `varStartDate`.
     * `EndDate` $\leftarrow$ Select `varEndDate`.
   * The outputs will map to `varOutcome` and `varComments`.

#### 7.3 Handle Approval vs. Rejection
1. Below the action card, click **+** -> select **Branching** -> **Add a condition**:
   * Condition: `varOutcome` is equal to `Approve`.
2. **If Approved:**
   * Click **+** -> **Send a message**:
     ```text
     🎉 Great news! Your manager has APPROVED your leave request.
     Manager Comments: {varComments}
     Your team calendar has been updated.
     ```
3. **Else (Rejected):**
   * Click **+** -> **Send a message**:
     ```text
     ❌ Your manager was unable to approve this leave request.
     Manager Reason: {varComments}
     Please speak directly with your supervisor for rescheduling.
     ```
4. Below both branches, click **+** -> **Topic management** -> **End of conversation**.
5. Click **Save** in the top-right toolbar. Verify 0 errors in Topic Checker.

---

### Phase 8: Test the End-to-End Approval in Teams

1. Open the **Test** pane (bottom-left) and toggle **Track between topics** to **ON**.
2. Click the circular **Reset** button to start a clean session.
3. In the chat box, type:
   ```text
   I want to book vacation time
   ```
4. Provide the test inputs:
   * Leave type: Click `Annual Vacation`
   * Start date: `November 10, 2026`
   * End date: `November 14, 2026`
   * Manager email: Enter your own email address (so the approval card routes to you).
5. **Inspect the Adaptive Card:** Verify that the card displays cleanly in the chat pane with all four fields formatted.
6. Click: `Submit to Manager`.
7. **Watch the flow execution:** The copilot enters a waiting state.
8. Open **Microsoft Teams** (or the Power Automate Approvals tab at `make.powerautomate.com` -> Approvals):
   * You will see a pending approval card with buttons **Approve** and **Reject**.
   * Click **Approve**.
   * In the comments box, type: `Approved! Enjoy your well-deserved vacation.`
   * Click **Confirm / Submit**.
9. Switch back to your Copilot Studio test canvas:
   * Observe the conversation instantly resumes and outputs:
     *"🎉 Great news! Your manager has APPROVED your leave request. Manager Comments: Approved! Enjoy your well-deserved vacation."*

---

### Phase 9: Publish to the Web Demo Channel for Your Portfolio

1. In Copilot Studio, click the purple **Publish** button on the top navigation bar.
2. Confirm the publishing prompt and wait for the green success banner.
3. In the left navigation menu, click **Channels**.
4. Click on **Demo website**.
5. Customize the demo title: `Contoso HR Time-Off Assistant`.
6. Click **Save**.
7. Copy the generated link and open it in a new browser tab to test your live, public HR copilot!

---

### Phase 10: First-Time User Troubleshooting

| Issue | Cause | Fix |
| :--- | :--- | :--- |
| **Adaptive Card JSON Editor shows error: "Invalid JSON"** | Missing bracket or quote in the JSON payload. | Copy the exact JSON snippet from Phase 6.2 (or `sample_data/leave_request_card.json`). Ensure no trailing commas exist. |
| **Variables appear as `${Topic.varName}` in the rendered card** | Variable was misspelled or not defined earlier in the topic. | Verify that variable names in the JSON (`varLeaveType`, `varStartDate`, etc.) exactly match the variable names on your Question cards. |
| **Approval card never arrives in Teams** | Manager email was entered incorrectly or Approvals app is uninstalled. | Verify that the email entered in the prompt is an authentic tenant user with an active Teams account. |

---

### Phase 11: Portfolio Showcase Deliverable Checklist

Capture these 4 proof-of-work artifacts:
* [ ] **Screenshot 1: Adaptive Card JSON Editor** showing the schema structure.
* [ ] **Screenshot 2: Interactive Test Canvas** displaying the rendered Adaptive Card with live data.
* [ ] **Screenshot 3: Microsoft Teams Approvals Card** showing the pending manager action in Teams.
* [ ] **Screenshot 4: Final Approval Confirmation** displaying the live manager comments printed into the conversation.
