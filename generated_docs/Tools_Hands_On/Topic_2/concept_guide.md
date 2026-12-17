# Concept Guide: Tools Hands-On Course
## Topic 2: Slack Integration (Team Notifications & Interactive Workflows)

### 🗺️ Document Navigation
[Requirement Document](file:///c:/Users/Deepesh/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_2/requirement_document.md) | **Concept Guide** | [Step-by-Step Implementation Plan](file:///c:/Users/Deepesh/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_2/implementation_plan.md) | [Test Plan](file:///c:/Users/Deepesh/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_2/test_plan.md)

---

This concept guide explores the technical architecture of Slack app integrations, focusing on authentication tokens, Block Kit interactive layouts, callback validation, request signature verification, and event subscription models.

---

### 1. Slack App Security & Authentication
Slack integrations connect to workspaces using credentials configured on the Slack API Developer Portal.

#### 1.1 Token Categories
*   **Bot User OAuth Token (`xoxb-...`):** Used to perform API requests on behalf of the bot user. This is the main token used for sending messages, joining channels, and reading meta-information.
*   **App-Level Token (`xapp-...`):** Used to manage application-level settings or establish Socket Mode links.
*   **Signing Secret:** A unique hash value used to verify that incoming webhook requests received on your server originate from Slack and not an external attacker.

#### 1.2 Signature Verification Protocol
To secure your webhook routes, you should validate Slack's request signature using your app’s Signing Secret. Slack passes two critical headers with every callback:
1.  `X-Slack-Request-Timestamp`: The epoch time when the request was dispatched.
2.  `X-Slack-Signature`: The signature calculated by Slack.

**Verification Formula:**
1.  Reject requests where the timestamp is older than 5 minutes to prevent replay attacks.
2.  Concatenate the version string (`v0`), the timestamp, and the raw request body separated by colons:
    ```text
    sig_basestring = 'v0:' + timestamp + ':' + raw_body
    ```
3.  Compute the HMAC-SHA256 hash of `sig_basestring` using your application’s Signing Secret as the key.
4.  Prefix the computed hexadecimal string with `v0=`.
5.  Perform a constant-time comparison between your computed signature and the value in the `X-Slack-Signature` header.

---

### 2. Slack Block Kit Architecture
**Block Kit** is Slack’s native framework for constructing structured UI messages. Rather than sending simple markdown strings, Block Kit lets you organize contents using an array of layout blocks.

```mermaid
graph TD
    Message[Slack Message Payload] --> Blocks[blocks array]
    Blocks --> B1[Section Block: text, fields]
    Blocks --> B2[Actions Block: interactive elements]
    Blocks --> B3[Context Block: images, small text]
    B2 --> E1[Button: action_id, value, style]
    B2 --> E2[DatePicker: action_id]
```

#### 2.1 Standard Block Kit Payload Example
Below is the JSON schema of a Block Kit card presenting an approval prompt:

```json
{
  "channel": "C12345678",
  "text": "New lead approval request",
  "blocks": [
    {
      "type": "section",
      "text": {
        "type": "mrkdwn",
        "text": "*New Lead Registered:*\n*Name:* John Doe\n*Email:* john@example.com"
      }
    },
    {
      "type": "actions",
      "elements": [
        {
          "type": "button",
          "text": {
            "type": "plain_text",
            "text": "Approve"
          },
          "style": "primary",
          "action_id": "approve_lead",
          "value": "lead_99988"
        },
        {
          "type": "button",
          "text": {
            "type": "plain_text",
            "text": "Reject"
          },
          "style": "danger",
          "action_id": "reject_lead",
          "value": "lead_99988"
        }
      ]
    }
  ]
}
```

*   `action_id`: Acts as the unique identifier for the interactive component click.
*   `value`: The parameters sent back to the webhook handler when the button is clicked.

---

### 3. Events API Challenge Handshake
When you configure the **Events API** or webhooks in Slack, Slack requires your server endpoint to confirm ownership before activating the URL.

```mermaid
sequenceDiagram
    Slack Dashboard->>Your Webhook: POST { "type": "url_verification", "challenge": "xyz123", ... }
    Note over Your Webhook: Extract challenge parameter
    Your Webhook-->>Slack Dashboard: HTTP 200 OK with body: "xyz123" (text/plain)
```

If your handler fails to return the raw `challenge` string within 3 seconds, Slack will reject the URL configuration.

---

### 4. Slash Commands and Response URL Limitations
Slash Commands (e.g. `/agent-ask`) let users initiate actions directly from Slack's command prompt.

*   **Slash Command Payload:** When a user types a command, Slack sends a POST request formatted as `application/x-www-form-urlencoded` containing:
    *   `command`: The slash command typed (e.g., `/agent-ask`).
    *   `text`: The arguments typed after the command.
    *   `user_id`: The ID of the user executing the command.
    *   `response_url`: A temporary webhook URL used to publish delayed responses.
*   **The 3000ms Timeout:** Your server must respond with an HTTP `200 OK` (either empty or with a message) within **3 seconds (3000ms)**. If your automation script or LLM takes longer to process, you must:
    1.  Immediately return an HTTP `200` response confirming receipt (e.g. `"Analyzing your query..."`).
    2.  Process the query asynchronously.
    3.  Send a POST request containing the final answer payload to the provided `response_url`. The `response_url` remains valid for up to 30 minutes.
