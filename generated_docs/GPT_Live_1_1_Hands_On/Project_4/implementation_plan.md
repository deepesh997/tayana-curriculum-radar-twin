# 🛠️ Project 4: Deterministic IT Helpdesk Router (DeskRoute)
## Low-Code Step-by-Step Implementation Plan (`implementation_plan.md`)
### Lead Course Director: Deepesh Jain • Build Tool: OpenAI Codex (`@OpenAI Developers` / ChatGPT Plus Plan)

---

### Step 0: Low-Code Setup (Do This First — Zero Manual Coding)
1. Open **OpenAI Codex** (Desktop App or Web) with your **ChatGPT Plus plan** connected and the **`@OpenAI Developers`** docs/MCP integration enabled.
2. Create an empty folder `gpt-live-project-4` and open it in Codex (`This computer`).
3. You can run the app directly through your **connected ChatGPT plan** or optionally add `OPENAI_API_KEY` in the server-only `.env` file when using direct API credits (never paste keys into chat prompts or commit `.env` to Git).

---

### Phase 1: Paste the Starter Prompt Into Codex
Paste this prompt into **Codex** and let it generate the backend, browser WebRTC app, and sample data automatically:
```text
@OpenAI Developers, build and run an IT Helpdesk voice router called "DeskRoute" using gpt-live-1.1 and built-in Decisions delegation with transcript triggers.
- Decisions Classification: Classify issue_type (password, vpn, hardware, other), urgency (low, high), and extract employee_id.
- Backend Workflows: Trigger password reset link, VPN status check, or Tier-2 hardware ticket creation based on the deterministic Decisions route.
- Browser UI: Voice call controls, live transcript, and a Routing Audit Panel showing which Decisions rule fired and the generated ticket ID.
- Keep OPENAI_API_KEY strictly on the server in .env.
```
Wait for Codex to create the files, install dependencies, and start the local server (typically `http://localhost:3000`).

---

### Phase 2: Lock Down Persona, Grounding & Delegation Rules
Once the first version runs, paste this follow-up prompt into Codex to enforce the exact `gpt-live-1.1` behavior and data rules:
```text
Configure the Decisions trigger to wait until both employee_id and issue_type are captured before firing the backend workflow, and instruct DeskRoute to read back only the exact ticket ID returned by the server.
```

---

### Phase 3: Iterate Features & Fix Missed Requirements (One Prompt at a Time)
Because the first build often skips or simplifies details, paste these follow-up prompts **one at a time** into Codex and test the live voice preview after each:
1. **Add Live Decisions Probability & Rule Display** — Paste into Codex:
```text
Display the Decisions classification, confidence score, and matched workflow name in the Routing Audit Panel in real time.
```

2. **Add Employee ID Validation** — Paste into Codex:
```text
Validate that employee_id matches a simple format (e.g., EMP-101) before triggering a password reset link.
```

3. **Add Ticket History List** — Paste into Codex:
```text
Keep a list of all tickets created during the session below the Routing Audit Panel with status badges.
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
