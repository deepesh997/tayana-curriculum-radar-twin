# Implementation Plan: N8N Hands-On Intermediate Assessment
## Topic 4: Support Ticket Priority Routing & Conditional Logic

### 🗺️ Document Navigation
[Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_4/concept_guide.md) | [Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_4/requirement_document.md) | **Step-by-Step Implementation Plan** | [Test Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_4/test_plan.md)

---

### 1. Objective
Build an automated support ticket triage and routing workflow in n8n. The workflow ingests customer tickets via an HTTP webhook, validates required fields, routes items down 4 priority branches (Low, Medium, High, Urgent) plus an unrecognized Fallback branch via a Switch node, builds customized alert payloads, and dispatches them to a simulated support queue.

---

### 2. Canvas Architecture Overview

```mermaid
graph TD
    A["Node 1: Webhook_TicketIntake<br/>(POST /support-ticket)"] --> B["Node 2: Code_ValidateAndSanitize<br/>(Check Required Fields)"]
    B --> C{"Node 3: IF_HasRequiredFields<br/>(isValid == true?)"}
    C -->|No: Incomplete| D["Node 4: Log_RejectedTicket<br/>(Log Missing Data)"]
    C -->|Yes: Valid| E["Node 5: Switch_RouteByPriority<br/>(4 Rules + Fallback)"]
    
    E -->|Output 0: Low| F0["Node 6A: Set_Email_Low<br/>(support-general@example.com)"]
    E -->|Output 1: Medium| F1["Node 6B: Set_Email_Medium<br/>(support-tier1@example.com)"]
    E -->|Output 2: High| F2["Node 6C: Set_Email_High<br/>(support-tier2@example.com)"]
    E -->|Output 3: Urgent| F3["Node 6D: Set_Email_Urgent<br/>(oncall-escalation@example.com)"]
    E -->|Fallback| F4["Node 6E: Set_Email_Fallback<br/>(support-triage@example.com)"]
    
    F0 --> G["Node 7: HTTP_MockDispatchNotification<br/>(Simulated Email / Alert)"]
    F1 --> G
    F2 --> G
    F3 --> G
    F4 --> G
    
    G --> H["Node 8: Code_BuildRoutingAudit<br/>(Generate Execution Summary)"]
```

---

### 3. Prerequisites & Environment Setup

- [ ] n8n instance version 1.0.0 or higher.
- [ ] Postman or cURL for dispatching test tickets.
- [ ] No external email service required (mock dispatcher included).

---

### 4. Step-by-Step Practical Build Guide

#### Step 1: Mock Notification Dispatcher Setup (Choose One of 3 Options)
To verify multi-tier ticket routing without a live SMTP mail server:

##### 🌐 Option A: Free Cloud Mock API via DummyJSON Custom Response (Recommended)
1. Open **[https://dummyjson.com/custom-response](https://dummyjson.com/custom-response)**.
2. In the JSON editor, paste:
   ```json
   {
     "dispatchId": "disp_dummy_44910",
     "status": "DELIVERED",
     "channel": "Simulated Support Gateway",
     "deliveredAt": "2026-10-15T12:00:00.000Z"
   }
   ```
3. Set Status Code to `200 OK` and click **Generate API URL**.
4. Copy the generated URL (`https://dummyjson.com/c/your-id`) and paste into `HTTP_MockDispatchNotification`.

##### 📮 Option B: Postman Mock Server
1. In Postman, add a request `POST /notifications/dispatch`.
2. Add an Example with Status Code `200 OK` and response body:
   ```json
   {
     "dispatchId": "disp_pstmn_9921",
     "status": "DELIVERED",
     "gateway": "Postman Mock Mailer"
   }
   ```
3. Click **Mock Collection** and copy the URL: `https://{{mock-id}}.mock.pstmn.io/notifications/dispatch`.
4. Paste into `HTTP_MockDispatchNotification`.

##### ⚡ Option C: In-n8n Local Webhook Mock Server
1. Create a new workflow named `Mock Notification Server`.
2. Add a **Webhook Node** (`POST /mock/notifications/dispatch`, Mode: Using Respond Node).
3. Connect a **Respond to Webhook Node**:
   * **Response Code**: `200`
   * **Response Body (Expression)**:
     ```json
     {{
       {
         "dispatchId": "disp_" + Math.random().toString(36).substring(2, 9),
         "recipient": $json.body.recipientEmail,
         "subject": $json.body.subject,
         "routedQueue": $json.body.queue,
         "status": "DELIVERED",
         "sentAt": new Date().toISOString()
       }
     }}
     ```
4. Save and activate the workflow. If running locally, your mock URL is: `http://localhost:5678/webhook/mock/notifications/dispatch` (or use Option A / Option B).

---

#### Step 2: Configure Ticket Ingestion Webhook (`Webhook_TicketIntake`)

1. **Create Workflow:**
   * In your n8n dashboard, click **+ Add workflow** in the top-right corner.
   * Rename the workflow in the top-left to: `Topic 4 - Support Ticket Priority Routing & Conditional Logic`.
2. **Add Node to Canvas:**
   * Click **+ Add first step...**, type **`Webhook`**, and select the **Webhook** node.
3. **Rename the Node:**
   * Double-click the header title and rename to: `Webhook_TicketIntake`.
4. **Configure Parameters (Parameters Tab):**
   * **HTTP Method:** Select **`POST`**.
   * **Path:** Enter `v1/tickets` (Mode: **Fixed**).
   * **Authentication:** Select **`None`**.
   * **Response Mode:** Select **`When Last Node Finishes`** (or `Immediately`).
   * **Response Code:** Enter `200`.
5. **Test Node Checkpoint:**
   * Click **Listen for test event**.
   * From Postman or terminal, send a POST request to your **Test URL** (`.../webhook-test/v1/tickets`) with:
     ```json
     {
       "ticketId": "TCK-4001",
       "customerEmail": "cio@enterprise-client.com",
       "subject": "Production Payment Gateway Crashing",
       "rawPriority": "URGENT",
       "slaTier": "ENTERPRISE_PLATINUM"
     }
     ```
   * Verify the parsed JSON body displays in the **Output** pane.

---

#### Step 3: Implement Validation & Field Normalization (`Code_ValidateAndSanitize`)

1. **Add Node to Canvas:**
   * Hover over the right connector handle of `Webhook_TicketIntake`, click **`+`**, search for **`Code`**, and add the node.
   * Rename to: `Code_ValidateAndSanitize`.
2. **Configure Parameters (Parameters Tab):**
   * **Language:** Select **`JavaScript`**.
   * **Mode:** Select **`Run Once for Each Item`**.
   * **JavaScript Code:** Paste the normalization script:
     ```javascript
     const body = $input.item.json.body || $input.item.json;
     const errors = [];

     if (!body.ticketId) errors.push("Missing required 'ticketId'");
     if (!body.customerEmail || !body.customerEmail.includes('@')) errors.push("Invalid 'customerEmail'");
     if (!body.subject) errors.push("Missing required 'subject'");

     // Normalize priority to uppercase; default to 'UNRECOGNIZED' if invalid
     const rawPriority = String(body.rawPriority || '').toUpperCase().trim();
     const validPriorities = ['LOW', 'MEDIUM', 'HIGH', 'URGENT'];
     const normalizedPriority = validPriorities.includes(rawPriority) ? rawPriority : 'UNRECOGNIZED';

     return {
       json: {
         ticketId: body.ticketId,
         customerEmail: String(body.customerEmail || '').toLowerCase().trim(),
         subject: String(body.subject || '').trim(),
         priority: normalizedPriority,
         slaTier: body.slaTier || 'STANDARD',
         isValid: errors.length === 0,
         validationErrors: errors,
         receivedAt: new Date().toISOString()
       }
     };
     ```
3. **Test Node Checkpoint:**
   * Click **Test step**. Verify `isValid: true` and `priority: "URGENT"`.

---

#### Step 4: Add Validation Gate (`IF_HasRequiredFields`)

1. **Add Node to Canvas:**
   * From `Code_ValidateAndSanitize`, click **`+`**, search for **`If`**, and select the **If** node.
   * Rename to: `IF_HasRequiredFields`.
2. **Configure Parameters (Parameters Tab):**
   * Click **Add Condition**.
   * **Value 1:** Switch toggle to **Expression (`fx`)** and enter:
     ```javascript
     ={{ $json.isValid }}
     ```
   * **Operation:** Select **`Boolean`** $ightarrow$ **`Equal`**.
   * **Value 2:** Switch to **Expression (`fx`)** and enter `{{ true }}`.
3. **Connect False Branch (Drop Bad Input):**
   * From the **false (bottom) output handle**, add a **Code** node named `Log_InvalidTicketDrop`.
   * Set **Mode** to `Run Once for Each Item`, and paste:
     ```javascript
     return {
       json: {
         status: "REJECTED_BAD_TICKET_SCHEMA",
         errors: $json.validationErrors,
         timestamp: new Date().toISOString()
       }
     };
     ```
   * Click **Test step** to verify.

---

#### Step 5: Configure Multi-Branch Switch Node (`Switch_RouteByPriority`)

1. **Add Node to Canvas:**
   * Hover over the **true (top) output handle** of `IF_HasRequiredFields`, click **`+`**, search for **`Switch`**, and select the **Switch** node.
   * Rename to: `Switch_RouteByPriority`.
2. **Configure Parameters (Parameters Tab):**
   * **Mode:** Select **`Rules`**.
   * Click **Add Rule** (or configure Routing Rules):
     * **Rule 0 (Output 0 - Low):**
       * Value 1: Switch to **Expression (`fx`)** $ightarrow$ `={{ $json.priority }}`
       * Operation: `String` $ightarrow$ `Equal`
       * Value 2: `LOW` (Mode: **Fixed**)
     * **Rule 1 (Output 1 - Medium):**
       * Value 1: Switch to **Expression (`fx`)** $ightarrow$ `={{ $json.priority }}`
       * Operation: `String` $ightarrow$ `Equal`
       * Value 2: `MEDIUM` (Mode: **Fixed**)
     * **Rule 2 (Output 2 - High):**
       * Value 1: Switch to **Expression (`fx`)** $ightarrow$ `={{ $json.priority }}`
       * Operation: `String` $ightarrow$ `Equal`
       * Value 2: `HIGH` (Mode: **Fixed**)
     * **Rule 3 (Output 3 - Urgent):**
       * Value 1: Switch to **Expression (`fx`)** $ightarrow$ `={{ $json.priority }}`
       * Operation: `String` $ightarrow$ `Equal`
       * Value 2: `URGENT` (Mode: **Fixed**)
   * **Fallback Output:** Under **Options** $ightarrow$ toggle **Fallback Output** to **`ON`** (Generates Output 4 for unrecognized priorities).
3. **Test Node Checkpoint:**
   * Click **Test step**. Verify the current test ticket routes through Output 3 (Urgent).

---

#### Step 6: Configure the 5 Branch Payloads (Edit Fields Nodes)

On the canvas, `Switch_RouteByPriority` now exhibits 5 distinct numbered output connectors on its right side:

1. **Output 0 (Low Priority):**
   * Click **Output 0**, click **`+`**, add **Edit Fields (Set)** node, rename to: `Set_LowPriorityRoute`.
   * Under **Values to Set**, click **+ Add Field**:
     * `channel`: `email_queue` (Fixed)
     * `targetQueue`: `support-low-tier` (Fixed)
     * `escalationFlag`: `false` (Fixed Boolean)
2. **Output 1 (Medium Priority):**
   * Click **Output 1**, click **`+`**, add **Edit Fields (Set)** node, rename to: `Set_MediumPriorityRoute`.
   * Fields: `channel`: `helpdesk_standard`, `targetQueue`: `support-tier-2`, `escalationFlag`: `false`.
3. **Output 2 (High Priority):**
   * Click **Output 2**, click **`+`**, add **Edit Fields (Set)** node, rename to: `Set_HighPriorityRoute`.
   * Fields: `channel`: `slack_support_lead`, `targetQueue`: `senior-escalations`, `escalationFlag`: `true`.
4. **Output 3 (Urgent Priority):**
   * Click **Output 3**, click **`+`**, add **Edit Fields (Set)** node, rename to: `Set_UrgentPriorityRoute`.
   * Fields: `channel`: `pagerduty_oncall`, `targetQueue`: `executive-war-room`, `escalationFlag`: `true`.
5. **Output 4 (Fallback Branch):**
   * Click **Output 4 (Fallback)**, click **`+`**, add **Edit Fields (Set)** node, rename to: `Set_FallbackRoute`.
   * Fields: `channel`: `triage_quarantine`, `targetQueue`: `manual-review`, `escalationFlag`: `false`.

---

#### Step 7: Converge & Dispatch Notifications (`HTTP_MockDispatchNotification`)

1. **Add Node & Connect All 5 Branches:**
   * Place an **HTTP Request** node on the canvas to the right of the 5 Set nodes. Rename to: `HTTP_MockDispatchNotification`.
   * Drag the output connector handle from each of the 5 Set nodes (`Set_LowPriorityRoute`, `Set_MediumPriorityRoute`, `Set_HighPriorityRoute`, `Set_UrgentPriorityRoute`, `Set_FallbackRoute`) into the **single input port** of `HTTP_MockDispatchNotification`.
2. **Configure Parameters (Parameters Tab):**
   * **Method:** Select **`POST`**.
   * **URL:** Toggle to **Expression (`fx`)**, enter:
     * *DummyJSON Option A:* `https://dummyjson.com/c/<your-id>`
     * *Postman Option B:* `https://{{mock-id}}.mock.pstmn.io/notifications/dispatch`
     * *Local Option C:* `http://localhost:5678/webhook/mock/notifications/dispatch`
   * **Authentication:** Select **`None`**.
   * **Send Body:** Switch toggle to **`ON`**.
   * **Body Content Type:** Select **`JSON`**.
   * **Specify Body:** Select **`Using JSON`**.
   * **JSON:** Switch to **Expression (`fx`)** and enter:
     ```json
     {{
       {
         "ticketId": $json.ticketId,
         "priority": $json.priority,
         "targetChannel": $json.channel,
         "targetQueue": $json.targetQueue,
         "escalationFlag": $json.escalationFlag,
         "dispatchedAt": new Date().toISOString()
       }
     }}
     ```
3. **Configure Settings (Settings Tab):**
   * Click **Settings** tab.
   * Toggle **Retry on Fail** to **`ON`**, **Max Tries:** `3`, **Wait Between Tries (ms):** `3000`.
4. **Test Node Checkpoint:**
   * Click **Test step**. Verify the dispatch endpoint responds with HTTP status `200` and `dispatchStatus: "SUCCESS"`.

---

#### Step 8: Build Routing Audit Record (`Code_BuildRoutingAudit`)

1. **Add Node to Canvas:**
   * From `HTTP_MockDispatchNotification`, click **`+`**, search for **`Code`**, and add the node.
   * Rename to: `Code_BuildRoutingAudit`.
2. **Configure Parameters (Parameters Tab):**
   * **Language:** Select **`JavaScript`**.
   * **Mode:** Select **`Run Once for Each Item`**.
   * **JavaScript Code:** Paste:
     ```javascript
     const resp = $input.item.json;
     return {
       json: {
         auditEvent: "TICKET_ROUTED_AND_DISPATCHED",
         ticketId: resp.ticketId || $node['Code_ValidateAndSanitize'].json.ticketId,
         priorityTier: resp.priority || $node['Code_ValidateAndSanitize'].json.priority,
         dispatchedChannel: resp.targetChannel || "Unknown",
         executionStatus: "COMPLETE",
         completedAt: new Date().toISOString()
       }
     };
     ```
3. **Test Node Checkpoint:**
   * Click **Test step**. Verify the final audit confirmation object is created.

---
### 5. Node-by-Node Settings Blueprint

| Node ID | Node Name | Node Type | Critical Settings | Custom Expressions / Code |
| :--- | :--- | :--- | :--- | :--- |
| **N4-01** | `Webhook_TicketIntake` | Webhook | POST `/support-ticket`, Mode: Immediately, Code: 200 | Acknowledge receipt |
| **N4-02** | `Code_ValidateAndSanitize` | Code | Check presence of 4 required fields, title-case priority | JavaScript schema validator |
| **N4-03** | `IF_HasRequiredFields` | IF | Mode: Basic, Condition: `isValid == true` | `{{ $json.isValid }} == true` |
| **N4-04** | `Log_RejectedTicket` | Code | Format audit log for dropped ticket | `event: "TICKET_DROPPED_INCOMPLETE"` |
| **N4-05** | `Switch_RouteByPriority` | Switch | Mode: Rules, 4 conditions + Fallback enabled | Rules: Low, Medium, High, Urgent |
| **N4-06A** | `Set_Email_Low` | Set | Recipient: `support-general@example.com` | `queue: "General Tier 0 Queue"` |
| **N4-06B** | `Set_Email_Medium` | Set | Recipient: `support-tier1@example.com` | `queue: "Tier 1 Support Queue"` |
| **N4-06C** | `Set_Email_High` | Set | Recipient: `support-tier2@example.com` | `queue: "Tier 2 Technical Escalations"` |
| **N4-06D** | `Set_Email_Urgent` | Set | Recipient: `oncall-escalation@example.com` | `queue: "On-Call Urgent Page Desk"` |
| **N4-06E** | `Set_Email_Fallback` | Set | Recipient: `support-triage@example.com` | `queue: "Manual Triage Desk"` |
| **N4-07** | `HTTP_MockDispatchNotification`| HTTP Request| POST to mock notification dispatcher | Dynamic dispatch JSON body |
| **N4-08** | `Code_BuildRoutingAudit` | Code | Format final execution summary | Audit summary object |

---

### 6. Verification Checkpoints & Testing Guide

#### Test 1: Urgent Priority Ticket Escalation
Dispatch an Urgent ticket:
```bash
curl -X POST https://n8n.tayanasolutions.com/webhook/support-ticket \
  -H "Content-Type: application/json" \
  -d '{
    "customerName": "Alice Smith",
    "customerEmail": "alice@corporate.org",
    "subject": "Production Database Offline",
    "description": "Entire cluster reporting 502 Bad Gateway",
    "priority": "Urgent"
  }'
```
* **Expected Result**: Routes to `Set_Email_Urgent`. Mock dispatcher delivers to `oncall-escalation@example.com`.

#### Test 2: Low Priority Ticket Routing
Dispatch a Low priority ticket:
```bash
curl -X POST https://n8n.tayanasolutions.com/webhook/support-ticket \
  -H "Content-Type: application/json" \
  -d '{
    "customerName": "Bob Jones",
    "customerEmail": "bob@personal.io",
    "subject": "Typo in documentation",
    "description": "Page 4 has a misspelling",
    "priority": "low"
  }'
```
* **Expected Result**: Normalized to `"Low"`, routed to `Set_Email_Low`, dispatched to `support-general@example.com`.

#### Test 3: Unrecognized Priority Fallback Routing
Dispatch with priority `"Critical"` (not in standard 4 tiers):
```bash
curl -X POST https://n8n.tayanasolutions.com/webhook/support-ticket \
  -H "Content-Type: application/json" \
  -d '{
    "customerName": "Charlie Brown",
    "customerEmail": "charlie@peanuts.org",
    "subject": "Special Request",
    "description": "Custom billing question",
    "priority": "Critical"
  }'
```
* **Expected Result**: Matches no rule, routes to `Set_Email_Fallback`, delivered to `support-triage@example.com`.

#### Test 4: Missing Required Field Dropped
Dispatch payload missing `customerEmail`:
```bash
curl -X POST https://n8n.tayanasolutions.com/webhook/support-ticket \
  -H "Content-Type: application/json" \
  -d '{
    "customerName": "Anonymous",
    "subject": "Missing Email Test",
    "priority": "Medium"
  }'
```
* **Expected Result**: Rejected at `IF_HasRequiredFields`, logged in `Log_RejectedTicket`.

---

### 7. Production Risks & Mitigation Strategies

| Risk | Impact | Mitigation |
| :--- | :--- | :--- |
| **Case Sensitivity in Rules** | Payload containing `"urgent"` bypasses rule and hits fallback. | Normalize priority with `.charAt(0).toUpperCase() + ...toLowerCase()` before Switch. |
| **SMTP Server Outage** | Live email node fails, crashing ticket processing. | Enable `Continue On Fail` or swap to an HTTP API email service (SendGrid, Postmark) with retry policies. |
| **Unauthenticated Webhook Intake** | Malicious users spam ticket endpoint. | Add Header Authentication or shared secret verification token. |
