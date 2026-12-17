# Lesson 24: Security
## Concept Guide • Topic 24: Security

---

### Overview

When cloud flows process sensitive information—such as customer credit card numbers, passwords, API tokens, or medical files—that data is sent to connector cards in JSON payloads. Under normal settings, Power Automate logs these payloads in plaintext inside the **Run History** trace. Any user with flow auditing permissions can open past runs and read these credentials.

To prevent data leaks and maintain compliance with privacy regulations (like GDPR or HIPAA), developers configure **Secure Inputs** and **Secure Outputs**.

---

### 1. The Security Leak Risk in Run Traces

By default, the visual execution trace displays inputs and outputs:

```text
Default Card Trace (UNSECURE):
[Inputs]  ==> "Password": "SuperSecretPIN99" (Exposed in Plaintext)
[Outputs] ==> "Body": { "SecretKey": "SuperSecretPIN99" }

Secured Card Trace (SECURE):
[Inputs]  ==> Content not shown due to security configuration. (Masked)
[Outputs] ==> Content not shown due to security configuration. (Masked)
```

If a workflow reads an API password from a vault and passes it to an HTTP header, that password is visible in plaintext in the run log unless it is secured.

---

### 2. Secure Inputs vs. Secure Outputs

Developers toggle these settings on the Settings panel of individual action cards:
* **Secure Inputs:** Tells the engine to encrypt and redact the inputs payload sent *to* the action. When users open the run history, the inputs details display the redaction warning.
* **Secure Outputs:** Tells the engine to encrypt and redact the outputs returned *by* the action (HTTP response body, headers). Downstream cards can still read these values dynamically, but they will be masked in the run history log trace.

---

### 3. Production Rules for Sensitive Data

1. **Secure the entire pipeline chain.** If you secure the outputs of Action A, but pass that output to Action B which does not have secure inputs enabled, the secret will leak and display in plaintext inside Action B's inputs card. You must enable security settings on **every card** that touches the sensitive variable.
2. **Do not log secrets to text files.** Writing secrets to OneDrive text logs or sending them in email bodies bypasses security boundaries.
3. **Audit Triggers.** Triggers (like button inputs or form submissions) do not support the Secure Inputs toggle. For highly sensitive operations, fetch secrets dynamically inside the flow using secure connectors (like Azure Key Vault or specialized security database actions) and mask them immediately.
 Richmond, USA
