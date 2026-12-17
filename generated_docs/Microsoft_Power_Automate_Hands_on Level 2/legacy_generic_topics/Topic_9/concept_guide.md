# Concept Guide: Microsoft Power Automate Hands-On Course
## Level 2 - Topic 9: Build a Custom REST API Integration Workflow

---

### 1. Introduction

Modern enterprise systems rarely operate in isolation. They continuously exchange data with external platforms — CRM systems, ERP suites, government portals, and third-party SaaS services — through **REST APIs (Representational State Transfer Application Programming Interfaces)**. Power Automate's premium **HTTP connector** enables cloud flows to act as a first-class REST API client, sending authenticated requests, receiving JSON payloads, and driving downstream business logic — all without writing a single line of server-side code.

This guide explains the conceptual pillars behind secure API integration: authentication models, HTTP semantics, JSON parsing, retry resilience, and structured error handling — the same patterns used by professional integration engineers in enterprise environments.

---

### 2. REST APIs — Core Concepts

#### 2.1 What is a REST API?
A **REST API** is an architectural style for networked communication. It uses standard **HTTP methods** (verbs) to allow one system (client) to request resources from or send data to another system (server):

| HTTP Verb | Purpose | Power Automate Use |
| :--- | :--- | :--- |
| **GET** | Retrieve data | Fetch records from external systems |
| **POST** | Create new resources | Push new records to external APIs |
| **PUT / PATCH** | Update existing resources | Modify records in external systems |
| **DELETE** | Remove a resource | Archive or delete external data |

#### 2.2 HTTP Status Codes
Every HTTP response carries a **status code** indicating the outcome. Automation workflows must inspect these codes to distinguish success from failure:

| Range | Class | Common Codes | Meaning |
| :--- | :--- | :--- | :--- |
| `2xx` | Success | `200 OK`, `201 Created` | Request succeeded |
| `3xx` | Redirection | `301 Moved` | Endpoint has moved |
| `4xx` | Client Error | `400 Bad Request`, `401 Unauthorized`, `403 Forbidden`, `404 Not Found`, `429 Too Many Requests` | Request problem — fix the caller |
| `5xx` | Server Error | `500 Internal Server Error`, `503 Service Unavailable` | Server problem — retry later |

> **Key Rule**: `4xx` errors usually require a fix in the request (credentials, payload). `5xx` errors are candidates for **retry logic** since they are often transient.

#### 2.3 Request and Response Anatomy
An HTTP request consists of:
*   **URL / Endpoint**: The resource address (`https://api.example.com/v1/products`).
*   **Headers**: Metadata sent with the request, including authentication tokens (`Authorization`, `x-api-key`).
*   **Query Parameters**: Optional filters appended to the URL (`?page=1&limit=50`).
*   **Body**: Data payload for POST/PUT requests (usually JSON).

An HTTP response consists of:
*   **Status Code**: The success/failure code.
*   **Headers**: Server metadata (content type, rate limit remaining).
*   **Body**: The response payload — typically a JSON object or array.

---

### 3. API Authentication

Securing API access is non-negotiable in enterprise environments. Power Automate supports two common patterns:

#### 3.1 API Key Authentication
An **API Key** is a static secret string issued by the API provider and passed in every request. It identifies and authorizes the caller.

*   **Where to pass it**: Commonly in a request header.
    *   `x-api-key: <your-key>` (most common for custom APIs)
    *   `Authorization: ApiKey <your-key>` (some providers)
*   **Strengths**: Simple to implement, no token refresh cycle.
*   **Weaknesses**: If compromised, the key must be rotated immediately.

#### 3.2 OAuth 2.0 Authentication
**OAuth 2.0** is an industry-standard protocol for delegated authorization. Instead of sharing credentials, the client requests an **access token** from an **Authorization Server** and presents that token to the **Resource Server** (the API).

The most common flow for server-to-server integrations is the **Client Credentials Grant**:

```
Client → Authorization Server:  POST /token
                                 { client_id, client_secret, grant_type=client_credentials }
Authorization Server → Client:  { access_token, expires_in }
Client → Resource API:           GET /data
                                 Authorization: Bearer <access_token>
```

*   **Power Automate approach**: Use an HTTP POST action to fetch the token, store it in a variable, and pass it in subsequent HTTP request headers.

#### 3.3 Secure Credential Storage — Environment Variables
**Never hardcode API keys or secrets directly in flow action fields.** Power Automate provides **Environment Variables** (type = Secret) as the approved mechanism for storing sensitive values:

*   Created in the **Power Platform admin center** or the **Solutions** area.
*   Encrypted at rest and in transit.
*   Referenced in flows using the expression: `@{parameters('env_APIKey')}`.
*   Values are masked in run history logs — they appear as `***` rather than the actual string.

> **Security Best Practice**: Store API credentials in Environment Variables. This ensures credentials are centrally managed, auditable, and rotatable without editing the flow definition.

---

### 4. The HTTP Connector in Power Automate

The **HTTP** connector (premium) is the core action for calling external REST APIs directly from a cloud flow.

#### 4.1 Key Configuration Fields

| Field | Description | Example |
| :--- | :--- | :--- |
| **Method** | HTTP verb | `GET` |
| **URI** | The API endpoint URL | `https://jsonplaceholder.typicode.com/posts` |
| **Headers** | Key-value pairs for request headers | `x-api-key: @{parameters('env_APIKey')}` |
| **Queries** | URL query string parameters | `page=1`, `limit=100` |
| **Body** | JSON payload for POST/PUT | `{"name": "Example"}` |
| **Authentication** | Built-in auth types (None, Basic, OAuth, etc.) | `None` (for header-based API Key) |

#### 4.2 Retry Policy
The HTTP action provides a built-in **retry policy** to handle transient failures:

| Policy Type | Behavior |
| :--- | :--- |
| **Default** | Retries 4 times with exponential back-off (Power Automate managed) |
| **None** | No retries; the action fails immediately on error |
| **Fixed Interval** | Retries a specified number of times with a constant delay between attempts |
| **Exponential Interval** | Retries with increasing delays (best for rate-limited APIs) |

**Recommended enterprise setting**: Fixed Interval, Count: `3`, Interval: `PT60S` (60 seconds). This absorbs brief API outages while preventing indefinite loops.

---

### 5. Parsing JSON Responses

#### 5.1 Why Parsing Matters
When the HTTP action returns a response, the **body** arrives as a raw string — not a typed object. Without parsing, expressions like `body('HTTP')?['title']` may return `null` or fail. The **Parse JSON** action converts the raw string into a structured schema that Power Automate can traverse with strongly-typed dynamic content tokens.

#### 5.2 Parse JSON — How It Works
1.  **Input**: The `Body` output of the HTTP action (`body('HTTP')`).
2.  **Schema**: A JSON schema that describes the shape of the response (object, array, field types).
3.  **Output**: Typed dynamic content tokens for every field in the schema (e.g., `id`, `title`, `body`, `userId`).

**Schema generation shortcut**: Paste a sample API response into the **"Use sample payload to generate schema"** option — Power Automate auto-generates the schema instantly.

#### 5.3 Handling JSON Arrays vs. Objects
| Response Shape | Power Automate Handling |
| :--- | :--- |
| **Single object** `{ "id": 1, "name": "..." }` | Parse JSON → access tokens directly |
| **Array of objects** `[{ "id": 1 }, { "id": 2 }]` | Parse JSON → Apply to each → process each item |

---

### 6. Iterating Over API Records

When an API returns an **array** of records, use **Apply to each** to process every item individually:

```
[Trigger: Recurrence]
  → [HTTP: GET /posts]
    → [Parse JSON: Body]
      → [Apply to each: item from Parse JSON]
          → [SharePoint: Create item]
```

Inside the **Apply to each** loop, dynamic content tokens from the **Parse JSON** action refer to the **current item** in the iteration — enabling field-level mapping to SharePoint columns.

---

### 7. Error Handling Architecture

Enterprise API integrations must handle failures gracefully. Power Automate provides two complementary mechanisms:

#### 7.1 Configure Run-After
By default, each action only runs if the previous action **Succeeded**. **Configure run-after** allows an action to also run when the previous action **Failed**, **Timed out**, or was **Skipped**. This is the foundation of exception handling in cloud flows.

**Pattern**:
```
[HTTP Action]
  ├── [On: Succeeded] → [Parse JSON] → [Apply to each] → [Insert to SharePoint]
  └── [On: Failed]    → [Condition: Check status code]
                              ├── [Append to file: api_errors.txt]
                              └── [Send failure email]
```

#### 7.2 Status Code Inspection
After an HTTP action fails, the status code is accessible via:
```
outputs('HTTP')?['statusCode']
```
Use a **Condition** or **Switch** card to branch on specific codes:
*   `401` / `403` → Authentication failure → alert the admin immediately.
*   `429` → Rate limit exceeded → log and increase retry interval.
*   `5xx` → Server error → log and let retry policy handle it.

#### 7.3 Error Log Structure
Append structured error entries to an OneDrive text file using the **Append to file** action (OneDrive connector). A consistent format aids rapid diagnosis:
```
[2026-07-28T10:30:00Z] | Status: 503 | Endpoint: /posts | Message: Service Unavailable
```

---

### 8. Workflow Architecture Diagram

```
┌────────────────────────────────────────────────────────┐
│              Recurrence Trigger (Every 1 Hour)         │
└────────────────────────┬───────────────────────────────┘
                         │
                         ▼
┌────────────────────────────────────────────────────────┐
│   Initialize Variable: APIKey (from Environment Var)   │
└────────────────────────┬───────────────────────────────┘
                         │
                         ▼
┌────────────────────────────────────────────────────────┐
│   HTTP GET: https://jsonplaceholder.typicode.com/posts  │
│   Headers: x-api-key: [APIKey]                         │
│   Retry Policy: Fixed, 3 retries, 60s interval         │
└──────────┬─────────────────────────┬───────────────────┘
           │ Success                  │ Failed
           ▼                          ▼
┌──────────────────┐     ┌──────────────────────────────┐
│   Parse JSON     │     │  Condition: Status Code Check │
│   (Response Body)│     │  - Append to api_errors.txt  │
└────────┬─────────┘     │  - Send failure email        │
         │               └──────────────────────────────┘
         ▼
┌─────────────────────────────────────┐
│   Apply to each (parsed records)    │
│   └─ SharePoint: Create item        │
│      in APIRecords list             │
└────────────────────┬────────────────┘
                     │
                     ▼
┌────────────────────────────────────┐
│   Send summary email               │
│   Subject: API Sync Completed      │
│   Body: Record count + timestamp   │
└────────────────────────────────────┘
```

---

### 9. Key Concepts Summary

| Concept | Tool / Feature | Purpose |
| :--- | :--- | :--- |
| REST API Call | HTTP connector (Premium) | Execute authenticated GET/POST requests |
| API Key Security | Environment Variables (Secret) | Store credentials without hardcoding |
| OAuth 2.0 Token | HTTP POST + Variable | Fetch and reuse bearer tokens |
| JSON Parsing | Parse JSON action | Convert response string to typed tokens |
| Record Iteration | Apply to each | Loop over array response items |
| Retry Logic | HTTP Retry Policy | Absorb transient API failures |
| Error Handling | Configure run-after + Condition | Detect and route failures |
| Error Logging | OneDrive Append to file | Persist audit trail of failures |

---

### 10. References
*   [HTTP Connector Reference – Power Automate](https://learn.microsoft.com/en-us/connectors/http/)
*   [Configure Retry Policy for HTTP Action](https://learn.microsoft.com/en-us/power-automate/fix-flow-failures#configure-retry-policy)
*   [Environment Variables in Power Platform](https://learn.microsoft.com/en-us/power-apps/maker/data-platform/environmentvariables)
*   [Parse JSON Action – Power Automate](https://learn.microsoft.com/en-us/power-automate/data-operations#parse-json)
*   [Configure run-after error handling](https://learn.microsoft.com/en-us/power-automate/error-handling#configure-run-after)
*   [OAuth 2.0 Client Credentials Flow](https://learn.microsoft.com/en-us/azure/active-directory/develop/v2-oauth2-client-creds-grant-flow)
