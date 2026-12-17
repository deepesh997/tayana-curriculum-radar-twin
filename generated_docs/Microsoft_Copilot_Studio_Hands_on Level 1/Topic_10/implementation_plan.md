# Implementation Plan: Microsoft Copilot Studio Hands-On Course
## Topic 10: Enterprise Self-Service AI Assistant (First-Time User Capstone Guide)

This step-by-step guide is designed for **first-time users** assembling, testing, and deploying the culminating **Capstone Project**: an **Enterprise Self-Service AI Assistant** deployed natively into **Microsoft Teams**.

---

### Phase 1: Pre-Flight Solution Asset Verification

Before building the consolidated agent, verify that your Power Platform solution `Copilot_Studio_HandsOn_L1` contains the following active assets:
1. **Flow 1:** `Create_IT_Support_Ticket_Flow` (from Topic 4)
2. **Flow 2:** `HR_Leave_Approval_Flow` (from Topic 5)
3. **Flow 3:** `Schedule_Outlook_Meeting_Flow` (from Topic 6)
4. **Sample Document:** [`sample_data/Contoso_Benefits_Handbook.txt`](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Copilot_Studio_Hands_on%20Level%201/sample_data/Contoso_Benefits_Handbook.txt)

---

### Phase 2: Provision the Master Capstone Copilot

1. Open [`https://copilotstudio.microsoft.com/`](https://copilotstudio.microsoft.com/).
2. Verify your top-right **Environment** matches your Developer/Sandbox environment.
3. Click **Agents** (or **Copilots**) -> click **+ New agent** -> click **Skip to configure**.
4. Configure the agent properties:
   * **Name:** `Contoso Enterprise Self-Service Assistant`
   * **Description:** `A unified digital concierge for all employee services: HR leave requests, IT helpdesk tickets, meeting scheduling, and policy search.`
   * **Primary Language:** `English (US)`
   * **Instructions:**
     ```text
     You are the Contoso Enterprise Digital Concierge.
     Your role is to assist employees with daily operational tasks:
     1. Answering questions regarding corporate benefits, hours, and policies using the grounded knowledge base.
     2. Helping employees submit leave requests and viewing their time-off summaries.
     3. Logging IT support incident tickets and escalating critical technical issues.
     4. Scheduling team meetings and calendar syncs with Microsoft Teams video links.
     
     Always be professional, polite, concise, and helpful. Include citations for policy facts.
     ```
5. Click **Create** and wait for the agent to provision.

---

### Phase 3: Connect Grounded Knowledge Sources (RAG Fallback)

1. On the top navigation bar, click the **Knowledge** tab.
2. Click **+ Add knowledge** -> select **Upload files**.
3. Upload the pre-created [`sample_data/Contoso_Benefits_Handbook.txt`](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Microsoft_Copilot_Studio_Hands_on%20Level%201/sample_data/Contoso_Benefits_Handbook.txt).
4. Click **Add** and wait for status to display **Ready**.
5. Click the **Settings** gear icon (top-right) -> **Generative AI**:
   * Verify **Use generative answers** is toggled **On**.
   * Set **Content moderation** to **Medium**.
   * Click **Save**.

---

### Phase 4: Import and Harmonize the Core Business Topics

Ensure your capstone agent contains all 4 business topics:
1. **`Submit Leave Request`:** Incorporates the interactive Adaptive Card (from Topic 5) and calls `HR_Leave_Approval_Flow`.
2. **`Log IT Incident`:** Ingests issue description and urgency, calling `Create_IT_Support_Ticket_Flow` (from Topic 4).
3. **`Schedule Calendar Meeting`:** Extracts attendees and time, calling `Schedule_Outlook_Meeting_Flow` (from Topic 6).
4. **Customize the `Greeting` Topic:**
   * Open **Topics** -> **System** -> **Greeting**.
   * Customize the welcome card to present 4 quick-reply buttons:
     * `🏖️ Book Leave`
     * `💻 IT Helpdesk Ticket`
     * `📅 Schedule Meeting`
     * `❓ Ask a Policy Question`
   * Connect each button using **Topic management** -> **Go to another topic** to its respective topic.
5. Click **Save** and verify 0 errors in the Topic Checker.

---

### Phase 5: Publish the Agent to Microsoft Teams

#### 5.1 Publish the Latest Snapshot
1. Click the purple **Publish** button on the top navigation bar.
2. Click **Publish** in the confirmation dialog.
3. Wait for the green notification banner: *"Your agent has been published successfully."*

#### 5.2 Configure the Microsoft Teams Channel
1. In the left navigation pane, click **Channels**.
2. Look for the card labeled **Microsoft Teams** and click on it.
3. Click the purple button: **Turn on Teams**.
4. Click **Edit details** to customize the Teams app manifest:
   * **Short Name:** `Contoso Concierge`
   * **Full Name:** `Contoso Enterprise Self-Service Concierge`
   * **Short Description:** `Your unified workplace assistant for HR, IT, and Scheduling.`
   * **Long Description:** `Experience seamless enterprise self-service. Submit leave requests with interactive cards, log IT support tickets, book calendar syncs, and search company policies instantly.`
   * **Color:** `#0078D4` (Microsoft Blue)
5. Under **Availability options**, choose:
   * **Show to my teammates and shared users** (or click **Open copilot** to launch in Teams).
6. Click **Save**.

---

### Phase 6: Full Multi-Modal Validation Testing in Teams

Open your **Microsoft Teams** desktop or web app and execute the 5 capstone validation scenarios:

1. **Scenario 1 (Grounded Policy Q&A):**
   * Ask: `What is our annual dental allowance?`
   * *Verify:* Copilot quotes `$2,500` citing `Contoso_Benefits_Handbook.txt`.
2. **Scenario 2 (Transactional Leave Booking):**
   * Ask: `I want to book annual leave from Dec 15 to Dec 18`.
   * *Verify:* Adaptive Card renders in Teams chat; approve the request in the Teams Approvals app.
3. **Scenario 3 (IT Incident Dispatch):**
   * Ask: `My computer screen is flickering and I need an IT ticket`.
   * *Verify:* Incident ticket `INC-...` is created and confirmation email is delivered.
4. **Scenario 4 (Calendar Meeting Booking):**
   * Ask: `Schedule a 30 minute sync with my colleague tomorrow at 2 PM`.
   * *Verify:* Outlook event created with Teams video meeting link.
5. **Scenario 5 (Customer Satisfaction Survey):**
   * At the prompt *"Did that answer your question?"*, click **Yes** and rate 5 stars.

---

### Phase 7: Audit Telemetry in the Analytics Dashboard

1. Return to the Copilot Studio portal: [`https://copilotstudio.microsoft.com/`](https://copilotstudio.microsoft.com/).
2. Open your capstone agent.
3. In the left navigation pane, click **Analytics**.
4. Inspect the telemetry tabs:
   * **Summary Tab:** Total sessions, engagement rate, and resolution rate.
   * **Customer Satisfaction (CSAT) Tab:** Average satisfaction score.
   * **Topic Analytics Tab:** Frequency breakdown of triggered topics.
5. In the top toolbar, click **Download sessions** to review the raw session transcript CSV file.

---

### Phase 8: First-Time User Troubleshooting

| Issue | Cause | Fix |
| :--- | :--- | :--- |
| **"Open in Teams" button is disabled** | The agent was not published after adding channels. | Click the **Publish** button on the top bar, wait for success, and return to Channels -> Teams. |
| **Teams shows error: "Cannot add custom app"** | Tenant policy blocks custom app sideloading. | Ask your tenant administrator to enable custom app upload in the Microsoft Teams Admin Center (`admin.teams.microsoft.com` -> Teams apps -> Setup policies). |
| **Analytics dashboard shows 0 sessions** | Telemetry ingestion latency. | Copilot Studio batches analytics telemetry. Allow 15–30 minutes for new sessions and CSAT ratings to populate in the dashboard. |

---

### Phase 9: Portfolio Showcase Deliverable Checklist

Assemble the master capstone portfolio submission:
* [ ] **Screenshot 1: Master Architecture Diagram** illustrating Channels, Orchestrator, Topics, RAG, and Flows.
* [ ] **Screenshot 2: Microsoft Teams Personal App** actively conversing with the user in Teams desktop.
* [ ] **Screenshot 3: All 4 Workflows Executed in Teams** (Leave Card, IT Ticket, Calendar Sync, Policy Q&A).
* [ ] **Screenshot 4: Copilot Studio Analytics Dashboard** showing active session volume and CSAT satisfaction ratings.
* [ ] **Exported Solution Package:** Export `Copilot_Studio_HandsOn_L1.zip` from Power Apps for your GitHub repository!
