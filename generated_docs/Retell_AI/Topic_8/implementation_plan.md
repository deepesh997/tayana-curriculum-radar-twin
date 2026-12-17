# Implementation Plan: Retell AI Hands-On Beginner Course
## Topic 8: Call Disconnection & Post-Call Summaries (Step-by-Step Guide)

This step-by-step guide walks you through configuring call silence disconnection rules, tuning Voice Activity Detection (VAD) sensitivity parameters, defining custom post-call analysis schema variables (Boolean, Text, Number, Selector), writing custom extraction prompts, and verifying the output JSON in call logs.

---

### Step 1: Configure Silence Timeouts & Reminders
To prevent calling lines from remaining connected indefinitely when a user drops off or goes quiet (which incurs telephony and API charges), you should configure silence disconnection thresholds:
1. Log into your Retell AI Dashboard.
2. In the left navigation bar, click on **Agents** and select your `Trainee_Sarah_Receptionist` profile.
3. Scroll to the **Call Settings** or **Silence Detection** section:
   *   **`end_call_after_silence_ms`**: Set this to `15000` (15 seconds). The call will automatically hang up if 15 seconds of continuous silence is detected.
   *   **`reminder_trigger_ms`**: Set this to `8000` (8 seconds). If the user is silent for 8 seconds after the agent speaks, a reminder is triggered.
   *   **`reminder_max_count`**: Set this to `1` (the agent will prompt the user only once before disconnecting).
4. Save the agent configurations.

---

### Step 2: Fine-tune Voice Activity Detection (VAD) Sensitivity
To optimize turn-taking and prevent background noise from falsely interrupting the agent or triggering incorrect speech transcriptions, configure:
1. Under the agent's **Voice Settings** panel, locate the **Interruption Sensitivity** slider.
2. Adjust the sensitivity value to `0.7`.
   *   *Higher values (e.g. 0.9–1.0) make the agent highly sensitive to interruptions, cutting off immediately at soft sounds.*
   *   *Lower values (e.g. 0.5–0.7) make the agent more robust to ambient clicks, breathing, and typing noise.*
3. Set the **Denoising Mode** to **Remove noise** (default mode to filter static microphone hums).

---

### Step 3: Define Custom Post-Call Analysis Schema Keys
Retell AI's post-call analyzer utilizes LLMs to extract structured variables from the call transcript. You must define the keys and data types you wish to capture:
1. Navigate to your agent profile and click on the **Post-Call Analysis** tab.
2. Click **+ Add Custom Variable** or **Add Field** to define the following four variables:
   *   **Variable 1:**
       *   **Key Name:** `is_lead_qualified`
       *   **Type:** `Boolean` (True/False)
       *   **Description:** Whether the caller wanted to schedule a booking or meeting.
   *   **Variable 2:**
       *   **Key Name:** `caller_sentiment`
       *   **Type:** `Selector` (Enum)
       *   **Choices:** `Positive`, `Neutral`, `Negative`
       *   **Description:** The primary emotional tone of the caller during the call.
   *   **Variable 3:**
       *   **Key Name:** `caller_main_issue`
       *   **Type:** `Text` (String)
       *   **Description:** A concise summary of the caller's main concern or request.
   *   **Variable 4:**
       *   **Key Name:** `satisfaction_score`
       *   **Type:** `Number` (Integer)
       *   **Description:** Rate user satisfaction from 1 (frustrated) to 5 (highly satisfied).

---

### Step 4: Write the Post-Call Analysis Prompt
In the **Post-Call Analysis Prompt** textbox, input instructions telling the LLM how to resolve and evaluate your custom keys:
```text
You are an expert QA call auditor. Analyze the receptionist transcript and resolve the following keys:
1. Set is_lead_qualified to true only if the user asks to book, schedule, or confirm an appointment.
2. Classify caller_sentiment as Positive (polite, cooperative), Negative (angry, hostile), or Neutral.
3. Summarize caller_main_issue in 10 words or less.
4. Score satisfaction_score from 1 (worst) to 5 (best) depending on the caller's tone and friendliness.
```

---

### Step 5: Test Inactivity Disconnection in the Playground
1. Open the Retell playground and launch a test call with `Trainee_Sarah_Receptionist`.
2. Click **Start Call** and say: `"Hello, is anyone there?"`
3. The agent will reply: `"Yes, hello! How can I assist you today?"`
4. **Remain completely silent.**
5. After exactly 8 seconds of silence, the agent should play a reminder prompt (e.g., `"Hello? Are you still there?"` or `"Is there anything else I can help you with?"`).
6. Continue to remain silent.
7. After another 7 seconds (reaching 15 seconds total), the call will automatically hang up.
8. Check your call logs; the disconnection reason should be logged as `inactivity`.

---

### Step 6: Test Call Conversation & Retrieve JSON Metadata
1. Place a second playground call.
2. Complete a conversation where you request a service:
   *   *User:* "Hi Sarah! I'd like to book an appointment for tomorrow at 3 PM, please."
   *   *Agent:* "Sure! I can schedule you for 3 PM tomorrow. What is your name?"
   *   *User:* "My name is John. Thank you so much!"
   *   *Agent:* "Got it, John. You are all set. Have a great day!"
   *   *User:* "Goodbye!"
3. Hang up the call.
4. Go to the Retell dashboard **Call Logs** tab, select the call, and wait up to 10 seconds.
5. Review the **Analysis** widget. You should see the extracted values:
   *   `is_lead_qualified`: `true`
   *   `caller_sentiment`: `Positive`
   *   `caller_main_issue`: `Wants to book an appointment`
   *   `satisfaction_score`: `5`
6. If you execute a `GET https://api.retellai.com/v2/get-call/call_xyz` request via Curl or postman, the return payload will contain the structured block:
   ```json
   {
     "call_id": "call_xyz",
     "agent_id": "agent_abc",
     "call_status": "completed",
     "disconnection_reason": "user_hangup",
     "custom_analysis_data": {
       "is_lead_qualified": true,
       "caller_sentiment": "Positive",
       "caller_main_issue": "Wants to book an appointment",
       "satisfaction_score": 5
     }
   }
   ```
