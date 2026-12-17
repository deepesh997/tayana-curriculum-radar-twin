# Concept Guide: N8N Hands-On Intermediate Assessment
## Topic 7: API Integration Patterns & Authentication Methods

### 🗺️ Document Navigation
**Concept Guide** | [Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_7/requirement_document.md) | [Step-by-Step Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_7/implementation_plan.md) | [Test Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_7/test_plan.md)

---

### 1. The Spectrum of API Authentication

When communicating with external APIs, automation engines must prove their identity. Enterprise APIs primarily utilize three distinct patterns:

| Pattern | Mechanism | Best Used For | Security Trade-off |
| :--- | :--- | :--- | :--- |
| **API Key** | Static string in header (`X-API-Key`) or query parameter | Simple microservices, internal gateways | Long-lived; requires manual rotation if leaked |
| **Bearer Token (JWT)** | Signed, time-limited token in `Authorization: Bearer <token>` | REST APIs, microservice auth | Short-lived (15-60 min); requires periodic refresh |
| **OAuth2 Client Credentials**| Machine-to-machine exchange of Client ID + Secret for access token | Enterprise platforms (Salesforce, Google, Azure) | High security; automated token lifecycle management |

---

### 2. Managing the Token Lifecycle in n8n

The biggest failure point in API automations is **expired access tokens**. If a workflow caches a token without checking expiration, downstream requests crash with **HTTP 401 Unauthorized**.

```text
[Check Token in Static Data] ──> Has Token & (Expiry - Now > 60s)?
                                         │
                 ┌───────────────────────┴───────────────────────┐
                 ▼ Yes                                           ▼ No / Expired
        [Use Existing Token]                           [POST /oauth/token to Refresh]
                 │                                               │
                 └───────────────> [Execute API Call] <──────────┘
```

#### 2.1 Implementing In-Workflow Token Auto-Refresh
1. **Cache Storage:** Store `accessToken` and `expiresAt` in n8n's workflow static data.
2. **Proactive Evaluation:** Before making an API call, verify if `expiresAt < Date.now() + 60000` (buffer window).
3. **Reactive Re-Authentication:** If an HTTP call returns 401, trigger an emergency token renewal and retry once.

> [!NOTE]
> **Key Takeaways**
> * Never hardcode API keys or secrets in plain-text inside node expression boxes.
> * Always include a safety buffer (e.g. 60 seconds) when evaluating token expiry to prevent mid-flight token expiration.
> * Use n8n's native Credential store to ensure secrets are encrypted at rest with `N8N_ENCRYPTION_KEY`.
