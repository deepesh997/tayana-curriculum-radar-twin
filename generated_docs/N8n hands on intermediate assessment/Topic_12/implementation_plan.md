# Implementation Plan: N8N Hands-On Intermediate Assessment
## Topic 12: Communication, Alerts & Workflow Notifications

### 🗺️ Document Navigation
[Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_12/concept_guide.md) | [Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_12/requirement_document.md) | **Step-by-Step Implementation Plan** | [Test Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_12/test_plan.md)

---

### 1. Objective
Build an enterprise incident notification and alert throttling workflow in n8n. The pipeline ingests system incidents, classifies severity (P1 Critical, P2 Major, P3 Minor), suppresses repetitive alert storms using a stateful in-memory throttling cache, constructs interactive Slack Block Kit cards, routes messages across simulated communication channels, and verifies delivery.

---

### 2. Canvas Architecture Overview

```mermaid
graph TD
    A["Node 1: Manual_Trigger<br/>(Simulate Incident Stream)"] --> B["Node 2: Code_SimulateIncidents<br/>(3 Incidents: P1 Storm, P2 Major, P3 Minor)"]
    B --> C["Node 3: Code_EvaluateSeverityAndThrottle<br/>(Severity Classification & Throttling Cache)"]
    C --> D{"Node 4: IF_IsThrottled<br/>(shouldAlert == true?)"}
    
    D -->|No: Throttled| E["Node 5: Log_SuppressedAlert<br/>(Log Suppressed Repeat Incident)"]
    D -->|Yes: Approved| F{"Node 6: Switch_RouteBySeverity<br/>(P1_CRITICAL, P2_MAJOR, P3_MINOR)"}
    
    F -->|Output 0: P1 Critical| G0["Node 7A: Code_BuildP1BlockKit<br/>(Rich Slack Block Kit + Urgent Flag)"]
    F -->|Output 1: P2 Major| G1["Node 7B: Code_BuildP2SlackCard<br/>(Standard Dev Alert)"]
    F -->|Output 2: P3 Minor| G2["Node 7C: Code_StageInDigestQueue<br/>(Queue for Daily Digest)"]
    
    G0 --> H["Node 8: HTTP_PostToMockSlack<br/>(POST /mock/notifications/slack)"]
    G1 --> H
    
    H --> I["Node 9: Code_AuditNotificationDelivery<br/>(Record Delivery Confirmation)"]
    G2 --> I
```

---

### 3. Prerequisites & Environment Setup

- [ ] n8n instance version 1.0.0 or higher.
- [ ] No real Slack workspace required (mock Slack receiver included).

---

### 4. Step-by-Step Practical Build Guide

#### Step 1: Mock Communication & Slack Setup (Choose One of 3 Options)
To test Slack Block Kit messaging without creating a corporate Slack workspace:

##### 🌐 Option A: Free Cloud Mock API via DummyJSON Custom Response (Recommended)
1. Open **[https://dummyjson.com/custom-response](https://dummyjson.com/custom-response)**.
2. In the JSON editor, paste:
   ```json
   {
     "ok": true,
     "channel": "#critical-incidents",
     "ts": "1729000000.000100",
     "message": "Slack Block Kit alert payload accepted and rendered"
   }
   ```
3. Set Status Code to `200 OK` and click **Generate API URL**.
4. Copy the generated URL (`https://dummyjson.com/c/your-id`) and paste into `HTTP_PostToMockSlack`.

##### 📮 Option B: Postman Mock Server
1. In Postman, add a request `POST /notifications/slack`.
2. Add an Example with Status Code `200 OK` and response body:
   ```json
   {
     "ok": true,
     "message": "Simulated Slack Webhook Delivery"
   }
   ```
3. Click **Mock Collection** and copy your Postman mock URL: `https://{{mock-id}}.mock.pstmn.io/notifications/slack`.
4. Paste into `HTTP_PostToMockSlack`.

##### ⚡ Option C: In-n8n Local Webhook Mock Server
1. Create a new workflow named `Mock Communication Receiver`.
2. Add a **Webhook Node** (`POST /mock/notifications/slack`, Mode: Using Respond Node).
3. Connect a **Respond to Webhook Node**:
   * **Response Code**: `200`
   * **Response Body (Expression)**:
     ```json
     {{
       {
         "ok": true,
         "channel": $json.body.channel,
         "ts": String(Date.now() / 1000),
         "deliveredAt": new Date().toISOString()
       }
     }}
     ```
4. Save and activate the workflow. If running locally, your mock URL is: `http://localhost:5678/webhook/mock/notifications/slack` (or use Option A / Option B).

---

#### Step 2: Configure Main Workflow Trigger & Simulated Incident Stream

1. **Create Workflow & Manual Trigger:**
   * In your n8n dashboard, click **+ Add workflow** in the top-right corner.
   * Rename to: `Topic 12 - Communication, Alerts & Workflow Notifications`.
   * Click **+ Add first step...**, search for **`Manual Trigger`**, and place it. Rename to: `Manual_Trigger`.
2. **Add Incident Stream Simulator Node:**
   * From `Manual_Trigger`, click **`+`**, search for **`Code`**, and add the node. Rename to: `Code_SimulateIncidents`.
3. **Configure Parameters (Parameters Tab):**
   * **Language:** Select **`JavaScript`**.
   * **Mode:** Select **`Run Once for All Items`**.
   * **JavaScript Code:** Paste 3 simulated incidents (including a P1 repeat storm, a P2 major alert, and a P3 minor warning):
     ```javascript
     return [
       {
         json: {
           incidentId: "INC-901",
           service: "payment-gateway",
           errorSignature: "AUTH_TIMEOUT_504",
           message: "Upstream bank gateway response latency exceeded 8000ms",
           impactedUsers: 240,
           env: "production"
         }
       },
       {
         json: {
           incidentId: "INC-902",
           service: "payment-gateway",
           errorSignature: "AUTH_TIMEOUT_504", // Identical signature within 15 mins -> throttled!
           message: "Upstream bank gateway response latency exceeded 8200ms",
           impactedUsers: 310,
           env: "production"
         }
       },
       {
         json: {
           incidentId: "INC-903",
           service: "search-indexer",
           errorSignature: "HEAP_MEMORY_WARN_85",
           message: "Elasticsearch node heap utilization exceeded 85%",
           impactedUsers: 0,
           env: "staging"
         }
       }
     ];
     ```
4. **Test Node Checkpoint:**
   * Click **Test step**. Verify 3 incidents appear in Output.

---

#### Step 3: Implement Severity Classification & Throttling Cache (`Code_EvaluateSeverityAndThrottle`)

1. **Add Node to Canvas:**
   * From `Code_SimulateIncidents`, click **`+`**, search for **`Code`**, and add the node.
   * Rename to: `Code_EvaluateSeverityAndThrottle`.
2. **Configure Parameters (Parameters Tab):**
   * **Language:** Select **`JavaScript`**.
   * **Mode:** Select **`Run Once for Each Item`**.
   * **JavaScript Code:** Paste:
     ```javascript
     const staticData = $getWorkflowStaticData('global');
     staticData.alertCache = staticData.alertCache || {};

     const item = $input.item.json;
     const now = Date.now();
     const throttleWindowMs = 15 * 60 * 1000; // 15-minute suppression window

     // 1. Severity Classification
     let severity = "P3_MINOR";
     if (item.impactedUsers > 100 && item.env === "production") {
       severity = "P1_CRITICAL";
     } else if (item.env === "production" || item.impactedUsers > 0) {
       severity = "P2_MAJOR";
     }

     // 2. Throttling Key by service and errorSignature
     const throttleKey = `${item.service}:${item.errorSignature}`;
     const lastAlertTime = staticData.alertCache[throttleKey] || 0;
     const isThrottled = (now - lastAlertTime) < throttleWindowMs;

     if (!isThrottled) {
       staticData.alertCache[throttleKey] = now; // Update timestamp
     }

     return {
       json: {
         ...item,
         severity: severity,
         isThrottled: isThrottled,
         shouldAlert: !isThrottled,
         throttleKey: throttleKey,
         evaluatedAt: new Date().toISOString()
       }
     };
     ```
3. **Test Node Checkpoint:**
   * Click **Test step**. Notice that INC-901 evaluates `shouldAlert: true`, while the immediate repeat INC-902 evaluates `shouldAlert: false` (`isThrottled: true`).

---

#### Step 4: Route Throttled vs Active Alerts (`IF_IsThrottled`)

1. **Add Node to Canvas:**
   * From `Code_EvaluateSeverityAndThrottle`, click **`+`**, search for **`If`**, and select the **If** node.
   * Rename to: `IF_IsThrottled`.
2. **Configure Parameters (Parameters Tab):**
   * Click **Add Condition**.
   * **Value 1:** Switch toggle to **Expression (`fx`)** and enter:
     ```javascript
     ={{ $json.shouldAlert }}
     ```
   * **Operation:** Select **`Boolean`** $ightarrow$ **`Equal`**.
   * **Value 2:** Switch to **Expression (`fx`)** and enter `{{ true }}`.
3. **Connect False Branch (Suppressed Alert Logger):**
   * From the **false (bottom) output handle**, add a **Code** node named `Log_SuppressedAlert`.
   * Set **Mode** to `Run Once for Each Item`, and paste:
     ```javascript
     return {
       json: {
         event: "ALERT_SUPPRESSED_BY_THROTTLE_POLICY",
         incidentId: $json.incidentId,
         throttleKey: $json.throttleKey,
         suppressedAt: new Date().toISOString()
       }
     };
     ```
   * Click **Test step** to verify.

---

#### Step 5: Route by Severity Tier (`Switch_RouteBySeverity`)

1. **Add Node to Canvas:**
   * Hover over the **true (top) output handle** of `IF_IsThrottled`, click **`+`**, search for **`Switch`**, and select the **Switch** node.
   * Rename to: `Switch_RouteBySeverity`.
2. **Configure Parameters (Parameters Tab):**
   * **Mode:** Select **`Rules`**.
   * Configure 3 severity rules:
     * **Rule 0 (Output 0 - P1):** Value 1: `={{ $json.severity }}` | Operation: `Equal` | Value 2: `P1_CRITICAL`
     * **Rule 1 (Output 1 - P2):** Value 1: `={{ $json.severity }}` | Operation: `Equal` | Value 2: `P2_MAJOR`
     * **Rule 2 (Output 2 - P3):** Value 1: `={{ $json.severity }}` | Operation: `Equal` | Value 2: `P3_MINOR`
3. **Test Node Checkpoint:**
   * Click **Test step**.

---

#### Step 6: Configure Channel Formatters

1. **Formatter 0: P1 Critical Slack Block Kit (`Code_BuildP1BlockKit`):**
   * From **Output 0**, add a **Code** node named `Code_BuildP1BlockKit`.
   * **Mode:** `Run Once for Each Item`.
   * Paste rich Slack Block Kit builder:
     ```javascript
     const item = $input.item.json;
     const blockKitPayload = {
       channel: "#critical-incidents",
       text: `🔴 P1 CRITICAL INCIDENT: ${item.service}`,
       blocks: [
         {
           type: "header",
           text: { type: "plain_text", text: `🔴 P1 CRITICAL: ${item.service.toUpperCase()}`, emoji: true }
         },
         {
           type: "section",
           fields: [
             { type: "mrkdwn", text: `*Incident ID:*\n\`${item.incidentId}\`` },
             { type: "mrkdwn", text: `*Environment:*\n\`${item.env.toUpperCase()}\`` },
             { type: "mrkdwn", text: `*Impacted Users:*\n*${item.impactedUsers}*` },
             { type: "mrkdwn", text: `*Signature:*\n\`${item.errorSignature}\`` }
           ]
         },
         {
           type: "section",
           text: { type: "mrkdwn", text: `*Diagnostic Message:*\n>${item.message}` }
         }
       ]
     };
     return { json: { incidentId: item.incidentId, severity: item.severity, dispatchPayload: blockKitPayload } };
     ```
2. **Formatter 1: P2 Major Standard Alert (`Code_BuildP2SlackCard`):**
   * From **Output 1**, add a **Code** node named `Code_BuildP2SlackCard`.
   * Formats standard dev alert for `#dev-alerts`.
3. **Formatter 2: P3 Minor Digest Staging (`Code_StageInDigestQueue`):**
   * From **Output 2**, add a **Code** node named `Code_StageInDigestQueue`.
   * Stages minor warnings for batch email delivery.

---

#### Step 7: Post to Slack Receiver (Native Slack Node or Zero-Blocker Mock)

##### 🟢 Approach A: Native Slack Node (`Slack_PostIncident`)
1. Search for **`Slack`** node (`n8n-nodes-base.slack`).
2. **Resource:** Select **`Message`**.
3. **Operation:** Select **`Post`**.
4. **Channel:** Enter `#critical-incidents` (or select from list).
5. **Blocks (JSON):** Toggle to **Expression (`fx`)**, enter: `={{ $json.dispatchPayload.blocks }}`.

##### ⚡ Approach B: Zero-Blocker HTTP Mock (`HTTP_PostToMockSlack`)
1. Connect both `Code_BuildP1BlockKit` and `Code_BuildP2SlackCard` into an **HTTP Request** node named `HTTP_PostToMockSlack`.
2. **Parameters Tab:**
   * **Method:** Select **`POST`**.
   * **URL:** Toggle to **Expression (`fx`)**, enter: `https://dummyjson.com/c/<your-id>` (or Postman Mock URL).
   * **Send Body:** Switch toggle to **`ON`**.
   * **Body Content Type:** Select **`JSON`**.
   * **Specify Body:** Select **`Using JSON`**.
   * **JSON:** Switch to **Expression (`fx`)** and enter:
     ```json
     ={{ $json.dispatchPayload }}
     ```
3. **Test Node Checkpoint:**
   * Click **Test step**. Verify HTTP status `200` confirmation from Slack receiver.

---

#### Step 8: Build Notification Audit Record (`Code_AuditNotificationDelivery`)

1. **Add Node & Converge Streams:**
   * Connect both `HTTP_PostToMockSlack` and `Code_StageInDigestQueue` into a **Code** node named `Code_AuditNotificationDelivery`.
2. **Configure Parameters (Parameters Tab):**
   * **Language:** Select **`JavaScript`**.
   * **Mode:** Select **`Run Once for Each Item`**.
   * **JavaScript Code:** Paste:
     ```javascript
     const resp = $input.item.json;
     return {
       json: {
         event: "NOTIFICATION_DISPATCHED",
         channel: resp.channel || "digest_queue",
         deliveryStatus: resp.ok || resp.digestStatus ? "DELIVERED" : "QUEUED",
         timestamp: new Date().toISOString()
       }
     };
     ```
3. **Test Node Checkpoint:**
   * Click **Test step**. Verify delivery audit is generated.

---
### 5. Node-by-Node Settings Blueprint

| Node ID | Node Name | Node Type | Critical Settings | Custom Expressions / Code |
| :--- | :--- | :--- | :--- | :--- |
| **N12-01** | `Manual_Trigger` | Manual Trigger | Trigger execution on demand | N/A |
| **N12-02** | `Code_SimulateIncidents`| Code | Run Once for All Items | Emits 4 incidents with duplicates |
| **N12-03** | `Code_EvaluateSeverityAndThrottle`| Code| Classify P1/P2/P3, 5-minute cooldown cache | Stateful throttling evaluator |
| **N12-04** | `IF_IsThrottled` | IF | Mode: Basic, Condition: `shouldAlert == true` | `{{ $json.shouldAlert }} == true` |
| **N12-05** | `Log_SuppressedAlert` | Code | Format audit log for suppressed storm alert | Suppressed log formatter |
| **N12-06** | `Switch_RouteBySeverity`| Switch | Mode: Rules, 3 rules: P1, P2, P3 | Rules: `P1_CRITICAL`, `P2_MAJOR`, `P3_MINOR` |
| **N12-07A** | `Code_BuildP1BlockKit` | Code | Slack Block Kit JSON construction with header, fields | P1 Block Kit payload builder |
| **N12-07B** | `Code_BuildP2SlackCard` | Code | Standard markdown Slack message for `#dev-alerts` | P2 payload builder |
| **N12-07C** | `Code_StageInDigestQueue`| Code| Enqueue minor alert into daily digest store | Digest queuing logic |
| **N12-08** | `HTTP_PostToMockSlack` | HTTP Request | POST to mock Slack receiver endpoint | Dynamic dispatch payload |
| **N12-09** | `Code_AuditNotificationDelivery`| Code| Emit final delivery confirmation | Final audit summary |

---

### 6. Verification Checkpoints & Testing Guide

#### Test 1: Full Throttling & Routing Verification
1. Ensure `Mock Communication Receiver` is active.
2. Click **Test Workflow** in `Topic 12`.
3. Verify the execution paths:
   * **`INC-8801` (P1 Critical)**:
     * Evaluated as `P1_CRITICAL` (impacted users > 100).
     * `shouldAlert: true`. Dispatches full Block Kit card to `#critical-incidents`.
   * **`INC-8802` (Duplicate Storm P1)**:
     * Identical signature `billing-service_DB_CONNECTION_TIMEOUT`.
     * `shouldAlert: false` $
ightarrow$ Diverts to `Log_SuppressedAlert` with reason `THROTTLED_COOLDOWN_ACTIVE`.
     * Prevents second redundant message to `#critical-incidents`.
   * **`INC-8803` (P2 Major)**:
     * Evaluated as `P2_MAJOR` (CPU overload in production).
     * Dispatches alert card to `#dev-alerts`.
   * **`INC-8804` (P3 Minor)**:
     * Evaluated as `P3_MINOR`.
     * Staged into `Code_StageInDigestQueue`; no live Slack messages sent.
4. Verify `Code_AuditNotificationDelivery` confirms all delivered notifications.

---

### 7. Production Risks & Mitigation Strategies

| Risk | Impact | Mitigation |
| :--- | :--- | :--- |
| **Static Data Memory Growth** | Massive variety of error signatures causes in-memory cache to grow unbounded. | Enforce TTL cleanup in `throttleCache` or offload to Redis with 5-minute key expiry. |
| **Slack Block Kit Syntax Errors** | Invalid JSON in `blocks` array causes Slack API to return HTTP 400. | Test Block Kit templates in Slack's official Block Kit Builder before deployment. |
| **Critical Alert Dropped During Cooldown** | Incident escalates in severity while still under initial cooldown window. | Invalidate cooldown if `impactedUsers` increases by more than 50%. |
