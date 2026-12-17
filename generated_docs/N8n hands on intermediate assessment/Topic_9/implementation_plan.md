# Implementation Plan: N8N Hands-On Intermediate Assessment
## Topic 9: Webhooks & Event-Driven Architectures

### 🗺️ Document Navigation
[Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_9/concept_guide.md) | [Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_9/requirement_document.md) | **Step-by-Step Implementation Plan** | [Test Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_9/test_plan.md)

---

### 1. Objective
Build a cryptographically secure, event-driven webhook intake pipeline in n8n. The workflow ingests inbound events, verifies HMAC-SHA256 payload signatures against a shared secret, rejects invalid or forged requests with HTTP 401, immediately acknowledges authentic events with HTTP 202, and dynamically routes events down specialized processing branches based on the event category.

---

### 2. Canvas Architecture Overview

```mermaid
graph TD
    A["Node 1: Webhook_InboundEvents<br/>(POST /v1/events/inbound, Response: Via Node)"] --> B["Node 2: Code_VerifyHMACSignature<br/>(Compute crypto.createHmac)"]
    B --> C{"Node 3: IF_IsSignatureValid<br/>(isAuthentic == true?)"}
    
    C -->|No: Tampered / Forged| D["Node 4: Resp_401Unauthorized<br/>(HTTP 401 Response)"]
    D --> D2["Node 5: Log_SecurityIncident<br/>(Log Unauthorized Breach Attempt)"]
    
    C -->|Yes: Authentic| E["Node 6: Resp_202Accepted<br/>(HTTP 202 Response to Sender)"]
    E --> F{"Node 7: Switch_RouteEventType<br/>(user.created, invoice.paid, order.cancelled)"}
    
    F -->|Output 0: user.created| G0["Node 8A: Code_ProcessUserCreated<br/>(Provision User Account)"]
    F -->|Output 1: invoice.paid| G1["Node 8B: Code_ProcessInvoicePaid<br/>(Update Ledger Status)"]
    F -->|Output 2: order.cancelled| G2["Node 8C: Code_ProcessOrderCancelled<br/>(Initiate Stock Restock)"]
    F -->|Fallback: Unhandled| G3["Node 8D: Log_UnhandledEvent<br/>(Log Unknown Event Type)"]
    
    G0 --> H["Node 9: Code_AuditTrail<br/>(Persist Event to Audit Store)"]
    G1 --> H
    G2 --> H
```

---

### 3. Prerequisites & Environment Setup

- [ ] n8n instance version 1.0.0 or higher.
- [ ] Node.js runtime with standard built-in `crypto` module (available by default in n8n Code nodes).
- [ ] Postman, curl, or Python script for generating test signatures.

---

### 4. Step-by-Step Practical Build Guide

#### Step 1: Configure Inbound Webhook Listener (`Webhook_InboundEvents`)

1. **Create Workflow:**
   * In your n8n dashboard, click **+ Add workflow** in the top-right corner.
   * Rename to: `Topic 9 - Webhooks & Event-Driven Architectures`.
2. **Add Webhook Node to Canvas:**
   * Click **+ Add first step...**, search for **`Webhook`**, and place it.
   * Rename to: `Webhook_InboundEvents`.
3. **Configure Parameters (Parameters Tab):**
   * **HTTP Method:** Select **`POST`**.
   * **Path:** Enter `v1/events` (Mode: **Fixed**).
   * **Authentication:** Select **`None`** (signature will be cryptographically verified in code).
   * **Response Mode:** Click dropdown and select **`Using 'Respond to Webhook' Node`** (Critical for async 202 ACK / 401 rejection).
4. **Test Node Checkpoint:**
   * Click **Listen for test event**.
   * From terminal or Postman, send a POST request with headers `x-signature-sha256: ...` and body `{"event": "user.created", "userId": "USR-101"}`.
   * Verify the webhook captures headers and body into `$json.headers` and `$json.body`.

---

#### Step 2: Implement Cryptographic Signature Verification (`Code_VerifyHMACSignature`)

1. **Add Node to Canvas:**
   * Hover over the right connector handle of `Webhook_InboundEvents`, click **`+`**, search for **`Code`**, and add the node.
   * Rename to: `Code_VerifyHMACSignature`.
2. **Configure Parameters (Parameters Tab):**
   * **Language:** Select **`JavaScript`**.
   * **Mode:** Select **`Run Once for Each Item`**.
   * **JavaScript Code:** Paste the timing-safe HMAC verification script:
     ```javascript
     const crypto = require('crypto');

     const headers = $input.item.json.headers || {};
     const body = $input.item.json.body || {};
     const rawBodyString = JSON.stringify(body);

     const receivedSignature = String(headers['x-signature-sha256'] || '').trim();
     const secretKey = 'shared_enterprise_webhook_secret_key';

     // Compute expected HMAC SHA-256 signature
     const hmac = crypto.createHmac('sha256', secretKey);
     hmac.update(rawBodyString);
     const expectedSignature = 'sha256=' + hmac.digest('hex');

     let isValid = false;
     try {
       // Timing-safe equal prevents side-channel timing attacks
       if (receivedSignature && expectedSignature) {
         const bufA = Buffer.from(receivedSignature);
         const bufB = Buffer.from(expectedSignature);
         if (bufA.length === bufB.length) {
           isValid = crypto.timingSafeEqual(bufA, bufB);
         }
       }
     } catch (err) {
       isValid = false;
     }

     return {
       json: {
         isValidSignature: isValid,
         event: body.event || "unknown.event",
         payload: body,
         receivedSignature: receivedSignature,
         verifiedAt: new Date().toISOString()
       }
     };
     ```
3. **Test Node Checkpoint:**
   * Click **Test step**. Verify `isValidSignature` boolean flag.

---

#### Step 3: Add Security Gate (`IF_IsSignatureValid`)

1. **Add Node to Canvas:**
   * From `Code_VerifyHMACSignature`, click **`+`**, search for **`If`**, and select the **If** node.
   * Rename to: `IF_IsSignatureValid`.
2. **Configure Parameters (Parameters Tab):**
   * Click **Add Condition**.
   * **Value 1:** Switch toggle to **Expression (`fx`)** and enter:
     ```javascript
     ={{ $json.isValidSignature }}
     ```
   * **Operation:** Select **`Boolean`** $ightarrow$ **`Equal`**.
   * **Value 2:** Switch to **Expression (`fx`)** and enter `{{ true }}`.
3. **Test Node Checkpoint:**
   * Click **Test step**. Authenticated calls route to `true` (top), untrusted/tampered calls route to `false` (bottom).

---

#### Step 4: Handle Unauthorized Requests (`Resp_401Unauthorized`)

1. **Add Node to Canvas (False Branch):**
   * Click the **false (bottom) output handle** of `IF_IsSignatureValid`, click **`+`**, search for **`Respond to Webhook`**, and add the node.
   * Rename to: `Resp_401Unauthorized`.
2. **Configure Parameters (Parameters Tab):**
   * **Respond With:** Select **`JSON`**.
   * **Response Code:** Enter `401`.
   * **Response Body:** Enter:
     ```json
     {
       "error": "Unauthorized",
       "message": "Invalid HMAC-SHA256 signature token"
     }
     ```
3. **Test Node Checkpoint:**
   * Click **Test step**. Verify caller receives immediate HTTP 401 response and flow terminates.

---

#### Step 5: Acknowledge Authentic Requests Immediately (`Resp_202Accepted`)

1. **Add Node to Canvas (True Branch):**
   * Click the **true (top) output handle** of `IF_IsSignatureValid`, click **`+`**, search for **`Respond to Webhook`**, and add the node.
   * Rename to: `Resp_202Accepted`.
2. **Configure Parameters (Parameters Tab):**
   * **Respond With:** Select **`JSON`**.
   * **Response Code:** Enter `202`.
   * **Response Body:** Enter:
     ```json
     {
       "status": "ACCEPTED",
       "message": "Webhook verified and queued for asynchronous execution"
     }
     ```
3. **Test Node Checkpoint:**
   * Click **Test step**. Caller receives instant HTTP 202 ACK under 50ms, while downstream processing continues!

---

#### Step 6: Route by Event Type (`Switch_RouteEventType`)

1. **Add Node to Canvas:**
   * From `Resp_202Accepted`, click **`+`**, search for **`Switch`**, and select the **Switch** node.
   * Rename to: `Switch_RouteEventType`.
2. **Configure Parameters (Parameters Tab):**
   * **Mode:** Select **`Rules`**.
   * Configure event routing rules:
     * **Rule 0 (Output 0):** Value 1: `={{ $json.event }}` | Operation: `Equal` | Value 2: `user.created`
     * **Rule 1 (Output 1):** Value 1: `={{ $json.event }}` | Operation: `Equal` | Value 2: `invoice.paid`
     * **Rule 2 (Output 2):** Value 1: `={{ $json.event }}` | Operation: `Equal` | Value 2: `order.cancelled`
   * **Fallback Output:** Under Options, toggle **Fallback Output** to **`ON`** (Output 3).
3. **Test Node Checkpoint:**
   * Click **Test step**.

---

#### Step 7: Configure Event Handlers

1. **Handler 0 (`user.created`):**
   * From **Output 0**, add a **Code** node named `Code_HandleUserCreated`.
   * Return: `{ json: { status: "PROVISIONED_USER", userId: $json.payload.userId } }`.
2. **Handler 1 (`invoice.paid`):**
   * From **Output 1**, add a **Code** node named `Code_HandleInvoicePaid`.
   * Return: `{ json: { status: "LEDGER_UPDATED", invoiceId: $json.payload.invoiceId } }`.
3. **Handler 2 (`order.cancelled`):**
   * From **Output 2**, add a **Code** node named `Code_HandleOrderCancelled`.
   * Return: `{ json: { status: "INVENTORY_RESTOCKED", orderId: $json.payload.orderId } }`.
4. **Handler 3 (Fallback Unhandled):**
   * From **Output 3 (Fallback)**, add a **Code** node named `Code_HandleUnknownEvent`.
   * Return: `{ json: { status: "LOGGED_UNKNOWN_EVENT", event: $json.event } }`.

---

#### Step 8: Build Central Audit Trail (`Code_AuditTrail`)

1. **Add Node & Converge Handlers:**
   * Connect all 4 event handlers into a single **Code** node named `Code_AuditTrail`.
2. **Configure Parameters (Parameters Tab):**
   * **Language:** Select **`JavaScript`**.
   * **Mode:** Select **`Run Once for Each Item`**.
   * **JavaScript Code:** Paste:
     ```javascript
     const result = $input.item.json;
     return {
       json: {
         auditLogId: "AUDIT-" + Math.random().toString(36).substring(2, 9),
         eventHandled: result.status,
         executionOutcome: "SUCCESS",
         recordedAt: new Date().toISOString()
       }
     };
     ```
3. **Test Node Checkpoint:**
   * Click **Test step**. Verify comprehensive audit entry is persisted.

---
### 5. Node-by-Node Settings Blueprint

| Node ID | Node Name | Node Type | Critical Settings | Custom Expressions / Code |
| :--- | :--- | :--- | :--- | :--- |
| **N9-01** | `Webhook_InboundEvents` | Webhook | POST `/v1/events/inbound`, Mode: Via Node, Raw Body: ON | Inbound event listener |
| **N9-02** | `Code_VerifyHMACSignature`| Code | Cryptographic HMAC-SHA256 signature verification | Native `crypto.createHmac` logic |
| **N9-03** | `IF_IsSignatureValid` | IF | Mode: Basic, Condition: `isAuthentic == true` | `{{ $json.isAuthentic }} == true` |
| **N9-04** | `Resp_401Unauthorized` | Respond to Webhook | Code: 401 Unauthorized | Rejection JSON payload |
| **N9-05** | `Log_SecurityIncident` | Code | Format security incident log | Log breach attempt |
| **N9-06** | `Resp_202Accepted` | Respond to Webhook | Code: 202 Accepted | Acknowledgment JSON payload |
| **N9-07** | `Switch_RouteEventType`| Switch | Mode: Rules, 3 rules + Fallback | Routes by `eventType` |
| **N9-08A** | `Code_ProcessUserCreated`| Code | User provisioning logic | Account setup record |
| **N9-08B** | `Code_ProcessInvoicePaid`| Code | Financial invoice settlement logic | Payment confirmation record |
| **N9-08C** | `Code_ProcessOrderCancelled`| Code| Inventory restock logic | Restock order record |
| **N9-08D** | `Log_UnhandledEvent` | Code | Log unhandled event type | Diagnostic log |
| **N9-09** | `Code_AuditTrail` | Code | Standardized event archiving object | Master audit log entry |

---

### 6. Verification Checkpoints & Testing Guide

#### Test 1: Generate Valid Test Webhook via Python or cURL
To generate the exact HMAC signature for testing:
```bash
# 1. Define payload
PAYLOAD='{"eventId":"evt_101","eventType":"invoice.paid","data":{"invoiceId":"INV-9021","amount":1250.00}}'
SECRET="webhook_secret_key_prod_2026"

# 2. Compute SHA-256 HMAC (on Linux/macOS)
SIG=$(echo -n "$PAYLOAD" | openssl dgst -sha256 -hmac "$SECRET" | sed 's/^.* //')

# 3. Dispatch POST request
curl -X POST https://n8n.tayanasolutions.com/webhook/v1/events/inbound   -H "Content-Type: application/json"   -H "X-Hub-Signature-256: sha256=$SIG"   -d "$PAYLOAD"
```
* **Expected Result**: Immediate HTTP 202 Accepted with body `{"status": "ACCEPTED", "eventId": "evt_101"}`. Canvas routes down `Code_ProcessInvoicePaid` and archives to `Code_AuditTrail`.

#### Test 2: Forged / Tampered Payload Rejection
Send request with an altered or incorrect signature:
```bash
curl -X POST https://n8n.tayanasolutions.com/webhook/v1/events/inbound   -H "Content-Type: application/json"   -H "X-Hub-Signature-256: sha256=bad_forged_hash_value"   -d '{"eventId":"evt_hack","eventType":"invoice.paid","data":{"amount":999999}}'
```
* **Expected Result**: Immediate HTTP 401 Unauthorized. Flow routes to `Log_SecurityIncident`; no business logic is executed.

---

### 7. Production Risks & Mitigation Strategies

| Risk | Impact | Mitigation |
| :--- | :--- | :--- |
| **Replay Attacks** | An attacker intercepts a valid signature and resends it repeatedly. | Include a timestamp in payload (`eventTimestamp`); reject requests older than 300 seconds. |
| **Timing Attacks on Signatures** | Attacker infers characters of secret by measuring hash comparison response times. | Always use `crypto.timingSafeEqual` rather than standard `===` string equality. |
| **Raw Body Formatting Drift** | JSON serialization nuances (spacing, key order) cause hash verification mismatch. | Always verify signature against the raw unparsed HTTP body buffer (`item.rawBody`). |
