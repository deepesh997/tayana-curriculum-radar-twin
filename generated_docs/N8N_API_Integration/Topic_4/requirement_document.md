# Requirement Document: N8N Hands-On API Integration Course
## Topic 4: API Authentication and Security

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 4 - API Authentication and Security |
| **Course** | N8N - Hands On API Integration Course |
| **Target Audience** | Trainee / Employee |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | June 27, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The main objective of this learning module is to teach trainees and employees how to configure secure API authentication methods within n8n workflows. Trainees will gain conceptual and hands-on understanding of different authentication protocols (Basic Auth, API Keys, Bearer Tokens, OAuth 2.0, and JWT signatures). They will learn to manage credentials securely within n8n, configure query and header-based auth, execute the OAuth 2.0 consent flow, and decode JSON Web Tokens (JWT).

#### 2.2 Learning Scope
*   **In Scope:**
    *   Creating, saving, and managing reusable, encrypted credentials in the n8n dashboard interface.
    *   Implementing Basic Authentication (transmitting Base64-encoded username and password credentials).
    *   Configuring API Key authentication via request headers (e.g. `X-API-Key: value`) or URL query parameters (e.g. `?api_key=value`).
    *   Implementing Bearer Token authorization (formatting `Authorization: Bearer <token>` header).
    *   Configuring OAuth 2.0 integrations in n8n:
        *   Retrieving client credentials (Client ID and Client Secret) from external providers.
        *   Setting n8n Redirect URLs in the developer console.
        *   Configuring Authorization and Access Token URLs.
        *   Managing scopes and executing the OAuth 2.0 authorization code flow.
        *   Understanding how n8n automatically handles token expiration and refresh flows using refresh tokens.
    *   Analyzing JSON Web Tokens (JWT): structure of Header, Payload, and Signature, and verifying token validity.
*   **Out of Scope:**
    *   Building a custom OAuth 2.0 authorization server from scratch.
    *   Configuring hardware security tokens or enterprise SAML/SSO authentication.

---

### 3. Target Audience Requirements (Pre-requisites)

To successfully complete this hands-on exercise, trainees/employees must have:
*   Completed **Topic 1** through **Topic 3**.
*   An active n8n instance.
*   A developer account on an API provider supporting OAuth 2.0 (e.g., Spotify Developer Portal, GitHub Developer Portal, or Google Cloud Console) or a mock sandbox account.

---

### 4. Functional Requirements

Below are the key requirements that the API Authentication & Security exercise must satisfy.

| Requirement ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **REQ-001** | Reusable Credentials | The platform shall allow the trainee to create and save encrypted, reusable credentials separately from the workflow canvas. | High |
| **REQ-002** | Basic Auth | The client shall support Basic Authentication, automatically compiling username and password fields into Base64 format. | High |
| **REQ-003** | API Key Auth | The client shall allow specifying API Keys in either HTTP headers or query string parameters. | High |
| **REQ-004** | Bearer Tokens | The client shall support Bearer Token header generation. | High |
| **REQ-005** | OAuth 2.0 Integration | The system shall generate a callback redirect URL and coordinate the authorization code handshake (consent window popups and token swaps). | High |
| **REQ-006** | Token Refreshing | The system shall automatically monitor access token expirations and renew them using the stored refresh token. | High |
| **REQ-007** | JWT Decoding | The trainee shall parse JWT tokens into their distinct segments (header, payload, signature) to verify credentials details. | Medium |

---

### 5. Technical Requirements

| ID | Technical Requirement | Details |
| :--- | :--- | :--- |
| **TR-001** | Credentials Database Encryption | All credentials saved in n8n must be encrypted using the database encryption key (configured via environment variable `N8N_ENCRYPTION_KEY`). |
| **TR-002** | Base64 Encoding Schema | Basic Authentication must formulate the header strictly as: `Authorization: Basic <Base64-encoded username:password>`. |
| **TR-003** | Token Refresh Automation | The n8n credentials orchestrator must automatically renew expired OAuth 2.0 tokens before firing the node, preventing HTTP `401 Unauthorized` execution failures. |

---

### 6. Stakeholders and Personas

| Persona | Role | Need |
| :--- | :--- | :--- |
| **Trainee / Employee** | Student | Needs to learn how to securely handle credentials and integrate with OAuth 2.0 APIs without exposing secret keys in plain text. |
| **Instructor / Reviewer** | Evaluation | Needs to verify that the trainee configured credentials properly, set up scopes, and completed the OAuth authorization handshake. |

---

### 7. Assumptions & Constraints

*   **Assumption 1 (ASM-001):** The trainee's local workstation network allows communication to OAuth token endpoints (e.g. googleapis.com, github.com).
*   **Constraint 1 (CON-001):** OAuth 2.0 redirect handshakes require n8n to be accessible by the provider, which means local instance users must use an active ngrok tunnel or cloud address to resolve redirect URLs.
