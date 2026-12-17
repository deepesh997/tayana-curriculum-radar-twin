# 🛠️ Project 9: Voice Wrapper for Legacy CRM Text Agent (VoiceBridge)
## Low-Code Step-by-Step Implementation Plan (`implementation_plan.md`)
### Lead Course Director: Deepesh Jain • Build Tool: OpenAI Codex (`@OpenAI Developers` / ChatGPT Plus Plan)

---

### Step 0: Low-Code Setup (Do This First — Zero Manual Coding)
1. Open **OpenAI Codex** (Desktop App or Web) with your **ChatGPT Plus plan** connected and the **`@OpenAI Developers`** docs/MCP integration enabled.
2. Create an empty folder `gpt-live-project-9` and open it in Codex (`This computer`).
3. You can run the app directly through your **connected ChatGPT plan** or optionally add `OPENAI_API_KEY` in the server-only `.env` file when using direct API credits (never paste keys into chat prompts or commit `.env` to Git).

---

### Phase 1: Paste the Starter Prompt Into Codex
Paste this prompt into **Codex** and let it generate the backend, browser WebRTC app, and sample data automatically:
```text
@OpenAI Developers, build and run "VoiceBridge", a gpt-live-1.1 voice front-end wrapped around an existing text CRM agent using client delegation (delegation.type: "client").
- Legacy Text Agent: Create a standalone text CRM module with crm_db.json supporting get_account, log_note, and create_followup.
- Behaviour: VoiceBridge delegates CRM requests over the sideband WebSocket to the existing text agent, remembers the active account across turns, and summarizes CRM results in 1-2 spoken sentences.
- Browser UI: Voice controls, transcript, and a Live CRM Activity Feed showing notes and tasks added.
- Keep OPENAI_API_KEY strictly on the server in .env.
```
Wait for Codex to create the files, install dependencies, and start the local server (typically `http://localhost:3000`).

---

### Phase 2: Lock Down Persona, Grounding & Delegation Rules
Once the first version runs, paste this follow-up prompt into Codex to enforce the exact `gpt-live-1.1` behavior and data rules:
```text
Ensure the bridge server stores active_account_id per session_id so follow-up voice commands like "Log a note on that account" resolve automatically without re-asking the company name.
```

---

### Phase 3: Iterate Features & Fix Missed Requirements (One Prompt at a Time)
Because the first build often skips or simplifies details, paste these follow-up prompts **one at a time** into Codex and test the live voice preview after each:
1. **Prevent Reading Raw JSON Aloud** — Paste into Codex:
```text
Instruct VoiceBridge to never read raw JSON keys or database IDs aloud unless explicitly requested.
```

2. **Add Natural Filler During CRM Writes** — Paste into Codex:
```text
Have VoiceBridge give a short acknowledgement while the backend text agent writes notes or tasks.
```

3. **Add Account Switcher & DB Reset** — Paste into Codex:
```text
Show loaded accounts from crm_db.json in the UI with a 'Reset Demo Data' button for repeatable testing.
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
