# Implementation Plan: Microsoft Copilot Studio Hands-On Course
## Topic 6: Meeting Scheduler Copilot with Outlook 365 (First-Time User Guide)

This step-by-step guide is designed for **first-time users** learning how to connect Microsoft Copilot Studio to **Microsoft Outlook 365 Calendar** via Power Automate. It details everything from **creating and provisioning the Copilot agent from scratch**, customizing its executive calendar assistant persona, extracting temporal entities, scheduling calendar invitations, and automatically provisioning Microsoft Teams online meeting links.

---

### Phase 1: Environment & Solution Preparation

To ensure seamless communication between your Copilot Studio agent and your Outlook calendar cloud flow, both components must reside in the same **Power Platform Solution**.

#### 1.1 Sign In & Verify Your Environment
1. Open your web browser and navigate to: [`https://copilotstudio.microsoft.com/`](https://copilotstudio.microsoft.com/).
2. Sign in with your Work or School Microsoft 365 account.
3. Check the **Environment Picker** in the top-right header (next to the gear icon):
   * Confirm you are in your designated **Developer** or **Sandbox** environment (e.g., *"Dev Sandbox"* or *"[Your Name]'s Environment"*).
   > [!IMPORTANT]
   > Do **NOT** use the `Default` environment. The Default environment restricts calendar connectors and solution exports.

#### 1.2 Verify Your Solution in Power Apps
1. In another browser tab, open: [`https://make.powerapps.com/`](https://make.powerapps.com/).
2. Confirm the same sandbox environment is selected.
3. In the left navigation pane, click **Solutions** -> confirm your course solution `Copilot_Studio_HandsOn_L1` exists (or click **+ New solution** to create it).

---

### Phase 2: Create and Provision the Meeting Scheduler Agent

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
   Meeting Scheduler Copilot with Outlook 365
   ```
2. In the **Description** field, enter:
   ```text
   An intelligent executive calendar assistant that extracts dates, times, and agendas, schedules appointments in Outlook 365, and provisions Microsoft Teams video links.
   ```
3. In the **Instructions** (System Prompt) field, copy and paste the following calendar persona:
   ```text
   You are the Contoso Calendar Executive Assistant.
   Your job is to assist employees with scheduling internal and external syncs, team calls, and client appointments.
   Gather the meeting subject, attendee email, start date/time, and duration in minutes politely and accurately.
   Once confirmed, provide the direct clickable Outlook web link.
   Always maintain a prompt, professional, and courteous executive demeanor.
   ```
4. In the **Primary Language** dropdown, ensure **English (US)** is selected.
5. In the **Icon / Avatar** section, select a calendar or clock icon.
6. Click the purple **Create** button in the bottom-right corner.
7. Wait 15–30 seconds while the Power Platform provisions your agent runtime.
8. Once provisioning completes, you will land directly on the **Agent Overview** dashboard.
9. **Your Meeting Scheduler Agent is now officially created and ready!**

---

### Phase 3: Customize the Greeting System Topic for Scheduling

Let's configure the agent's greeting so colleagues receive an immediate, professional booking prompt.

1. On the top navigation bar, click on **Topics**.
2. Click on the **System** sub-tab.
3. Click on the **Greeting** topic to open the authoring canvas.
4. Locate the **Message** card connected below *Conversation Start*.
5. Click inside the text box and replace the default text with:
   ```text
   👋 Hello! I am your Contoso Calendar Scheduling Assistant.
   I can help you coordinate meetings, find mutual availability, and send Outlook invitations with automated Microsoft Teams video links.
   ```
6. Below the Message card, click the **+ (Insert node)** icon -> select **Ask a question**:
   * Text: `How can I help you manage your calendar today?`
   * Identify: `Multiple choice options`
   * Add 3 options:
     * `📅 Schedule a New Meeting`
     * `🔍 View Today's Agenda`
     * `⏱️ Check Colleague Availability`
7. For the first option (`📅 Schedule a New Meeting`), click **+** -> **Topic management** -> **Go to another topic** (we will connect it to our custom booking topic in Phase 5).
8. Click **Save** in the top-right toolbar.

---

### Phase 4: Build the Meeting Booking Flow in Power Automate

Now we build the backend cloud flow that invokes the Office 365 Outlook connector.

#### 4.1 Create the Flow Inside Your Solution
1. Open [`https://make.powerautomate.com/`](https://make.powerautomate.com/).
2. In the left navigation, click **Solutions** -> open `Copilot_Studio_HandsOn_L1`.
3. Click **+ New** -> **Automation** -> **Cloud flow** -> **Instant**.
4. Configure parameters:
   * **Flow name:** `Schedule_Outlook_Meeting_Flow`
   * **Trigger:** Select **When Microsoft Copilot Studio calls a flow** (or **When Power Virtual Agents calls a flow**).
   * Click **Create**.

#### 4.2 Define 4 Input Parameters
1. Click on the trigger card.
2. In the left configuration panel, add 4 inputs:
   * Input 1: Click **+ Add an input** -> **Text** -> `MeetingSubject`
   * Input 2: Click **+ Add an input** -> **Text** -> `AttendeeEmail`
   * Input 3: Click **+ Add an input** -> **Text** -> `StartDateTime`
   * Input 4: Click **+ Add an input** -> **Number** -> `DurationMinutes`
3. Verify that `DurationMinutes` is of type **Number**.

#### 4.3 Add the "Create event (V4)" Action
1. Below the trigger card, click the **+ (Insert action)** button.
2. Search for `Create event (V4)` -> select **Office 365 Outlook** -> **Create event (V4)**.
   * *(If prompted to sign in, authorize your Office 365 mailbox).*
3. Configure the fields:
   * **Calendar ID:** Click dropdown -> select `Calendar`.
   * **Subject:** Select dynamic content `MeetingSubject`.
   * **Start time:** Select dynamic content `StartDateTime`.
   * **End time:** Click field -> select the **Expression (fx)** tab -> enter:
     ```text
     addMinutes(triggerBody()?['text_2'], int(triggerBody()?['number']))
     ```
     *(Note: `text_2` is StartDateTime and `number` is DurationMinutes).* Click **Add**.
   * **Time zone:** Select your local timezone (e.g. `(UTC) Coordinated Universal Time`).
   * **Required attendees:** Select dynamic content `AttendeeEmail`.
4. Click **Show advanced options**:
   * **Is online meeting:** Select **Yes**.
   * **Online meeting provider:** Select **Teams for Business**.
   * **Body:** Enter:
     ```html
     <p>Automated meeting invitation generated via Microsoft Copilot Studio.</p>
     ```

#### 4.4 Configure Flow Output Parameters & Save
1. Click on the final step: **Return value(s) to Power Virtual Agents**.
2. Click **+ Add an output** -> select **Text**:
   * Name: `EventWebLink`
   * Value: Select dynamic content **Web Link** (from the *Create event V4* action).
3. Click **+ Add an output** -> select **Text**:
   * Name: `EventID`
   * Value: Select dynamic content **Id**.
4. Click **Save** in the top-right toolbar. Verify 0 errors in Flow Checker.

---

### Phase 5: Build the "Schedule Calendar Meeting" Topic in Copilot Studio

Switch back to your agent **Meeting Scheduler Copilot with Outlook 365** in Copilot Studio.

#### 5.1 Create the Topic & Add Trigger Phrases
1. In your agent, click on the **Topics** tab on the top navigation bar.
2. Select the **Custom** sub-tab.
3. Click **+ Add a topic** -> **From blank**.
4. Rename the topic from *Untitled* to:
   ```text
   Schedule Calendar Meeting
   ```
5. In the **Trigger Phrases** panel on the right, add 5 phrases:
   * `Schedule a meeting`
   * `Book an appointment`
   * `Set up a team sync`
   * `Calendar booking`
   * `Invite colleague to a call`

#### 5.2 Gather Parameters Using Consecutive System Entities
1. **Question 1 (Subject):**
   * Click **+** below the trigger -> select **Ask a question**.
   * Text: `What is the title or subject of this meeting?`
   * Identify: `User's entire response`
   * Save response as: `varSubject`
2. **Question 2 (Attendee Email):**
   * Click **+** -> select **Ask a question**.
   * Text: `Who would you like to invite? Please enter their corporate email address:`
   * Identify: Select **Email** (System Entity)
   * Save response as: `varAttendeeEmail`
3. **Question 3 (Start Date & Time):**
   * Click **+** -> select **Ask a question**.
   * Text: `When should the meeting start? (e.g., Tomorrow at 2:00 PM or 2026-11-15 14:00)`
   * Identify: Select **Date and time** (System Entity)
   * Save response as: `varStartDateTime`
4. **Question 4 (Duration in Minutes):**
   * Click **+** -> select **Ask a question**.
   * Text: `How long will the meeting last in minutes? (e.g., 30, 45, or 60)`
   * Identify: Select **Number** (System Entity)
   * Save response as: `varDurationMinutes`
5. Click **Save** in the top-right toolbar.

---

### Phase 6: Connect the Flow via "Call an action" & Render Confirmation

1. Below the duration question, click **+ (Insert node)** -> select **Call an action**.
2. In the right-side panel, select: **Schedule_Outlook_Meeting_Flow**.
3. Map the 4 inputs:
   * `MeetingSubject` $\leftarrow$ Select `varSubject`.
   * `AttendeeEmail` $\leftarrow$ Select `varAttendeeEmail`.
   * `StartDateTime` $\leftarrow$ Select `varStartDateTime`.
   * `DurationMinutes` $\leftarrow$ Select `varDurationMinutes`.
4. The outputs will store in `varWebLink` and `varEventID`.

5. Below the action card, click **+** -> select **Send a message**:
   ```text
   📅 Meeting Scheduled Successfully!
   
   • Subject: {varSubject}
   • Invited Attendee: {varAttendeeEmail}
   • Start Time: {varStartDateTime}
   • Duration: {varDurationMinutes} minutes
   • Video Link: Microsoft Teams meeting provisioned automatically.
   
   👉 [Click here to view this event in Outlook]({varWebLink})
   ```
6. Below the message card, click **+** -> **Topic management** -> **End of conversation**.
7. Click **Save** in the top-right toolbar. Verify 0 errors in Topic Checker.

---

### Phase 7: Test the Meeting Booking Flow

1. Open the **Test** pane (bottom-left) and toggle **Track between topics** to **ON**.
2. Click the circular **Reset** button to start a clean session.
3. In the chat box, type:
   ```text
   Schedule a 30 minute sync with my colleague
   ```
4. Follow the interactive prompts:
   * Subject: `Sprint Demo & Feedback Sync`
   * Attendee Email: Enter your own email or a colleague's email.
   * Start Date/Time: `Tomorrow at 3:00 PM`
   * Duration: `30`
5. Watch the flow execution animation.
6. Verify the confirmation message displays:
   *"📅 Meeting Scheduled Successfully! ... 👉 [Click here to view this event in Outlook](https://outlook.office.com/...)"*
7. Click the link to open Outlook on the web:
   * Verify the calendar event is visible at the designated time.
   * Verify the calendar appointment contains a functional **Join Microsoft Teams Meeting** link!

---

### Phase 8: Publish to the Web Demo Channel for Your Portfolio

1. In Copilot Studio, click the purple **Publish** button on the top navigation bar.
2. Confirm the publishing prompt and wait for the green success banner.
3. In the left navigation menu, click **Channels**.
4. Click on **Demo website**.
5. Customize the demo title: `Contoso Executive Calendar Assistant`.
6. Click **Save**.
7. Copy the generated link and open it in a new browser tab to test your live, public calendar agent!

---

### Phase 9: First-Time User Troubleshooting

| Issue | Cause | Fix |
| :--- | :--- | :--- |
| **Flow fails on "addMinutes" expression** | `DurationMinutes` was passed as text instead of an integer. | In Power Automate, wrap the duration with `int()`: `addMinutes(triggerBody()?['text_2'], int(triggerBody()?['number']))`. |
| **Meeting is scheduled in the wrong time zone** | Time zone was left blank or defaulted to UTC. | In the `Create event (V4)` action in Power Automate, explicitly select your local time zone from the dropdown. |
| **Hyperlink does not click** | Markdown syntax error in the message node. | Ensure there is no space between the bracket and parenthesis: `[Click here]({varWebLink})`. |

---

### Phase 10: Portfolio Showcase Deliverable Checklist

Capture these 4 proof-of-work artifacts:
* [ ] **Screenshot 1: Power Automate Flow** showing the `Create event (V4)` action with online Teams meeting enabled.
* [ ] **Screenshot 2: Copilot Studio Authoring Canvas** showing the consecutive system entities (`Email`, `Date and time`, `Number`) leading to the action node.
* [ ] **Screenshot 3: Interactive Test Canvas** showing the final booking confirmation with the clickable Markdown URL.
* [ ] **Screenshot 4: Outlook Calendar Event** showing the appointment booked with the embedded Teams video conference link.
