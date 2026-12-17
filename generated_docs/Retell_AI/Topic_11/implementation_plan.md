# Implementation Plan: Retell AI Hands-On Beginner Course
## Topic 11: Security, Rate Limits, and Production Scaling (Step-by-Step Guide)

This step-by-step guide walks you through generating and rotating API keys, enabling Personally Identifiable Information (PII) redaction rules, configuring data retention limits, setting up DTMF keypad inputs for secure transaction captures, and auditing calling concurrency metrics.

---

### Step 1: Manage and Rotate Developer API Keys
To protect access to your Retell AI account resources, you must manage API keys securely. When a key is compromised or rotated regularly for compliance:
1. Log into your Retell AI Dashboard.
2. In the left navigation menu, click on **Settings** and then select **API Keys**.
3. Click **Create API Key**.
4. Set the label to `Trainee_Sarah_Production_Key` and copy the generated hash value.
5. In your local server environment (e.g. your `server.js` or `.env` files), replace your old API key with the new `Trainee_Sarah_Production_Key`.
6. Test your server endpoints to ensure connection is working.
7. Return to the Retell dashboard, locate your old API key, and click **Revoke** or **Disable** to deactivate it.

---

### Step 2: Configure Personally Identifiable Information (PII) Redaction
To maintain compliance with privacy regulations (like GDPR or HIPAA), configure PII redaction to sanitize transcripts and audio logs:
1. Go to your agent configuration dashboard and select `Trainee_Sarah_Receptionist`.
2. Navigate to the **Compliance & Security** tab (or Agent Settings).
3. Find the **PII Redaction** toggle and switch it to **Enabled**.
4. Save the configurations.
   *   *Once active, Retell's NLP engine will automatically identify sensitive patterns (names, addresses, passwords, credit card digits, SSNs) and replace them with `[REDACTED]` in transcripts, while muting those specific audio frames in call recordings.*

---

### Step 3: Configure Data Retention Rules
To ensure data is not stored indefinitely on cloud servers:
1. In the agent's **Compliance & Security** settings, locate the **Data Retention Policy** dropdown.
2. Adjust the retention duration according to your policy requirements:
   *   *For strict healthcare compliance, select **1 Day** (purging logs daily).*
   *   *For standard auditing, select **30 Days** or a custom range up to **2 Years**.*
3. Click **Save**.
   *   *Warning: Data deletion is irreversible once the retention window expires.*

---

### Step 4: Configure Secure Keypad DTMF Capture
Instead of asking callers to say sensitive numbers (like PINs or card codes) out loud, configure your agent to capture Dual-Tone Multi-Frequency (DTMF) keypad signals:
1. In your agent's LLM system prompt configuration, define the DTMF capture rules:
   > "If you require the caller's secure account PIN code, say: 'Please enter your 4-digit PIN code on your telephone keypad now.' Do not ask them to speak it."
2. Retell's telephony orchestrator intercepts these telephone key presses (RFC 2833 format).
3. The captured DTMF digits are passed directly to the LLM backend context as variables but are withheld from raw audio recordings and transcript text logs to prevent data leaks.

---

### Step 5: Audit Concurrency Scaling & API Rate Limits
To plan for scaling voice operations to handle high volumes of concurrent calls:
1. In the Retell dashboard, navigate to **Settings** -> **Billing & Concurrency** (or Billing Overview).
2. Review your concurrency caps:
   *   *Developer accounts include **20 free concurrent call slots** by default.*
   *   *Additional concurrent capacity costs **$8/slot/month**.*
   *   *For massive call center loads (50+ simultaneous calls), transition to an Enterprise scaling plan.*
3. Review your API Rate Limits:
   *   *The standard API rate limit is **100 requests every 10 seconds**.*
   *   *If your app triggers outbound dialers exceeding this rate, implement a queue with exponential backoff to handle HTTP `429 Too Many Requests` responses.*

---

### Step 6: Test Security Controls in the Playground
1. Go to your Agent Playground and start a test call.
2. Speak to the agent: `"Hi Sarah, my name is John Doe and my credit card number is 4111 2222 3333 4444."`
3. Sarah will answer: `"Thank you, John. How can I help you?"`
4. End the call.
5. Go to the dashboard **Call Logs** tab, select the call, and open the transcript.
6. Verify:
   *   The transcript reads: `"Hi Sarah, my name is John Doe and my credit card number is [REDACTED]."`
   *   Play the recording audio; the frames where you spoke your credit card number are completely muted.
