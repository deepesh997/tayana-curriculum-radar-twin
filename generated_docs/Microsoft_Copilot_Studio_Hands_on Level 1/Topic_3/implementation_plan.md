# Implementation Plan: Microsoft Copilot Studio Hands-On Course
## Topic 3: Customer Support Conversation Bot (First-Time User Guide)

This step-by-step guide is designed for **first-time users** learning how to build a stateful, multi-turn **Customer Support Bot** in Microsoft Copilot Studio. It details everything from **creating and provisioning the Copilot agent from scratch**, defining **Custom Entities** with extensive synonyms, configuring variables and **Slot-Filling**, and executing graceful human agent escalation.

---

### Phase 1: Environment & Pre-Flight Setup

#### 1.1 Sign In & Verify Your Environment
1. Open your web browser (Edge or Chrome).
2. Navigate to: [`https://copilotstudio.microsoft.com/`](https://copilotstudio.microsoft.com/).
3. Sign in with your Work or School Microsoft 365 account.
4. **Check the Environment Picker** in the top-right header (next to the gear icon):
   * Confirm your environment is set to your designated **Developer** or **Sandbox** environment (e.g., *"Dev Sandbox"* or *"[Your Name]'s Environment"*).
   > [!IMPORTANT]
   > Do **NOT** use the `Default` environment. The Default environment restricts custom entities and session variable persistence.

---

### Phase 2: Create and Provision the Customer Support Agent

We start by provisioning the dedicated conversational AI agent inside Microsoft Copilot Studio.

#### 2.1 Launch Agent Creation in Copilot Studio
1. In the left navigation menu, click on **Agents** (or **Copilots**).
2. In the upper toolbar, click the purple button: **+ New agent** (or **+ Create**).

3. When the creation wizard appears asking *"What would you like your agent to do?"*:
   * Look in the **bottom-right corner** and click:
     👉 **Skip to configure** (or **Configure manually**).
     *(This gives you complete manual control over the agent's identity and nodes without automated AI interference).*

#### 2.2 Configure Agent Identity & System Persona
1. In the **Name** field, enter the exact title:
   ```text
   Customer Support Triage Bot
   ```
2. In the **Description** field, enter:
   ```text
   An automated customer care assistant that gathers contact details, categorizes support requests using custom entities, and routes tickets to appropriate support tiers.
   ```
3. In the **Instructions** (System Prompt) field, copy and paste the following customer care persona:
   ```text
   You are the Contoso Customer Care Assistant.
   Your role is to warmly greet customers, capture their name and verified email address, identify their support category (Billing, Technical Support, Account Access), and provide tier-1 troubleshooting.
   If a customer indicates their issue is unresolved, summarize their ticket details and transfer them to human agent escalation.
   Always maintain an empathetic, patient, and professional tone.
   ```
4. In the **Primary Language** dropdown, ensure **English (US)** is selected.
5. In the **Icon / Avatar** section, select a headset or customer service icon.
6. Click the purple **Create** button in the bottom-right corner.
7. Wait 15–30 seconds while the Power Platform provisions your agent runtime.
8. Once provisioning completes, you will land directly on the **Agent Overview** dashboard.
9. **Your Customer Support Agent is now officially created and ready!**

---

### Phase 3: Create the Custom Closed-List Entity

An **Entity** allows the AI to recognize and extract real-world concepts (like support categories) from natural conversational speech.

#### 3.1 Navigate to the Entities Tab
1. In the left-hand navigation pane, click on **Entities** (if hidden, click **... More** -> **Entities**).
2. You will see a list of pre-built **System Entities** (such as *Age, City, Date and time, Email, Number, Person name*).
3. In the top toolbar, click the purple button: **+ New entity**.
4. Select: **Closed list** (for a predefined dictionary of choices).

#### 3.2 Configure the Entity & Synonyms
1. In the entity properties panel on the right:
   * **Name:** Change to:
     ```text
     SupportCategoryEntity
     ```
   * **Description:** Enter `Categorizes customer support tickets into Billing, Technical Support, or Account Access.`
2. Under the **List items** section, add the 3 categories with their respective synonyms:

   * **Item 1: Billing**
     * Type `Billing` in the **Enter an item** box -> press **Enter**.
     * In the **Add a synonym** field for Billing, add each word (press Enter after each):
       * `invoice`
       * `payment`
       * `charge`
       * `bill`
       * `refund`
       * `receipt`
       * `credit card`

   * **Item 2: Technical Support**
     * Click **+ New item** -> type `Technical Support` -> press **Enter**.
     * Under its Synonyms, add:
       * `bug`
       * `error`
       * `crash`
       * `glitch`
       * `not working`
       * `slow`
       * `frozen`

   * **Item 3: Account Access**
     * Click **+ New item** -> type `Account Access` -> press **Enter**.
     * Under its Synonyms, add:
       * `login`
       * `password`
       * `sign in`
       * `locked`
       * `2fa`
       * `mfa`

3. Locate the checkbox labeled **Smart matching** at the bottom of the panel:
   * Ensure **Smart matching is CHECKED** (this allows the NLU engine to match slight typos like *"invouce"* or stem words like *"charging"*).
4. Click the purple **Save** button in the bottom-right corner.

---

### Phase 4: Create the Customer Support Intake Topic

#### 4.1 Topic Setup & Triggers
1. On the top navigation bar, click the **Topics** tab.
2. Select the **Custom** sub-tab.
3. Click **+ Add a topic** -> **From blank**.
4. Rename the topic from *Untitled* to:
   ```text
   Customer Support Intake
   ```
5. In the **Trigger Phrases** panel on the right, add these 6 trigger phrases:
   * `I need customer support`
   * `Help with my account`
   * `There is a problem with my invoice`
   * `The app is crashing`
   * `I cannot log into my account`
   * `Talk to customer service`

#### 4.2 Collect Customer Name (System Entity)
1. Click **+ (Insert node)** below the trigger -> select **Ask a question**:
   * Text: `Welcome to Contoso Customer Care! What is your full name?`
   * Identify: Select **Person name** (System Entity).
   * Save response as: Click variable pill -> rename to `varCustomerName` -> Usage: **Topic**.

#### 4.3 Collect Customer Email (Global Variable Scoping)
1. Below the name question, click **+** -> select **Ask a question**:
   * Text: `Thank you, {varCustomerName}. What is your registered email address?`
   * Identify: Select **Email** (System Entity).
   * Save response as: Click variable pill -> rename to `CustomerEmail` -> set Usage to: **Global (can be used by any topic)**.
   * Notice the pill displays as: `Global.CustomerEmail`.

#### 4.4 Collect Support Category using Your Custom Entity
1. Below the email question, click **+** -> select **Ask a question**:
   * Text: `What type of support do you require today?`
   * Identify: Scroll down to Custom entities -> select **SupportCategoryEntity**.
   * Save response as: `varSelectedCategory`.

---

### Phase 5: Author Branching Logic & Self-Service Guidance

1. Click **+** below the category question -> select **Branching** -> select **Add a condition**.
2. Configure the 3 branches:
   * **Branch 1:** `varSelectedCategory` is equal to `Billing`.
   * **Branch 2:** `varSelectedCategory` is equal to `Technical Support`.
   * **Branch 3:** `varSelectedCategory` is equal to `Account Access`.

3. **Content for Branch 1 (Billing):**
   * Under Billing, click **+** -> select **Send a message**:
     ```text
     💳 Billing Department:
     To review recent statements or request an invoice refund, please log into your Billing Portal at https://billing.contoso.com. Invoices are generated on the 1st of every month.
     ```

4. **Content for Branch 2 (Technical Support):**
   * Under Technical, click **+** -> select **Send a message**:
     ```text
     🛠️ Technical Diagnostics:
     Please verify you are running the latest app version (v4.2). Clear your browser cache and cookies, then try relaunching. Live system health status is available at https://status.contoso.com.
     ```

5. **Content for Branch 3 (Account Access):**
   * Under Account Access, click **+** -> select **Send a message**:
     ```text
     🔑 Account Recovery:
     If your account is locked due to repeated attempts, wait 15 minutes for automatic unlock or initiate an SMS password reset at https://auth.contoso.com/reset.
     ```
6. Click **Save** in the top-right toolbar.

---

### Phase 6: Configure Human Escalation & Summary Handoff

1. Below any of the three branches, click **+** -> select **Ask a question**:
   * Text: `Did this resolve your inquiry, or do you require human agent escalation?`
   * Identify: `Multiple choice options`
   * Add 2 options: `Issue Resolved` and `Escalate to Agent`.

2. **Under `Issue Resolved`:**
   * Click **+** -> **Send a message**: `Thank you for contacting Contoso Support. Have a wonderful day!`
   * Click **+** -> **Topic management** -> **End current topic**.

3. **Under `Escalate to Agent`:**
   * Click **+** -> **Send a message**:
     ```text
     📋 Transferring your case to a Specialist...
     
     Case Summary:
     • Customer: {varCustomerName}
     • Email: {Global.CustomerEmail}
     • Category: {varSelectedCategory}
     
     Please hold while we connect you to the next available agent.
     ```
   * Click **+** -> **Topic management** -> **Go to another topic** -> select **Escalate** (System Topic).
4. Click **Save** in the top-right toolbar. Verify 0 errors in Topic Checker.

---

### Phase 7: Test Slot-Filling & Entity Extraction

1. Open the **Test** pane (bottom-left) and turn **Track between topics** to **ON**.
2. Click the circular **Reset** arrow to start fresh.

#### 7.1 Single-Turn Slot-Filling Test
1. In the chat box, type the entire sentence:
   ```text
   Hi, my name is Alex Rivera, my email is alex@contoso.com, and I have an issue with my invoice payment.
   ```
2. Press Enter.
3. **Observe the canvas:**
   * The NLU engine extracts Name (`Alex Rivera`), Email (`alex@contoso.com`), and Category (`Billing`).
   * The copilot skips all 3 questions and directly presents the Billing Department guidance!

#### 7.2 Multi-Turn Validation & Slang Extraction
1. Click **Reset** in the test pane.
2. Type: `I need help`.
3. Provide your name: `Taylor Smith`.
4. Enter an invalid email: `taylorsmith.gmail.com` -> observe the bot re-prompts for valid syntax.
5. Enter: `taylor@gmail.com`.
6. When asked for category, type slang: `my app is crashing and has a glitch`.
7. Verify the copilot correctly maps *"glitch"* to `Technical Support`!
8. Select `Escalate to Agent` and verify the case summary displays all variables cleanly.

---

### Phase 8: Publish to the Web Demo Channel for Your Portfolio

1. Click the purple **Publish** button on the top navigation bar.
2. Confirm the publishing prompt and wait for the green success banner.
3. In the left navigation menu, click **Channels**.
4. Click on **Demo website**.
5. Customize the title: `Contoso Customer Care Concierge`.
6. Click **Save**.
7. Copy the generated link and open it in a new browser tab to test your live customer triage bot!

---

### Phase 9: First-Time User Troubleshooting

| Symptom | Cause | Solution |
| :--- | :--- | :--- |
| **Bot asks for Category even though user typed it** | Synonyms were not entered or Smart matching is unchecked. | Open Entities -> `SupportCategoryEntity` -> verify synonyms and ensure Smart Matching is enabled. |
| **Variable shows as `{varCustomerName}` in message text** | Variable was typed as text instead of inserted. | Delete curly braces, type `{`, and click the variable pill from the pop-up variable menu. |
| **Global variable is blank in other topics** | Variable Usage was left as "Topic". | Open the question card, click the variable pill, and switch Usage to **Global (can be used by any topic)**. |

---

### Phase 10: Portfolio Showcase Deliverable Checklist

Capture these 4 artifacts for your portfolio:
* [ ] **Screenshot 1: SupportCategoryEntity Configuration** showing closed list items and extensive synonyms.
* [ ] **Screenshot 2: Visual Authoring Canvas** showing the 3-way conditional branch for Billing, Technical, and Account.
* [ ] **Screenshot 3: Single-Turn Slot-Filling Test** showing the bot extracting name, email, and billing category from a single sentence.
* [ ] **Screenshot 4: Case Summary Escalation Card** displaying dynamically populated variables.
