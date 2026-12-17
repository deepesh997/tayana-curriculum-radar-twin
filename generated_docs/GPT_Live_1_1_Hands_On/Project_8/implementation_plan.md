# 🛠️ Project 8: Clinic Intake & Triage Voice Screener (CareIntake)
## Low-Code Step-by-Step Implementation Plan (`implementation_plan.md`)
### Lead Course Director: Deepesh Jain • Build Tool: OpenAI Codex (`@OpenAI Developers` / ChatGPT Plus Plan)

---

### Step 0: Low-Code Setup (Do This First — Zero Manual Coding)
1. Open **OpenAI Codex** (Desktop App or Web) with your **ChatGPT Plus plan** connected and the **`@OpenAI Developers`** docs/MCP integration enabled.
2. Create an empty folder `gpt-live-project-8` and open it in Codex (`This computer`).
3. You can run the app directly through your **connected ChatGPT plan** or optionally add `OPENAI_API_KEY` in the server-only `.env` file when using direct API credits (never paste keys into chat prompts or commit `.env` to Git).

---

### Phase 1: Paste the Starter Prompt Into Codex
Paste this prompt into **Codex** and let it generate the backend, browser WebRTC app, and sample data automatically:
```text
@OpenAI Developers, build and run a clinic pre-visit intake voice screener called "CareIntake" using gpt-live-1.1 and client delegation (delegation.type: "client").
- Safety Opening: State clearly on connect that this is an intake screener, not medical advice, and advise calling emergency services for emergencies.
- Behaviour: Ask ONE short question at a time (visit reason, duration, medications, allergies), wait patiently during pauses, and delegate field validation and red-flag keyword checks to the backend.
- Browser UI: Live Intake Summary Card filling in reason, duration, medications, allergies, and red-flag status.
- Keep OPENAI_API_KEY strictly on the server in .env.
```
Wait for Codex to create the files, install dependencies, and start the local server (typically `http://localhost:3000`).

---

### Phase 2: Lock Down Persona, Grounding & Delegation Rules
Once the first version runs, paste this follow-up prompt into Codex to enforce the exact `gpt-live-1.1` behavior and data rules:
```text
On every client delegation event, check the transcript against emergency red-flag keywords (e.g., chest pain, severe bleeding, trouble breathing). If matched, return an urgent override so CareIntake immediately advises seeking emergency care.
```

---

### Phase 3: Iterate Features & Fix Missed Requirements (One Prompt at a Time)
Because the first build often skips or simplifies details, paste these follow-up prompts **one at a time** into Codex and test the live voice preview after each:
1. **Enforce One-Question-Per-Turn Rule** — Paste into Codex:
```text
Refine the system instruction so CareIntake never bundles multiple medical questions into one spoken turn.
```

2. **Add Synthetic Test Banner & JSON Export** — Paste into Codex:
```text
Show a clear 'Use Synthetic Data Only' reminder banner and add a 'Download Intake JSON' button for clinic staff.
```

3. **Handle 'None' / 'No Allergies' Cleanly** — Paste into Codex:
```text
Ensure saying 'no allergies' or 'no medications' populates 'None reported' in the Intake Summary Card.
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
