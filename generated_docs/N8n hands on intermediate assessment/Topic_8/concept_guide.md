# Concept Guide: N8N Hands-On Intermediate Assessment
## Topic 8: Detecting API Failures & Reliable Error Management

### 🗺️ Document Navigation
**Concept Guide** | [Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_8/requirement_document.md) | [Step-by-Step Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_8/implementation_plan.md) | [Test Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/N8n%20hands%20on%20intermediate%20assessment/Topic_8/test_plan.md)

---

### 1. The Anatomy of API Failures

In distributed cloud environments, external services fail in predictable patterns. A resilient automation pipeline must differentiate between **client errors**, **transient network issues**, and **fatal server outages**:

| Status Code | Meaning | Recovery Strategy |
| :--- | :--- | :--- |
| **400 Bad Request** | Malformed request body / invalid syntax | Do NOT retry; quarantine and notify developer |
| **401 / 403** | Expired or invalid credentials | Refresh token or alert security team |
| **404 Not Found** | Specific resource does not exist | Log missing resource; route to creation path |
| **429 Too Many Requests**| Rate limit exceeded | Inspect `Retry-After` header, pause, and retry |
| **500 / 502 / 503 / 504**| Remote server crashed or gateway timeout | Retry with exponential backoff or failover to secondary provider |

---

### 2. Fault Isolation with "Continue On Fail"

By default, an HTTP 4xx or 5xx error in n8n immediately stops the workflow with an execution error. Enabling **Continue On Fail** allows the node to output an error object instead of halting:

```text
[HTTP Request Node (Continue On Fail: ON)]
                    │
                    ▼
     [Code: Classify Status Code]
                    │
   ┌────────────────┼────────────────┬────────────────┐
   ▼ 200            ▼ 404            ▼ 429            ▼ 503
[Success]     [Quarantine]       [Wait & Retry]   [Failover to Backup]
```

---

### 3. The Secondary Gateway Failover Pattern

For mission-critical workflows (e.g. payment processing, critical SMS dispatch, inventory reservation), relying on a single vendor represents a single point of failure (SPOF).
* **Primary Service:** Queried first.
* **Health Evaluation:** If status code is $\ge$ 500 or timeout occurs, the item is redirected to a **Secondary Fallback Provider**.
* **Circuit Breaker:** If the primary service fails continuously, all subsequent requests can be shunted directly to the secondary provider until health is restored.

> [!NOTE]
> **Key Takeaways**
> * Never let external HTTP errors blindly crash workflows; isolate failures with `Continue On Fail`.
> * Always read the `Retry-After` header on HTTP 429 responses to respect upstream throttling windows.
> * Implement multi-provider failover for critical business pathways.
