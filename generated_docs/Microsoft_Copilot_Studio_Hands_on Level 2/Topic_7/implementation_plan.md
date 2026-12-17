# Implementation Plan: Microsoft Copilot Studio Hands-On Course (Level 2)
## Topic 7: Multi-Channel Customer Engagement Copilot (Step-by-Step Guide)

This comprehensive, step-by-step implementation guide walks you through designing, building, configuring, and verifying a **Multi-Channel Customer Engagement Copilot** in **Microsoft Copilot Studio**. 

Learners will build a versatile omnichannel cognitive agent capable of:
1. Detecting client interaction channels at runtime using system context variables (`System.User.Channel`).
2. Dynamically tailoring conversation responses, rich UI controls, and security boundaries based on whether the user is interacting via **Microsoft Teams**, an **External Public Website**, or a **Mobile Web App**.
3. Persisting cross-channel user sessions and conversation state in **Microsoft Dataverse**.
4. Deploying the agent to production channels, including the **Microsoft Teams App Catalog** and **Custom Embedded Web Chat**.

---

### Architecture & Orchestration Flow

```mermaid
sequenceDiagram
    autonumber
    actor TeamsUser as Internal Staff (Microsoft Teams)
    actor WebUser as External Customer (Public Website)
    participant Copilot as Copilot Studio (Omnichannel Agent)
    participant Flow as Power Automate (Sync_Channel_Session_Flow)
    participant Dataverse as Microsoft Dataverse (Channel User Sessions)

    TeamsUser->>Copilot: Opens Chat in Microsoft Teams (Channel = "msteams")
    Copilot->>Copilot: Inspect System.User.Channel == "msteams"
    Copilot->>Flow: Invoke Sync_Channel_Session_Flow(User="alexw@contoso.com", Channel="msteams")
    Flow->>Dataverse: Upsert Session State (ActiveChannel: "msteams")
    Copilot->>TeamsUser: "👋 Welcome to your Contoso Workplace Hub in Teams! Access internal ITSM, HR, and Procurement services."

    WebUser->>Copilot: Visits Contoso Portal (Channel = "directline" / "web")
    Copilot->>Copilot: Inspect System.User.Channel == "directline"
    Copilot->>Flow: Invoke Sync_Channel_Session_Flow(User="anon-guest-842", Channel="web")
    Flow->>Dataverse: Upsert Session State (ActiveChannel: "web")
    Copilot->>WebUser: "Welcome to Contoso Online! How may we assist your browsing experience today? (Public Sales & FAQs)"
```

---

### Prerequisites & Lab Environment Checklist

Before beginning this module, verify that you have:
* Access to **Microsoft Copilot Studio** ([https://copilotstudio.microsoft.com/](https://copilotstudio.microsoft.com/)).
* Access to **Power Apps / Power Automate** ([https://make.powerapps.com/](https://make.powerapps.com/)).
* The solution `Copilot_Studio_HandsOn_L2` created in your assigned training environment.
* Administrative or developer permissions to install custom applications in **Microsoft Teams**.
* A basic text editor (VS Code or Notepad) to inspect and embed the web chat HTML snippet.

---

### Phase 1: Dataverse Session Persistence Schema Setup

In this phase, you will create the Dataverse table to maintain session states across diverse channels.

#### 1.1 Create the Channel User Session Table

1. Sign in to [`https://make.powerapps.com/`](https://make.powerapps.com/) and confirm your sandbox environment.
2. In the left navigation, click **Solutions** -> open `Copilot_Studio_HandsOn_L2`.
3. Click **+ New** -> **Table** -> **Table**.
4. In the properties pane on the right:
   * **Display name:** `Channel User Session`
   * **Plural display name:** `Channel User Sessions`
   * **Schema name:** `contoso_channelusersession`
   * **Primary Column:**
     * **Display name:** `User Key`
     * **Schema name:** `contoso_userkey`
     * **Data type:** Single line of text (Max length: 150)
     * **Required:** Business required
5. Click **Save**.

#### 1.2 Add Relational Session Columns

Click **+ New** -> **Column** to add each of the following fields:

| Display Name | Schema Name | Data Type | Requirement / Configuration |
| :--- | :--- | :--- | :--- |
| **Active Channel** | `contoso_activechannel` | **Text** | Single line of text (e.g., msteams, directline, web), Required |
| **Last Active Topic**| `contoso_lastactivetopic`| **Text** | Single line of text (Max length: 100) |
| **Session Payload** | `contoso_sessionpayload` | **Text Area** | Multiple lines of text (Plain text, Max length: 4000) |
| **Last Active Time** | `contoso_lastactivetime` | **Date and Time** | Date and time (User local) |
| **Interaction Count**| `contoso_interactioncount`| **Whole Number** | Whole Number (Default: 1) |

6. Click **Save Table** in the bottom-right corner.

---

### Phase 2: Build the Session Synchronization Cloud Flow

In this phase, you will build an Instant Cloud Flow in Power Automate that handles session upsert logic (updating existing user records or inserting new sessions).

#### 2.1 Create the Instant Flow

1. In [`https://make.powerapps.com/`](https://make.powerapps.com/), inside solution `Copilot_Studio_HandsOn_L2`:
2. Click **+ New** -> **Automation** -> **Cloud flow** -> **Instant**.
3. Name: `Sync_Channel_Session_Flow`.
4. Trigger: Select **When Copilot Studio calls a flow** -> click **Create**.

#### 2.2 Configure Trigger Inputs

Click the trigger card and add 4 inputs:

| Type | Input Name | Description / Helper Text |
| :---: | :--- | :--- |
| **Text** | `UserIdentifier` | Unique user email or browser session GUID |
| **Text** | `ChannelName` | Channel code from `System.User.Channel` |
| **Text** | `CurrentTopic` | Name of the active conversational topic |
| **Text** | `SessionPayload` | JSON string of contextual variables |

#### 2.3 Query Existing Session & Upsert

1. Below the trigger, click **+** -> search for **Microsoft Dataverse** -> select **List rows**.
   * **Table name:** Select `Channel User Sessions` (`contoso_channelusersessions`).
   * **Filter rows:**
     ```text
     contoso_userkey eq '@{triggerBody()?['UserIdentifier']}'
     ```
   * **Row count:** `1`

2. Below the List rows action, click **+** -> search for **Condition** (Control).
   * **Left value:** Expression: `length(body('List_rows')?['value'])`
   * **Operator:** `is greater than`
   * **Right value:** `0`

##### Inside the "If yes" (Update Existing Session) Branch:
1. Click **Add an action** -> search for **Microsoft Dataverse** -> select **Update a row**.
   * **Table name:** `Channel User Sessions`
   * **Row ID:** `first(body('List_rows')?['value'])?['contoso_channelusersessionid']`
   * **Active Channel:** `triggerBody()?['ChannelName']`
   * **Last Active Topic:** `triggerBody()?['CurrentTopic']`
   * **Session Payload:** `triggerBody()?['SessionPayload']`
   * **Last Active Time:** Expression: `utcNow()`
   * **Interaction Count:** Expression: `add(coalesce(first(body('List_rows')?['value'])?['contoso_interactioncount'], 1), 1)`

##### Inside the "If no" (Create New Session) Branch:
1. Click **Add an action** -> search for **Microsoft Dataverse** -> select **Add a new row**.
   * **Table name:** `Channel User Sessions`
   * **User Key:** `triggerBody()?['UserIdentifier']`
   * **Active Channel:** `triggerBody()?['ChannelName']`
   * **Last Active Topic:** `triggerBody()?['CurrentTopic']`
   * **Session Payload:** `triggerBody()?['SessionPayload']`
   * **Last Active Time:** Expression: `utcNow()`
   * **Interaction Count:** `1`

#### 2.4 Return Outputs to Copilot Studio

1. Outside the condition, click **+** -> select **Return value(s) to Copilot Studio**.
2. Configure 2 outputs:

| Output Type | Parameter Name | Expression / Value |
| :--- | :--- | :--- |
| **Boolean**| `SessionSynced` | `true` |
| **Text** | `PreviousTopic` | `if(greater(length(body('List_rows')?['value']), 0), first(body('List_rows')?['value'])?['contoso_lastactivetopic'], 'None')` |

3. Click **Save** and ensure status is **On**.

---

### Phase 3: Configure Channel-Adaptive Logic in Copilot Studio

In this phase, you will modify the system Greeting topic to inspect the user's connection channel and deliver tailored experiences.

#### 3.1 Author Channel-Aware Greeting Logic

1. Open Copilot Studio: [`https://copilotstudio.microsoft.com/`](https://copilotstudio.microsoft.com/).
2. Open `Contoso Enterprise Operations Agent`.
3. In the left navigation, click **Topics** -> select the system topic named **Greeting**.
4. In the authoring canvas, delete the default static greeting message node.
5. Below the trigger, click **+** -> select **Condition**.
6. Configure the condition branches:

##### Branch 1: Microsoft Teams (`msteams`)
* **Condition:** `System.User.Channel` **contains** `'msteams'`
* Add **Call an action** -> `Sync_Channel_Session_Flow`:
  * `UserIdentifier` <- `System.User.Email`
  * `ChannelName` <- `System.User.Channel`
  * `CurrentTopic` <- `'Greeting'`
  * `SessionPayload` <- `"{}"`
* Add **Send a message**:
  ```text
  👋 **Welcome to your Contoso Teams Workplace Hub!**
  
  Hello {System.User.DisplayName}! You are connected via authenticated Microsoft Teams. You have full access to internal corporate tools:
  * 💻 Submit IT incidents & hardware requests
  * 🏖️ Query leave balances & benefits policies
  * 📋 Submit and track procurement requisitions
  
  How can I assist you today?
  ```

##### Branch 2: Web Chat & Public Portals (`directline` or `web`)
* **Condition:** `System.User.Channel` **contains** `'directline'` OR `System.User.Channel` **contains** `'test'`
* Add **Call an action** -> `Sync_Channel_Session_Flow`:
  * `UserIdentifier` <- `coalesce(System.User.Id, "Anonymous-Web-User")`
  * `ChannelName` <- `System.User.Channel`
  * `CurrentTopic` <- `'Greeting'`
  * `SessionPayload` <- `"{}"`
* Add **Send a message**:
  ```text
  🌐 **Welcome to Contoso Online Customer Support!**
  
  Thank you for visiting our public portal. I can assist you with:
  * 💼 Exploring enterprise software solutions & product quotes
  * 📄 Reviewing public company guidelines & travel policies
  * 📞 Connecting with our sales engineering team
  
  What can we help you find today?
  ```

7. Click **Save** in the top-right corner.

---

### Phase 4: Channel Publishing Walkthroughs

#### 4.1 Deploy to Microsoft Teams

1. In Copilot Studio, click **Channels** in the top navigation.
2. Select **Microsoft Teams**.
3. In the Teams channel pane:
   * Click **Turn on Teams**.
   * Click **Edit details** to configure the agent icon, accent color, short description, and developer website.
   * Under **Availability options**, select:
     * **Show to my teammates and shared users**, OR:
     * **Show to everyone in my tenant** (requires tenant admin approval).
   * Click **Save**.
4. Click **Open in Teams** (or download the Teams App Manifest `.zip` package for sideloading).

#### 4.2 Deploy to Custom Web Canvas (HTML / iframe)

1. In the **Channels** tab, click **Custom website**.
2. Copy the HTML embed iframe code snippet:
   ```html
   <iframe src="https://web.powerva.microsoft.com/environments/[env-id]/bots/[bot-id]/webchat" 
           frameborder="0" 
           style="width: 100%; height: 600px; border-radius: 12px; box-shadow: 0 4px 16px rgba(0,0,0,0.1);">
   </iframe>
   ```
3. Create a local test HTML file named `index.html`, paste the embed code, and open it in Google Chrome or Microsoft Edge.
4. Verify that the agent initializes immediately with the tailored Web greeting.

---

### Phase 5: Hands-On Verification & Testing

#### 5.1 Test Case 1: Verification in Test Canvas (Simulating DirectLine)
1. In Copilot Studio, open the **Test your agent** canvas.
2. Type: `Hello`
3. **Execution Observation:**
   * The test canvas operates on the DirectLine protocol (`System.User.Channel = "test"` or `"directline"`).
   * The condition routes to Branch 2.
4. **Expected Output:**
   > "🌐 Welcome to Contoso Online Customer Support! Thank you for visiting our public portal..."
   * Open Power Apps -> `Channel User Sessions` table -> verify a row was created/updated with `Active Channel: test` or `directline`.

#### 5.2 Test Case 2: Verification in Microsoft Teams
1. Open Microsoft Teams (desktop or web).
2. Open your sideloaded or published agent: `Contoso Enterprise Operations Agent`.
3. Type: `Hi there`
4. **Execution Observation:**
   * Teams sends `System.User.Channel = "msteams"`.
   * The condition routes to Branch 1.
5. **Expected Output:**
   > "👋 Welcome to your Contoso Teams Workplace Hub! Hello [Your Name]! You are connected via authenticated Microsoft Teams..."
   * Open Dataverse -> verify the user's session record now displays `Active Channel: msteams`.

---

### Phase 6: Troubleshooting Reference

| Issue | Root Cause | Fix |
| :--- | :--- | :--- |
| **Agent displays generic greeting instead of channel-specific branch** | Condition uses exact match (`equals`) instead of `contains`. | Change the condition operator to `contains`. Teams channel strings may evaluate as `msteams` or `msteams-bot`. |
| **Teams app sideloading fails: "App package invalid"** | Missing required manifest properties or icon dimensions. | Use Copilot Studio's built-in "Edit details" modal to auto-generate a valid Teams manifest rather than hand-crafting JSON. |
| **DirectLine web chat does not maintain session across page refresh** | Anonymous browser sessions generate a new GUID on each reload. | Store a persistent session cookie in `localStorage` and pass it via the Bot Framework Web Chat `userID` token parameter. |
