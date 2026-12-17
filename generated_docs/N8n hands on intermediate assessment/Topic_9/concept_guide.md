# Concept Guide: N8N Hands-On Intermediate Assessment
## Topic 9: Webhooks & Event-Driven Architectures

### 🗺️ Document Navigation
**Concept Guide** | [Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_9/requirement_document.md) | [Step-by-Step Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_9/implementation_plan.md) | [Test Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_9/test_plan.md)

---

### 1. The Event-Driven Paradigm

Traditional automations rely on **polling**—periodically querying an API (e.g. every 5 minutes: *"Are there new orders?"*). Polling wastes server resources and introduces latency.

In contrast, **Webhooks** enable event-driven architectures: the source system immediately pushes an HTTP POST request to your n8n workflow the millisecond an event occurs.

---

### 2. Cryptographic Security with HMAC-SHA256

Because webhooks listen on publicly reachable URLs, anyone on the internet can send POST requests to your endpoint. Without authentication, attackers can inject fake invoices or alter user accounts.

To secure webhooks, enterprise platforms (GitHub, Stripe, Shopify) utilize **Hash-based Message Authentication Codes (HMAC)**:

```text
[Sender System]                                                   [n8n Workflow]
      │                                                                  │
Hash(Raw Payload + Secret) ──> [X-Hub-Signature-256 Header] ──> Calculate Hash(Received Payload + Secret)
                                                                         │
                                                                   Signatures Match?
                                                                 ┌───────┴───────┐
                                                                 ▼ Yes           ▼ No
                                                             [HTTP 202]      [HTTP 401]
```

1. **Shared Secret:** Known only to the sender and n8n.
2. **Signature Header:** The sender hashes the request body with the secret using SHA-256 and attaches it as `X-Hub-Signature-256: sha256=<hex_digest>`.
3. **Verification:** n8n recomputes the hash using the identical secret and compares the two strings using timing-safe comparisons.

---

### 3. Immediate Acknowledgment vs. Background Processing

Webhook providers typically enforce strict response timeouts (e.g., Stripe requires a response within 10 seconds, Shopify within 5 seconds). If your n8n workflow takes 15 seconds to update databases and call third-party APIs:
* The sender marks the delivery as failed.
* The sender initiates retry storms, bombarding your endpoint with duplicate webhooks.

**Best Practice:** Return HTTP 202 Accepted immediately using the **Respond to Webhook** node, then continue processing downstream event branches asynchronously.

> [!NOTE]
> **Key Takeaways**
> * Always verify cryptographic HMAC signatures before trusting webhook data.
> * Acknowledge webhooks immediately with HTTP 200 or 202 to avoid sender timeout retries.
> * Fan out events to distinct sub-handlers using a Switch node based on `event.type`.
