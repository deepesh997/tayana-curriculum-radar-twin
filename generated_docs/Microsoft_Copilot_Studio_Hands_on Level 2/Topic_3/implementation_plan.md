# Implementation Plan: Microsoft Copilot Studio Hands-On Course (Level 2)
## Topic 3: AI-Powered Customer Support Agent (Step-by-Step Guide)

This comprehensive, step-by-step implementation guide walks you through designing, building, configuring, and verifying an **AI-Powered Customer Support Agent** in **Microsoft Copilot Studio**. 

Learners will combine cognitive natural language capabilities and enterprise workflow automation:
1. Performing real-time sentiment scoring on incoming user messages using **AI Builder Prebuilt Sentiment Analysis**.
2. Persisting full conversation audit trails and sentiment telemetry in **Microsoft Dataverse**.
3. Dynamically escalating distressed or angry customers to live human teams in **Microsoft Teams** via automated alerts.
4. Seamlessly routing neutral and positive inquiries to **Generative Answers** for automated self-service resolution.

---

### Architecture & Orchestration Flow

```mermaid
sequenceDiagram
    autonumber
    actor Customer as Inbound Customer
    participant Copilot as Copilot Studio (Support Agent)
    participant Flow as Power Automate (Support_Sentiment_Logger_Flow)
    participant AI as AI Builder (Sentiment Analysis Model)
    participant Dataverse as Dataverse (Support Conversation Log)
    participant Teams as Teams (#support-escalations)
    participant GenAI as Generative Answers (Support Knowledge)

    Customer->>Copilot: "I am furious! Your billing system charged me twice and locked my account!"
    Copilot->>Flow: Invoke Support_Sentiment_Logger_Flow(MessageText, CustomerEmail, SessionID)
    Flow->>AI: Analyze positive or negative sentiment in text
    AI-->>Flow: { prediction: "negative", confidence: 0.96 }
    
    Note over Flow: Condition: prediction == 'negative'
    alt Negative Sentiment Detected
        Flow->>Teams: Post High-Priority Escalation Card to #support-escalations
        Flow->>Dataverse: Create Support Conversation Log (Escalated: Yes, Sentiment: Negative)
        Flow-->>Copilot: Return { SentimentResult: "negative", ShouldEscalate: true }
        Copilot->>Customer: "I deeply apologize for this distressing experience. I have flagged your billing issue for urgent priority, and a senior manager has been paged."
    else Positive or Neutral Sentiment
        Flow->>Dataverse: Create Support Conversation Log (Escalated: No, Sentiment: Neutral/Positive)
        Flow-->>Copilot: Return { SentimentResult: "positive/neutral", ShouldEscalate: false }
        Copilot->>GenAI: Ground answer against support documentation
        GenAI-->>Copilot: Answer payload
        Copilot->>Customer: Synthesized solution and self-service steps
    end
```

---

### Prerequisites & Lab Environment Checklist

Before beginning this module, verify that you have:
* Access to **Microsoft Copilot Studio** ([https://copilotstudio.microsoft.com/](https://copilotstudio.microsoft.com/)).
* Access to **Power Apps / Power Automate** ([https://make.powerapps.com/](https://make.powerapps.com/)).
* The solution `Copilot_Studio_HandsOn_L2` created in your assigned training environment.
* **AI Builder capacity or trial credits** enabled in your environment (prebuilt models do not require training).
* A Microsoft Teams channel named `#support-escalations` (or an accessible test team channel).

---

### Phase 1: Dataverse Audit Table Setup

In this phase, you will create the conversation logging table in Dataverse to record every triage interaction for customer satisfaction (CSAT) analytics.

#### 1.1 Create the Support Conversation Log Table

1. Navigate to [`https://make.powerapps.com/`](https://make.powerapps.com/) and ensure your course sandbox environment is selected.
2. In the left navigation, click **Solutions** -> open `Copilot_Studio_HandsOn_L2`.
3. Click **+ New** -> **Table** -> **Table**.
4. In the properties pane:
   * **Display name:** `Support Conversation Log`
   * **Plural display name:** `Support Conversation Logs`
   * **Schema name:** `contoso_supportconversationlog`
   * **Primary Column:**
     * **Display name:** `Session ID`
     * **Schema name:** `contoso_sessionid`
     * **Data type:** Single line of text (Max length: 150)
     * **Required:** Business required
5. Click **Save**.

#### 1.2 Add Relational Audit Columns

Click **+ New** -> **Column** to create each of the following fields:

| Display Name | Schema Name | Data Type | Requirement / Configuration |
| :--- | :--- | :--- | :--- |
| **Customer Email** | `contoso_customeremail` | **Text** | Single line of text (Email format, Max length: 150), Required |
| **Customer Name** | `contoso_customername` | **Text** | Single line of text (Max length: 150) |
| **Sentiment Tag** | `contoso_sentimenttag` | **Choice** | New Choice `contoso_sentimenttag_choice`: `Positive`, `Neutral`, `Negative` |
| **Sentiment Score**| `contoso_sentimentscore` | **Decimal Number** | Decimal number (Format: 0.00, Min: 0.0, Max: 1.0) |
| **Issue Summary** | `contoso_issuesummary` | **Text Area** | Multiple lines of text (Plain text, Max length: 4000) |
| **Escalated** | `contoso_escalated` | **Yes/No** | Two Options (Yes/No, Default: No) |
| **Logged At** | `contoso_loggedat` | **Date and Time** | Date and time (User local) |

6. Click **Save Table** in the bottom-right corner.

---

### Phase 2: Build the AI Builder Sentiment & Logging Cloud Flow

In this phase, you will author an Instant Cloud Flow that calls the AI Builder prebuilt Sentiment Analysis model, evaluates the output, logs to Dataverse, and conditionally posts to Teams.

#### 2.1 Create the Instant Cloud Flow

1. Inside `Copilot_Studio_HandsOn_L2`, click **+ New** -> **Automation** -> **Cloud flow** -> **Instant**.
2. **Flow name:** `Support_Sentiment_Logger_Flow`.
3. Trigger: Select **When Copilot Studio calls a flow** -> click **Create**.

#### 2.2 Configure Trigger Inputs

Click the trigger card and add 4 inputs:

| Type | Input Name | Description / Helper Text |
| :---: | :--- | :--- |
| **Text** | `MessageText` | The customer's message or problem description |
| **Text** | `CustomerEmail` | The customer's email address |
| **Text** | `CustomerName` | The customer's full name |
| **Text** | `SessionID` | Unique conversation or session identifier |

#### 2.3 Add AI Builder Sentiment Analysis Action

1. Below the trigger, click **+** -> search for **AI Builder**.
2. Select action: **Analyze positive or negative sentiment in text**.
3. Configure the parameters:
   * **Language:** Select `en` (or type `'en'`).
   * **Text:** Click Dynamic Content -> select `MessageText` (`triggerBody()?['MessageText']`).

#### 2.4 Add Conditional Escalation Logic

1. Click **+** -> search for **Condition** (Control).
2. Rename the condition to: `Check_If_Negative_Sentiment`.
3. Configure the condition expression:
   * **Left value:** Switch to Expression (fx) tab and enter:
     ```text
     body('Analyze_positive_or_negative_sentiment_in_text')?['responsev2']?['prediction']
     ```
   * **Operator:** `is equal to`
   * **Right value:** `'negative'`

##### Under the "If yes" (Escalation) Branch:
1. Click **Add an action** -> search for **Microsoft Teams** -> select **Post message in a chat or channel**.
2. Configure Teams alert:
   * **Post as:** `Flow bot`
   * **Post in:** `Channel`
   * **Team:** Select your Support Team.
   * **Channel:** Select `#support-escalations`.
   * **Message:**
     ```html
     <h3 style="color:#d9381e;">🚨 Urgent Customer Escalation: Negative Sentiment</h3>
     <p>An agitated customer requires immediate human intervention.</p>
     <ul>
       <li><strong>Customer:</strong> @{triggerBody()?['CustomerName']} (@{triggerBody()?['CustomerEmail']})</li>
       <li><strong>Detected Sentiment:</strong> NEGATIVE</li>
       <li><strong>Customer Message:</strong> "@{triggerBody()?['MessageText']}"</li>
       <li><strong>Session ID:</strong> @{triggerBody()?['SessionID']}</li>
       <li><strong>Timestamp:</strong> @{utcNow()}</li>
     </ul>
     <p>Please reach out immediately via chat or phone.</p>
     ```

#### 2.5 Log Record to Dataverse

Outside the condition (or at the end of the flow), click **+** -> search for **Microsoft Dataverse** -> select **Add a new row**.
* **Table name:** Select `Support Conversation Logs` (`contoso_supportconversationlogs`).
* Map the columns:
  * **Session ID (`contoso_sessionid`):** `triggerBody()?['SessionID']`
  * **Customer Email (`contoso_customeremail`):** `triggerBody()?['CustomerEmail']`
  * **Customer Name (`contoso_customername`):** `triggerBody()?['CustomerName']`
  * **Issue Summary (`contoso_issuesummary`):** `triggerBody()?['MessageText']`
  * **Escalated (`contoso_escalated`):** Switch to Expression and type:
    ```text
    equals(body('Analyze_positive_or_negative_sentiment_in_text')?['responsev2']?['prediction'], 'negative')
    ```
  * **Logged At (`contoso_loggedat`):** Switch to Expression and type: `utcNow()`

#### 2.6 Return Values to Copilot Studio

1. Below the Dataverse action, click **+** -> select **Return value(s) to Copilot Studio**.
2. Configure 3 outputs:

| Output Type | Parameter Name | Expression / Value |
| :--- | :--- | :--- |
| **Text** | `SentimentResult` | `body('Analyze_positive_or_negative_sentiment_in_text')?['responsev2']?['prediction']` |
| **Boolean** | `ShouldEscalate` | `equals(body('Analyze_positive_or_negative_sentiment_in_text')?['responsev2']?['prediction'], 'negative')` |
| **Text** | `AuditStatus` | `'Logged to Dataverse'` |

3. Click **Save** and verify status is **On**.

---

### Phase 3: Configure Copilot Studio Conversation Loop & Routing

In this phase, you will configure the conversational topic that intakes customer issues, executes sentiment scoring, and forks between empathetic escalation and generative resolution.

#### 3.1 Create Topic: Support Intake & Triage

1. Open Copilot Studio: [`https://copilotstudio.microsoft.com/`](https://copilotstudio.microsoft.com/).
2. Open `Contoso Enterprise Operations Agent`.
3. In the left menu, click **Topics** -> **+ Add a topic** -> **From blank**.
4. Rename topic to: `Support Intake & Triage`.
5. Add **Trigger phrases**:
   * `I need customer support`
   * `Help with my account`
   * `I have a complaint`
   * `Your system is broken`
   * `Billing issue`

#### 3.2 Add Issue Intake Question

1. Beneath Trigger node, click **+** -> select **Ask a question**.
2. **Question text:**
   ```text
   Welcome to Contoso Support. Please describe the problem or question you are experiencing today in as much detail as possible:
   ```
3. **Identify:** Select **User's entire response**.
4. **Save response as:** Rename variable to `Topic.UserMessage`.

#### 3.3 Call Sentiment Flow

1. Click **+** -> select **Call an action** -> choose `Support_Sentiment_Logger_Flow`.
2. Map the flow inputs:
   * `MessageText` <- `Topic.UserMessage`
   * `CustomerEmail` <- `System.User.Email` *(or `alexw@contoso.com` if unauthenticated)*
   * `CustomerName` <- `System.User.DisplayName` *(or `Alex Wilber`)*
   * `SessionID` <- `System.Conversation.Id`

#### 3.4 Add Conditional Escalation Branching

1. Click **+** -> select **Condition**.
2. Configure condition:
   * **Value:** `Topic.ShouldEscalate`
   * **Operator:** `is equal to`
   * **Right value:** `true`

##### Branch 1 (If ShouldEscalate == true):
1. Add **Send a message**:
   ```text
   I sincerely apologize for the frustration and disruption this issue has caused you. 

   Because of the urgency of your situation, I have prioritized your ticket and paged our Senior Tier-3 Customer Support Lead directly. A specialist is reviewing your account history right now and will contact you via email or Teams chat shortly.
   ```
2. Add a **Redirect to another topic** node -> select **End of Conversation** (or offer a survey).

##### Branch 2 (If ShouldEscalate == false):
1. Add **Send a message**:
   ```text
   Thank you for providing those details. Let me look into our knowledge base to find a solution for you...
   ```
2. Add a **Topic redirection** to **Conversational boosting** (or add a **Create generative answers** node) passing `Topic.UserMessage` to answer the question using support documentation.

3. Click **Save** in the top-right corner.

---

### Phase 4: Hands-On Verification & Testing

#### 4.1 Test Case 1: High-Priority Negative Sentiment Escalation
1. Open the **Test your agent** canvas.
2. Enter: `I have a complaint`
3. When prompted, enter:
   ```text
   This is outrageous! Your service deleted my database tables and I have been waiting 4 hours with no response!
   ```
4. **Execution Observation:**
   * AI Builder classifies sentiment as `negative`.
   * `ShouldEscalate` returns `true`.
   * Open Microsoft Teams -> verify the `#support-escalations` channel received the red escalation card with the customer details.
   * Open Power Apps -> `Support Conversation Logs` -> confirm new row with `Escalated: Yes` and `Sentiment Tag: Negative`.
   * The agent in chat displays the sincere apology and human escalation notice.

#### 4.2 Test Case 2: Neutral / Positive Ingestion
1. Reset the test canvas.
2. Enter: `I need customer support`
3. When prompted, enter:
   ```text
   Hi, could you please tell me how I can update my mailing address in the portal?
   ```
4. **Execution Observation:**
   * AI Builder classifies sentiment as `neutral`.
   * `ShouldEscalate` returns `false`.
   * No escalation is posted to Teams.
   * The agent transitions to generative resolution to guide the customer through the portal steps.

---

### Phase 5: Troubleshooting Reference

| Issue | Root Cause | Fix |
| :--- | :--- | :--- |
| **Flow fails at AI Builder action: "ModelNotFound" or "CapacityExceeded"** | AI Builder capacity is not assigned to the environment. | Open Power Platform Admin Center -> Capacity -> Add AI Builder trial credits to the environment. |
| **Teams action errors with "ChannelNotFound"** | Flow author is not a member of the target Teams channel. | Ensure the account executing the flow has joined the `#support-escalations` team channel. |
| **Customer receives escalation response for mild questions** | False positive in sentiment scoring. | Check the threshold. You can enhance the condition to require `prediction == 'negative'` AND `negativeProbability > 0.85` to reduce false positives. |
