# 🛠️ Project 6: Order Status & Refund Support Agent (CarePulse)
## Low-Code Step-by-Step Implementation Plan (`implementation_plan.md`)
### Lead Course Director: Deepesh Jain • Build Tool: OpenAI Codex (`@OpenAI Developers` / ChatGPT Plus Plan)

---

### Step 0: Low-Code Setup (Do This First — Zero Manual Coding)
1. Open **OpenAI Codex** (Desktop App or Web) with your **ChatGPT Plus plan** connected and the **`@OpenAI Developers`** docs/MCP integration enabled.
2. Create an empty folder `gpt-live-project-6` and open it in Codex (`This computer`).
3. You can run the app directly through your **connected ChatGPT plan** or optionally add `OPENAI_API_KEY` in the server-only `.env` file when using direct API credits (never paste keys into chat prompts or commit `.env` to Git).

---

### Phase 1: Paste the Starter Prompt Into Codex
Paste this prompt into **Codex** and let it generate the backend, browser WebRTC app, and sample data automatically:
```text
@OpenAI Developers, build and run a customer support voice agent called "CarePulse" using gpt-live-1.1 combining Responses delegation (order lookup) and Decisions triggers (7-day refund eligibility).
- Sample Data: Create orders.json with sample orders (some delivered 3 days ago, some 15 days ago) and policy.json (7-day return window).
- Browser UI: Voice call controls, live transcript, and a Support Console showing the active Order ID, Refund Eligibility badge, and Audit Log.
- Keep OPENAI_API_KEY strictly on the server in .env.
```
Wait for Codex to create the files, install dependencies, and start the local server (typically `http://localhost:3000`).

---

### Phase 2: Lock Down Persona, Grounding & Delegation Rules
Once the first version runs, paste this follow-up prompt into Codex to enforce the exact `gpt-live-1.1` behavior and data rules:
```text
Enforce strict policy grounding: CarePulse must verify the order ID via Responses, check the 7-day refund window deterministically via Decisions, and never promise refunds or dates outside policy.json.
```

---

### Phase 3: Iterate Features & Fix Missed Requirements (One Prompt at a Time)
Because the first build often skips or simplifies details, paste these follow-up prompts **one at a time** into Codex and test the live voice preview after each:
1. **Add Angry Caller Escalation Trigger** — Paste into Codex:
```text
Add a Decisions trigger for high frustration or 'speak to a manager' requests that creates an escalation ticket and reads the reference number.
```

2. **Add Order ID Readback Confirmation** — Paste into Codex:
```text
Instruct CarePulse to repeat alphanumeric order IDs clearly before running the refund check.
```

3. **Add Sample Order Quick-Reference Card** — Paste into Codex:
```text
Show the sample Order IDs from orders.json on screen so testers can try valid, expired, and invalid IDs easily.
```


4. **Polish Theme, Single Conversation Path & Conversation Guardrails** — Paste into Codex:
```text
Apply a clean, responsive UI theme with clear status states (Connecting, Listening, Speaking, Ended), echoCancellation and noiseSuppression on the microphone, and a single streamlined "Start conversation" path. Also tighten conversation rules: do not repeat the opening introduction when the user says hello, do not keep probing after falling back on unsupported requests, and render any links in the transcript as clickable.
```

---

### Phase 4: Run, Test & Fix With Codex
1. Restart the server (`Ctrl+C`, then `npm start`) if needed and open the local URL Codex started (e.g., `http://localhost:4173` or `http://localhost:3000`) in Chrome or Edge.
2. Click **Start conversation**, allow microphone access, and run every test in `test_plan.md` (including barge-in interruptions and edge cases).
3. If anything breaks or behaves unexpectedly, copy the terminal/browser error and paste it into Codex with:
```text
Fix this error without breaking any existing features: [paste error here]
```
