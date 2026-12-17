# Implementation Plan: Retell AI Hands-On Beginner Course
## Topic 5: Webhooks & Call Lifecycle Events (Step-by-Step Guide)

This step-by-step guide walks you through registering a webhook endpoint, subscribing to call lifecycle events, understanding webhook payload formats, validating request signatures, and extracting call metadata (transcripts, audio URLs, duration, and costs).

---

### Step 1: Obtain a Test Webhook URL
*To test webhooks without setting up a local backend server, you can use a public request-bin service.*
1. Open a new browser tab and navigate to `https://webhook.site/`.
2. The service will automatically allocate a unique, secure URL (e.g., `https://webhook.site/a1b2c3d4-e5f6...`).
3. Click the **Copy** button next to your unique URL. Keep this tab open.

---

### Step 2: Register the Webhook in the Retell AI Dashboard
1. Log into your Retell AI Dashboard at `https://dashboard.retellai.com/`.
2. In the left navigation sidebar, click on **Webhooks**.
3. Click the **Add Webhook** or **Create Webhook** button.
4. Configure the parameters:
   *   **URL:** Paste the unique URL you copied in Step 1.
   *   **Event Subscriptions:** Check the boxes for `call_started`, `call_ended`, and `call_analyzed` (or default triggers).
5. Click **Create** or **Save**.
6. The webhook will be generated and listed. Find and copy the **Signing Secret** (a secret key used to verify incoming webhook signatures).

---

### Step 3: Understand Webhook Security & Signatures
*To prevent unauthorized third parties from sending fake payloads to your servers, Retell AI includes a cryptographic signature in the headers of every webhook request.*
*   **Header Name:** `X-Retell-Signature` (or similar depending on platform changes).
*   **How it Works:** The signature is calculated as an HMAC-SHA256 hash of the raw request payload body using your unique **Signing Secret**.
*   **How to Verify (Conceptual Node.js Express Code):**
    ```javascript
    const crypto = require('crypto');

    app.post('/webhook', (req, res) => {
        const secret = 'YOUR_SIGNING_SECRET';
        const signatureHeader = req.headers['x-retell-signature'];
        
        // Calculate HMAC signature of the raw request body
        const computedSignature = crypto
            .createHmac('sha256', secret)
            .update(JSON.stringify(req.body))
            .digest('hex');

        // Securely compare the calculated signature with the header
        if (crypto.timingSafeEqual(Buffer.from(computedSignature), Buffer.from(signatureHeader))) {
            console.log("Webhook verified successfully!");
            res.status(200).send("Verified");
        } else {
            console.log("Unauthorized request signature!");
            res.status(401).send("Invalid Signature");
        }
    });
    ```

---

### Step 4: Trigger Webhooks with a Test Call
1. In the Retell AI console, navigate to the **Agents** tab.
2. Select your `Trainee_Sarah_Receptionist` agent profile.
3. Open the **Playground** or click the **Test Call** button.
4. Click the **Start Call** button.
5. Speak one sentence: `"Hello, this is a webhook test call."`
6. Click the red **End Call** button to hang up.

---

### Step 5: Parse the `call_started` Webhook Payload
1. Go back to your Webhook.site browser tab.
2. Observe the sidebar on the left. You should see two incoming requests (one for call start, one for call end/analysis).
3. Click the first request (which corresponds to call startup).
4. Inspect the JSON body payload:
   ```json
   {
     "event": "call_started",
     "call": {
       "call_id": "call_9876543210abcdef01",
       "agent_id": "agent_receptionist_123",
       "call_status": "ongoing",
       "direction": "inbound",
       "timestamp": 1782390192000
     }
   }
   ```
5. Extract the unique `call_id` for tracking.

---

### Step 6: Parse the `call_analyzed` Webhook Payload
1. In Webhook.site, click the second incoming request (this represents the post-call analysis phase).
2. Inspect the JSON body payload. Note how it differs from the start event, containing final summaries, transcripts, and metadata:
   ```json
   {
     "event": "call_analyzed",
     "call": {
       "call_id": "call_9876543210abcdef01",
       "agent_id": "agent_receptionist_123",
       "call_status": "completed",
       "duration_ms": 15200,
       "call_cost": 0.045
     },
     "analysis": {
       "transcript": "User: Hello, this is a webhook test call.\nAgent: Hello! Thanks for calling the office. How can I assist you today?",
       "recording_url": "https://api.retellai.com/recordings/call_9876543210abcdef01.wav",
       "call_summary": "Trainee conducted a brief webhook test call."
     }
   }
   ```
3. Extract the following values:
   *   **Audio Recording:** Find the key `analysis.recording_url` to retrieve the playable `.wav` audio.
   *   **Text Transcript:** Parse `analysis.transcript` to fetch the complete dialog log.
   *   **Duration:** Retrieve `call.duration_ms` to log call length in milliseconds.
   *   **Cost:** Access `call.call_cost` to monitor API and telephony billing charges.
