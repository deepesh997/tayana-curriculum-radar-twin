# Implementation Plan: Microsoft Copilot Studio Hands-On Course
## Topic 1: Build Your First Employee Helpdesk Copilot (First-Time User Guide)

This step-by-step guide is designed for **first-time users** who have never built an AI agent in Microsoft Copilot Studio. It walks you through every click, menu item, button, and configuration setting to build, test, and publish your first working enterprise chatbot.

---

### Phase 1: First-Time Login & Environment Setup

#### 1.1 Sign in to Microsoft Copilot Studio
1. Open your web browser (Google Chrome or Microsoft Edge recommended).
2. Navigate to the official portal: [`https://copilotstudio.microsoft.com/`](https://copilotstudio.microsoft.com/).
3. Sign in using your **Work or School Microsoft 365 account** (or your Microsoft Power Apps Developer Plan account).
4. If this is your first time visiting the site, you may see a *"Welcome to Microsoft Copilot Studio"* onboarding screen. Click **Get Started** or **Continue**.

#### 1.2 Verify Your Environment (Crucial Step!)
> [!IMPORTANT]
> Always build your agents in a dedicated **Developer** or **Sandbox** environment, **NOT** the `Default` environment. The Default environment often has strict security policies that block publishing and external testing.

1. Look at the **top-right header bar** of the Copilot Studio portal.
2. Locate the **Environment Picker** (it displays an environment name next to a gear icon, e.g., *"Contoso (default)"*).
3. Click the Environment dropdown.
4. Select your designated **Developer** or **Sandbox** environment (e.g., *"Dev Sandbox"* or *"[Your Name]'s Environment"*).
5. The portal will refresh. Ensure the header now displays your chosen sandbox environment name.

---

### Phase 2: Create Your First Agent

#### 2.1 Launch the Agent Creation Wizard
1. On the left-hand navigation pane, click on **Agents** (in some portal versions, this may be labeled **Copilots**).
2. Click the large purple/blue button in the upper area: **+ New agent** (or **+ Create**).

3. You will see a screen asking: *"What would you like your agent to do?"* with an AI prompt bar.
   * **For First-Time Learners:** We want complete manual control of our design rather than letting AI auto-generate unexpected nodes.
   * Look at the bottom-right or top-right of the creation screen for the option: **Skip to configure** (or **Configure manually**).
   * Click **Skip to configure**.

#### 2.2 Configure Agent Identity
1. In the **Name** field, enter:
   ```text
   Employee Helpdesk Copilot
   ```
2. In the **Description** field, enter:
   ```text
   A central conversational assistant for HR policies, office operating hours, annual leave balances, and IT support.
   ```
3. In the **Instructions** (system prompt) field, enter:
   ```text
   You are the Contoso Employee Helpdesk Assistant. You speak in a polite, helpful, and professional tone.
   Your job is to assist employees with office hours, leave policies, and IT troubleshooting.
   If an employee asks a question you do not know, politely refer them to the HR and IT helpdesk emails.
   ```
4. In the **Primary Language** dropdown, ensure **English (US)** is selected.
5. In the **Icon / Avatar** section, you can optionally click the avatar icon and choose a friendly blue robot icon.
6. Click the purple **Create** button in the bottom-right corner.
7. Wait 15 to 30 seconds while the Microsoft Power Platform provisions your agent database in Microsoft Dataverse.
8. Once complete, you will land on the **Agent Overview** dashboard.

---

### Phase 3: Understand the Copilot Studio Interface

Take 2 minutes to familiarize yourself with the primary interface components:
* **Top Navigation Bar:**
  * **Overview:** Summary of your agent, descriptions, and active knowledge sources.
  * **Topics:** Where all conversational dialog flows and triggers live.
  * **Knowledge:** Where you connect PDFs, Word files, SharePoint sites, and websites.
  * **Actions:** Where you connect Power Automate flows and external APIs.
  * **Analytics:** Dashboard showing conversation volume, resolution rate, and CSAT scores.
  * **Channels:** Where you publish your agent to Teams, Slack, or Demo Websites.
  * **Settings (Gear Icon):** Generative AI controls, authentication, and security.
* **Left / Bottom Side: The Test Canvas:**
  * Click the **Test** button in the bottom-left corner to expand or collapse the interactive chat simulator.
  * At the top of the test pane is a toggle called **Track between topics**. Always turn this **ON** during development.
* **Top Right Toolbar:**
  * **Save:** Commits your changes.
  * **Topic Checker (Shield icon with checkmark):** Displays warnings or errors in your flow nodes.
  * **Publish:** Deploys a new version to active channels.

---

### Phase 4: Customize the Built-In "Greeting" System Topic

Every new agent starts with a default greeting. Let's make it professional and interactive.

#### 4.1 Open the Greeting Canvas
1. Click the **Topics** tab on the top navigation bar.
2. Under the tab title, you will see two sub-tabs: **Custom** and **System**.
3. Click the **System** sub-tab.
4. Find the topic named **Greeting** and click directly on its name.
5. You are now inside the **Visual Authoring Canvas**.

#### 4.2 Modify the Welcome Message
1. You will see a top card labeled **Conversation Start** (this is the trigger).
2. Connected below it by a vertical line is a card labeled **Message**.
3. Click inside the text box of the **Message** card.
4. Delete any existing default text.
5. Type or paste the following greeting:
   ```text
   👋 Hello! Welcome to the Contoso Employee Helpdesk.
   I am your virtual digital assistant for workplace questions.
   
   How can I help you today?
   ```

#### 4.3 Add an Interactive Question with Quick-Reply Buttons
1. Hover your mouse over the vertical connector line directly **below** the Message card.
2. You will see a circular plus icon: **+ (Insert node)**.
3. Click the **+** icon. A pop-up menu of node types will appear:
   * Select **Ask a question**.
4. A new **Question** card will be added to your canvas:
   * Inside the **Enter a question** text field, type:
     ```text
     Please choose an option below or type your question in the chat:
     ```
   * Locate the dropdown labeled **Identify**. Click it and select:
     **Multiple choice options**
   * Under **Options for user**, click **+ New option** and enter:
     `HR Policies & Leave`
   * Click **+ New option** again and enter:
     `Office Hours & Facilities`
   * Click **+ New option** a third time and enter:
     `IT Support & Password Reset`
5. **Notice what happens on the canvas:** Copilot Studio automatically splits into **three condition branches**, one for each button!
6. For each branch, we will configure responses in the following phases.
7. Click the **Save** button in the top-right toolbar.
8. Look at the top banner: verify that a green checkmark appears indicating *"Topic saved successfully"*.

---

### Phase 5: Build the "HR Policies & Leave" Custom Topic

Now let's create a custom topic that answers common HR inquiries with detailed branching logic.

#### 5.1 Create the Topic & Enter Trigger Phrases
1. Click the back arrow **← Topics** in the top-left corner to return to the Topics list.
2. Select the **Custom** sub-tab.
3. Click the **+ Add a topic** button in the upper toolbar -> select **From blank**.
4. In the top-left title box, click the default text *"Untitled"* and rename it to:
   ```text
   HR Policies & Leave
   ```
5. On the right-hand side, locate the **Trigger Phrases** panel.
   * *What are trigger phrases?* These are sample sentences that teach the AI what questions should trigger this topic.
6. Click in the **Enter a trigger phrase** box and add each of the following 6 phrases (press **Enter** or click **+** after each one):
   * `What are the office hours?`
   * `Tell me about company leave policies`
   * `How many vacation days do I get?`
   * `Can I work remotely?`
   * `Holiday calendar`
   * `HR policies`
7. Notice the trigger card on your canvas now shows: *"6 trigger phrases"*.

#### 5.2 Add the Sub-Category Question Node
1. Click the **+ (Insert node)** circle below the trigger card.
2. Select **Ask a question**.
3. In the question text, enter:
   ```text
   Which HR policy area would you like to review?
   ```
4. Set **Identify** to: **Multiple choice options**.
5. Add three options:
   * Option 1: `Operating Hours`
   * Option 2: `Annual Leave Policy`
   * Option 3: `Work From Home Policy`
6. Look at the bottom of the Question card under **Save user response as**.
   * It will show a variable name like `Var1`. Click on `Var1`.
   * In the variable properties flyout on the right, change the name to:
     `varSelectedHRTopic`
   * Leave Usage set to **Topic (can only be used in this topic)**.

#### 5.3 Build the Branch Responses
Copilot Studio created 3 vertical columns for each multiple choice option:

1. **In the `Operating Hours` Branch (Left column):**
   * Click the **+** icon below the condition card.
   * Select **Send a message**.
   * Enter the message:
     ```text
     🏢 Contoso Corporate Headquarters is open Monday through Friday from 8:30 AM to 5:30 PM local time. Core collaboration hours are 10:00 AM to 4:00 PM.
     ```
2. **In the `Annual Leave Policy` Branch (Middle column):**
   * Click the **+** icon below the condition card.
   * Select **Send a message**.
   * Enter the message:
     ```text
     🏖️ Full-time employees accrue 20 days of Paid Time Off (PTO) per calendar year, plus 10 statutory public holidays. Leave requests must be submitted at least 2 weeks in advance via the HR Portal.
     ```
3. **In the `Work From Home Policy` Branch (Right column):**
   * Click the **+** icon below the condition card.
   * Select **Send a message**.
   * Enter the message:
     ```text
     💻 Our hybrid workplace model allows up to 2 remote workdays per week with prior manager approval. Ensure your home workspace meets company security and ergonomic standards.
     ```

#### 5.4 Close the Topic with a Satisfaction Survey
1. Below all three branches, we want to ask if the user's question was resolved.
2. Below any of the message cards, click **+** -> select **Topic management** -> select **End of conversation**.
3. Click **Save** in the top-right toolbar.
4. Verify the **Topic Checker** icon has a green checkmark (0 errors).

---

### Phase 6: Build the "IT Support & Password Reset" Custom Topic

#### 6.1 Create the Topic
1. Click **← Topics** in the top-left corner.
2. Click **+ Add a topic** -> **From blank**.
3. Rename the topic to:
   ```text
   IT Support & Password Reset
   ```
4. In the **Trigger Phrases** panel on the right, add the following 6 phrases:
   * `I forgot my password`
   * `How to reset my password?`
   * `Computer is locked out`
   * `Need IT helpdesk assistance`
   * `Submit an IT ticket`
   * `Software installation request`

#### 6.2 Add Self-Service Password Instructions
1. Click **+** below the trigger card -> select **Send a message**.
2. Enter the following self-service instructions:
   ```text
   🔐 IT Support Self-Service:
   If your Windows account is locked or you need a password reset, you can unlock it immediately using our self-service portal:
   👉 https://passwordreset.contoso.com
   ```

#### 6.3 Add Follow-Up Resolution Check
1. Click **+** below the message card -> select **Ask a question**.
2. Question text:
   ```text
   Did the password self-service resolve your issue, or do you need to open a formal IT ticket?
   ```
3. Set **Identify** to: **Multiple choice options**.
4. Add two options:
   * `Issue Resolved`
   * `Open Support Ticket`
5. Under `Issue Resolved`:
   * Click **+** -> **Send a message**: `Great! Glad to help. Have a productive day!`
   * Click **+** -> **Topic management** -> **End current topic**.
6. Under `Open Support Ticket`:
   * Click **+** -> **Send a message**:
     ```text
     🎫 Please navigate to our Service Portal at https://helpdesk.contoso.com to log a priority ticket.
     For emergency P1 system outages, contact the IT Hotline at extension 4357 (HELP).
     ```
   * Click **+** -> **Topic management** -> **End current topic**.
7. Click **Save** in the top-right toolbar.

---

### Phase 7: Connect the Greeting Topic to Custom Topics

Now let's wire the buttons in our **Greeting** topic to automatically jump into our new custom topics!

1. Click **← Topics** -> select the **System** sub-tab -> click **Greeting**.
2. Scroll down to the three branches we created in Step 4.3:
   * Under the `HR Policies & Leave` branch:
     * Click **+** -> select **Topic management** -> select **Go to another topic**.
     * In the list of topics that appears, select: `HR Policies & Leave`.
   * Under the `Office Hours & Facilities` branch:
     * Click **+** -> select **Topic management** -> select **Go to another topic**.
     * Select: `HR Policies & Leave`.
   * Under the `IT Support & Password Reset` branch:
     * Click **+** -> select **Topic management** -> select **Go to another topic**.
     * Select: `IT Support & Password Reset`.
3. Click **Save** in the top-right toolbar.
4. Your topics are now completely interconnected!

---

### Phase 8: Test Your Copilot in Real Time

#### 8.1 Open the Test Simulator
1. Look at the bottom-left corner of the portal and click the **Test** panel button (if closed).
2. At the top of the test pane, verify the toggle **Track between topics** is **ON** (shows blue/green toggle).
   * *What does this do?* It highlights the authoring canvas with green lines as the conversation progresses so you can see exactly which node is executing!
3. Click the **Refresh / Reload** icon (circular arrow) at the top of the test pane to start a brand-new clean session.

#### 8.2 Perform Test Scenarios
1. **Test Scenario A: Greeting Button Navigation**
   * Type: `Hi` -> press Enter.
   * Verify the greeting message appears along with the three buttons.
   * Click the button: `HR Policies & Leave`.
   * Watch the canvas transition to the `HR Policies & Leave` topic.
   * Click: `Annual Leave Policy`.
   * Verify the 20 days PTO policy appears, followed by the satisfaction survey (*"Did that answer your question?"*).
   * Click **Yes**.
2. **Test Scenario B: Direct Natural Language Triggering**
   * Click the Refresh icon in the test pane.
   * Type: `I forgot my password and my screen is locked` -> press Enter.
   * Watch the canvas immediately jump to `IT Support & Password Reset`.
   * Verify the password reset link displays properly.
   * Click: `Open Support Ticket`.
   * Verify the helpdesk portal URL (`helpdesk.contoso.com`) and extension 4357 appear.
3. **Test Scenario C: Out-of-Scope Fallback Test**
   * Type: `Can an astronaut bring a penguin to Jupiter?`
   * Observe that since this matches 0 trigger phrases, the **Fallback** topic runs politely without crashing.

---

### Phase 9: Publish to the Web Demo Page Channel

#### 9.1 Publish the Agent Snapshot
1. On the top navigation bar, locate the purple button labeled **Publish**.
2. Click **Publish**.
3. A confirmation dialog will appear explaining that publishing makes your latest changes live to users.
4. Click the purple **Publish** button inside the dialog.
5. Wait 30 to 60 seconds while the platform builds your agent snapshot.
6. Look for the green notification banner: *"Your agent has been published successfully."*

#### 9.2 Configure the Demo Website
1. In the left navigation pane, click **Channels**.
2. Look for the card labeled **Demo website** and click on it.
3. In the settings drawer:
   * **Title:** `Contoso Employee Helpdesk Assistant`
   * **Welcome message:** `Try asking: "What are the office hours?" or "I forgot my password"`
4. Click **Save**.
5. Copy the generated URL under **Share your bot**.
6. Open a **New Incognito / Private Window** in your browser and paste the URL.
7. You will see a live, interactive web page with your branded copilot!
8. Type: `What are your office hours?` and verify the live copilot answers instantly.

---

### Phase 10: Troubleshooting Guide for First-Time Users

| Symptom / Issue | Likely Cause | Exact Fix |
| :--- | :--- | :--- |
| **Topic Checker shows red badge (1 error)** | A node was added without required text or an unconnected branch exists. | Click the red shield icon in the top toolbar. It will highlight the exact offending node. Delete or fill in the blank node and click **Save**. |
| **Test pane says *"No topic matched"*** | Trigger phrase is too dissimilar from the test sentence or NLU model is still updating. | Go to your topic, add the exact sentence you tested into the **Trigger Phrases** panel, click **Save**, and refresh the test pane. |
| **The bot does not show updated messages** | The changes were made in a topic, but **Save** was not clicked. | Check the top right toolbar. If the Save button has a blue dot or is active, click **Save** and click the **Reset** button in the test pane. |
| **Demo Website says *"Bot is unavailable"*** | The agent was edited but not **Published** after changes were made. | Return to Copilot Studio and click the **Publish** button. Wait for the green confirmation banner before refreshing the demo webpage. |

---

### Phase 11: Portfolio Showcase Deliverable Checklist

Take screenshots of these 4 milestones to feature in your professional portfolio:
* [ ] **Screenshot 1: The Topics Management List** showing both custom topics (`HR Policies & Leave`, `IT Support & Password Reset`) and customized system topics with status **On**.
* [ ] **Screenshot 2: The Visual Authoring Canvas** showing the condition branches and message nodes in `HR Policies & Leave`.
* [ ] **Screenshot 3: The Interactive Test Canvas** with **Track between topics** enabled, showing the green execution trace path.
* [ ] **Screenshot 4: The Live Published Demo Website** running inside a clean web browser window.
