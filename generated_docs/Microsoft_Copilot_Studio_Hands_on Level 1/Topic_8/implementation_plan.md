# Implementation Plan: Microsoft Copilot Studio Hands-On Course
## Topic 8: Employee Onboarding & Task Assistant (First-Time User Guide)

This step-by-step guide is designed for **first-time users** learning how to build an enterprise **Employee Onboarding & Task Assistant** in Microsoft Copilot Studio. It details everything from **creating and provisioning the Copilot agent from scratch**, customizing its onboarding persona and greeting, authoring modular sub-topics, using **Topic Redirection** (`Go to another topic`), and automating first-week milestone task provisioning via **Power Automate**.

---

### Phase 1: Environment & Solution Preparation

To ensure seamless communication between your Copilot Studio agent and your task provisioning cloud flow, both components must reside in the same **Power Platform Solution**.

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

### Phase 2: Create and Provision the Employee Onboarding Agent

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
   Employee Onboarding & Task Assistant
   ```
2. In the **Description** field, enter:
   ```text
   A personalized workplace onboarding guide that welcomes new hires, introduces corporate culture, routes departmental tracks, and provisions week-1 milestone tasks.
   ```
3. In the **Instructions** (System Prompt) field, copy and paste the following onboarding persona:
   ```text
   You are the Contoso New Hire Onboarding Guide.
   Your role is to welcome new employees, capture their department (Engineering, Sales, Operations), guide them through their day-1 checklist, and assign their onboarding milestones.
   Always be encouraging, warm, structured, and informative.
   Never provide inaccurate IT setup commands or misstate HR policy requirements.
   ```
4. In the **Primary Language** dropdown, ensure **English (US)** is selected.
5. In the **Icon / Avatar** section, select a rocket or welcome badge icon.
6. Click the purple **Create** button in the bottom-right corner.
7. Wait 15–30 seconds while the Power Platform provisions your agent runtime.
8. Once provisioning completes, you will land directly on the **Agent Overview** dashboard.
9. **Your Onboarding Assistant Agent is now officially created and ready!**

---

### Phase 3: Customize the Greeting System Topic for New Hires

Let's configure the agent's greeting so new employees receive an exciting first-day welcome with quick-reply buttons.

1. On the top navigation bar, click on **Topics**.
2. Click on the **System** sub-tab.
3. Click on the **Greeting** topic to open the authoring canvas.
4. Locate the **Message** card connected below *Conversation Start*.
5. Click inside the text box and replace the default text with:
   ```text
   👋 Welcome to the Contoso Family!
   I am your virtual Onboarding Concierge. I will guide you through your first-week milestones, help you configure your workstation, and connect you with your onboarding buddy.
   ```
6. Below the Message card, click the **+ (Insert node)** icon -> select **Ask a question**:
   * Text: `Are you ready to begin your day-1 onboarding setup?`
   * Identify: `Multiple choice options`
   * Add 3 options:
     * `🚀 Start My Onboarding Checklist`
     * `💻 IT Setup & Software Guide`
     * `🏢 Office Map & Badging`
7. For the first option (`🚀 Start My Onboarding Checklist`), click **+** -> **Topic management** -> **Go to another topic** (we will connect it to our primary onboarding topic in Phase 6).
8. Click **Save** in the top-right toolbar.

---

### Phase 4: Build the Task Provisioning Flow in Power Automate

Now we build the backend cloud flow that emails new hires their departmental task checklists and assigns an onboarding buddy.

#### 4.1 Create the Flow Inside Your Solution
1. Open [`https://make.powerautomate.com/`](https://make.powerautomate.com/).
2. In the left navigation, click **Solutions** -> open `Copilot_Studio_HandsOn_L1`.
3. Click **+ New** -> **Automation** -> **Cloud flow** -> **Instant**.
4. Configure parameters:
   * **Flow name:** `Provision_Onboarding_Tasks_Flow`
   * **Trigger:** Select **When Microsoft Copilot Studio calls a flow** (or **When Power Virtual Agents calls a flow**).
   * Click **Create**.

#### 4.2 Define 3 Text Inputs on Trigger
1. Click on the trigger card.
2. In the left configuration panel, add 3 text inputs:
   * Input 1 (Text): `NewHireName`
   * Input 2 (Text): `NewHireEmail`
   * Input 3 (Text): `Department`

#### 4.3 Add Outlook Email Notification Action
1. Below the trigger card, click the **+ (Insert action)** button.
2. Search for `Send an email (V2)` -> select **Office 365 Outlook** -> **Send an email (V2)**.
3. Configure the email fields:
   * **To:** Select dynamic content `NewHireEmail`.
   * **Subject:** `Welcome to Contoso! Your @{triggerBody()?['text_2']} Onboarding Checklist`
   * **Body:**
     ```html
     <h2>Welcome to the Contoso Family, @{triggerBody()?['text']}!</h2>
     <p>Your onboarding milestones for the <strong>@{triggerBody()?['text_2']}</strong> department have been provisioned:</p>
     <ol>
       <li>Complete Corporate Security & Compliance Module (Due Day 2)</li>
       <li>Configure MFA Authenticator App & Corporate VPN (Due Day 1)</li>
       <li>Schedule Coffee Chat with Onboarding Buddy: Sarah Chen (Engineering Lead)</li>
       <li>Review your department's internal SOPs and architecture roadmap</li>
     </ol>
     <p>We look forward to building great things together!</p>
     ```

#### 4.4 Configure Return Outputs & Save
1. Click on the final step: **Return value(s) to Power Virtual Agents**.
2. Add output (Number): `TasksCreatedCount` $\leftarrow$ enter `4`.
3. Add output (Text): `BuddyContact` $\leftarrow$ enter `Sarah Chen (sarah.chen@contoso.com)`.
4. Click **Save** in the top-right toolbar. Verify 0 errors in Flow Checker.

---

### Phase 5: Build the Specialized Sub-Topics in Copilot Studio

In modular conversational architecture, we build the destination sub-topics **first**, so the parent topic can redirect to them.

#### 5.1 Build the "Onboarding_Engineering_Track" Sub-Topic
1. Switch to your Copilot Studio tab: [`https://copilotstudio.microsoft.com/`](https://copilotstudio.microsoft.com/).
2. Open your agent -> click on the **Topics** tab on the top navigation bar.
3. Select the **Custom** sub-tab.
4. Click **+ Add a topic** -> **From blank**.
5. Rename the topic from *Untitled* to:
   ```text
   Onboarding_Engineering_Track
   ```
6. *(Note: Since this sub-topic is triggered via redirection, trigger phrases are optional).*
7. On the canvas, click **+** below the trigger -> select **Send a message**:
   ```text
   💻 Engineering Track Setup Guide:
   • Code Repositories: Request access to https://github.com/contoso-cloud
   • Dev Machine: Install Docker Desktop, VS Code, and Node.js LTS
   • Cloud Sandbox: Your Azure Dev subscription has been provisioned automatically.
   ```
8. Below the message, click **+** -> select **Call an action**:
   * Choose: `Provision_Onboarding_Tasks_Flow`.
   * Map `NewHireName` $\leftarrow$ `Global.NewHireName`
   * Map `NewHireEmail` $\leftarrow$ `Global.NewHireEmail`
   * Map `Department` $\leftarrow$ `"Engineering"`
   * Store outputs: `TasksCreatedCount` $\rightarrow$ `varCount`, `BuddyContact` $\rightarrow$ `varBuddy`.
9. Below the action, click **+** -> select **Send a message**:
   ```text
   🚀 Onboarding Initialized!
   • {varCount} milestone tasks have been assigned to your profile.
   • A confirmation email was sent to {Global.NewHireEmail}.
   • Your assigned Onboarding Buddy is: {varBuddy}.
   ```
10. Below the message, click **+** -> **Topic management** -> **End current topic**.
11. Click **Save** in the top-right toolbar.

#### 5.2 Build the "Onboarding_General_Track" Sub-Topic
1. In **Topics**, click **+ Add a topic** -> **From blank**.
2. Rename the topic to:
   ```text
   Onboarding_General_Track
   ```
3. On the canvas, click **+** below the trigger -> select **Send a message**:
   ```text
   🏢 General Corporate Onboarding:
   • Physical Badge: Pick up your keycard from Facilities Reception on Floor 1.
   • Benefits Enrollment: Complete your insurance elections within 30 days of joining.
   • Company All-Hands: Every Thursday at 10:00 AM local time.
   ```
4. Click **+** -> **Topic management** -> **End current topic**.
5. Click **Save** in the top-right toolbar.

---

### Phase 6: Build the Primary "New Hire Onboarding" Topic with Redirection

Now we build the parent topic that collects employee profile data and dynamically routes them to their specialized sub-topic.

#### 6.1 Create the Topic & Add Triggers
1. In **Topics**, click **+ Add a topic** -> **From blank**.
2. Rename the topic to:
   ```text
   New Hire Onboarding
   ```
3. In the **Trigger Phrases** panel on the right, add 5 phrases:
   * `Start new hire onboarding`
   * `I am a new employee`
   * `First day setup guide`
   * `Onboarding checklist`
   * `Welcome guide`

#### 6.2 Collect Global Variables (Name and Email)
1. Click **+** below the trigger -> select **Ask a question**:
   * Text: `Welcome to Contoso! What is your full name?`
   * Identify: `Person name` (System Entity)
   * Save response as: Click the variable pill -> rename to `NewHireName` -> under **Usage**, select **Global (can be used by any topic)**.
2. Below that, click **+** -> select **Ask a question**:
   * Text: `What is your corporate email address?`
   * Identify: `Email` (System Entity)
   * Save response as: Click the variable pill -> rename to `NewHireEmail` -> select **Global (can be used by any topic)**.
3. Below that, click **+** -> select **Ask a question**:
   * Text: `Which department are you joining?`
   * Identify: `Multiple choice options`
   * Add 3 options: `Engineering`, `Sales & Marketing`, `General Operations`
   * Save response as: `varSelectedDept`.

#### 6.3 Configure Topic Redirection Nodes
1. Click **+** below the department question -> select **Branching** -> select **Add a condition**.
2. **Branch 1 (Engineering):**
   * Condition: `varSelectedDept` is equal to `Engineering`.
   * Click **+** on this branch -> select **Topic management** -> select **Go to another topic**.
   * In the topic picker, choose: **Onboarding_Engineering_Track**.
3. **Branch 2 (All Other Departments):**
   * Under the Else branch, click **+** -> select **Topic management** -> select **Go to another topic**.
   * Choose: **Onboarding_General_Track**.
4. Click **Save** in the top-right toolbar. Verify 0 errors in Topic Checker.

---

### Phase 7: Test Modular Redirection and Task Execution

1. Open the **Test** pane (bottom-left) and toggle **Track between topics** to **ON**.
2. Click the circular **Reset** button to start a clean session.
3. In the chat box, type:
   ```text
   I am a new employee starting today
   ```
4. Follow the interactive prompts:
   * Name: `Samira Patel`
   * Email: Enter your real testing email address.
   * Department: Select `Engineering`.
5. **Watch the canvas animation:**
   * Notice that the canvas visually transitions from `New Hire Onboarding` to `Onboarding_Engineering_Track`!
   * The engineering software instructions appear.
   * The flow fires, returning 4 tasks and Sarah Chen as the buddy.
6. Open your Outlook mailbox:
   * Confirm that an email arrived with subject `Welcome to Contoso! Your Engineering Onboarding Checklist`.

---

### Phase 8: Publish to the Web Demo Channel for Your Portfolio

1. In Copilot Studio, click the purple **Publish** button on the top navigation bar.
2. Confirm the publishing prompt and wait for the green success banner.
3. In the left navigation menu, click **Channels**.
4. Click on **Demo website**.
5. Customize the demo title: `Contoso New Hire Onboarding Portal`.
6. Click **Save**.
7. Copy the generated link and open it in a new browser tab to test your live, public onboarding agent!

---

### Phase 9: First-Time User Troubleshooting

| Issue | Cause | Fix |
| :--- | :--- | :--- |
| **Sub-topic says variable is undefined** | Variables were not declared as "Global" in the parent topic. | Open `New Hire Onboarding`, click the variable pills for Name and Email, and set Usage to **Global**. |
| **"Go to another topic" does not show my sub-topic** | The sub-topic was created in a different agent or not saved. | Ensure both topics exist inside the same agent and click Save in the sub-topic before referencing it. |
| **Conversation stops after sub-topic completes** | Sub-topic reached an End node. | If you want the conversation to return to the parent topic, use "End current topic" rather than "End of conversation". |

---

### Phase 10: Portfolio Showcase Deliverable Checklist

Capture these 4 proof-of-work artifacts:
* [ ] **Screenshot 1: Topic Management List** showing the parent topic and the two modular sub-topics.
* [ ] **Screenshot 2: Authoring Canvas** displaying the condition branches leading into the **Go to another topic** redirection nodes.
* [ ] **Screenshot 3: Interactive Test Canvas** actively tracing from the parent topic to the child topic with green trace lines.
* [ ] **Screenshot 4: Onboarding Checklist Email** in Outlook detailing the 4 assigned milestones.
