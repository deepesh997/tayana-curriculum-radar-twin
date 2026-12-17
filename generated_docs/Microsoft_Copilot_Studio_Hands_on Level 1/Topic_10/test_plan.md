# Test Plan: Microsoft Copilot Studio Hands-On Course
## Topic 10: Enterprise Self-Service AI Assistant (Capstone Project)

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Test Plan: Topic 10 - Enterprise Self-Service AI Assistant (Capstone) |
| **Course** | Microsoft Copilot Studio Hands-on – Level 1 |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | September 2026 |

---

### 2. Test Environment Requirements

Ensure prior to capstone testing:
* The consolidated agent `Contoso Enterprise Self-Service Assistant` has all topics active and published.
* All three supporting cloud flows (`Create_IT_Support_Ticket_Flow`, `HR_Leave_Approval_Flow`, `Schedule_Outlook_Meeting_Flow`) are turned **On**.
* Knowledge sources (`Contoso_Benefits_Handbook.txt`) status is **Ready**.
* Microsoft Teams client is running with permissions to sideload the custom app.

---

### 3. Test Cases & Verification Procedures

#### Test Case TC-10-01: Intent Routing & Disambiguation Accuracy
* **Description:** Verify the copilot accurately distinguishes between different transactional requests without topic collisions.
* **Test Steps:**
  1. In Teams, type: `I need to book annual leave`.
  2. Verify it routes to the Leave topic.
  3. Reset or conclude session -> type: `Report my broken laptop`.
  4. Verify it routes to the IT incident topic.
  5. Conclude session -> type: `Schedule a meeting for tomorrow`.
  6. Verify it routes to the Calendar scheduling topic.
* **Expected Result:** Zero incorrect topic trigger jumps; 100% intent classification accuracy.

---

#### Test Case TC-10-02: Generative RAG vs. Deterministic Action Boundary
* **Description:** Verify the copilot executes a flow for transactional requests, but uses Generative Answers for factual policy questions.
* **Test Steps:**
  1. Ask: `What is our home office equipment stipend?`
  2. Observe response mode.
* **Expected Result:**
  * The copilot does NOT invoke a flow.
  * The copilot uses Generative Answers, quoting `$750` with document citation `[1]`.

---

#### Test Case TC-10-03: Microsoft Teams App Manifest & SSO
* **Description:** Verify the app installs in Microsoft Teams with custom branding and authenticates the user silently.
* **Test Steps:**
  1. In Copilot Studio, click **Channels** -> **Microsoft Teams** -> **Open in Teams**.
  2. Click **Add** to install the bot into your personal Teams sidebar.
  3. Send: `Hello`.
* **Expected Result:**
  * The bot opens with the custom icon and name *Contoso Concierge*.
  * The bot greets the user without requiring external web login credentials.

---

#### Test Case TC-10-04: Full Multi-Modal Flow Execution in Teams
* **Description:** Verify an Adaptive Card renders in Microsoft Teams and triggers the full approval and notification cycle.
* **Test Steps:**
  1. In Teams, request vacation leave from Dec 15 to Dec 18.
  2. Verify the Adaptive Card displays cleanly inside the Teams message stream.
  3. Confirm the request.
  4. Open Teams Approvals app and approve the request.
* **Expected Result:**
  * The Teams conversation updates with approval confirmation and manager notes.

---

#### Test Case TC-10-05: CSAT Survey & Analytics Telemetry Audit
* **Description:** Verify that completing the satisfaction survey registers in the administrative analytics dashboard.
* **Test Steps:**
  1. Answer the survey prompt: *"Did that answer your question?"* -> click **Yes**.
  2. Rate 5 stars.
  3. Wait 10 minutes -> open Copilot Studio portal -> navigate to **Analytics**.
* **Expected Result:**
  * Total Sessions increments.
  * CSAT average displays the recorded rating.
  * The session transcript is logged in the Dataverse `ConversationTranscript` table.
