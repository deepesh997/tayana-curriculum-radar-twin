# 🛠️ Project 5: Multilingual Role-Play Voice Coach (SpeakFlow)
## Low-Code Step-by-Step Implementation Plan (`implementation_plan.md`)
### Lead Course Director: Deepesh Jain • Build Tool: OpenAI Codex (`@OpenAI Developers` / ChatGPT Plus Plan)

---

### Step 0: Low-Code Setup (Do This First — Zero Manual Coding)
1. Open **OpenAI Codex** (Desktop App or Web) with your **ChatGPT Plus plan** connected and the **`@OpenAI Developers`** docs/MCP integration enabled.
2. Create an empty folder `gpt-live-project-5` and open it in Codex (`This computer`).
3. You can run the app directly through your **connected ChatGPT plan** or optionally add `OPENAI_API_KEY` in the server-only `.env` file when using direct API credits (never paste keys into chat prompts or commit `.env` to Git).

---

### Phase 1: Paste the Starter Prompt Into Codex
Paste this prompt into **Codex** and let it generate the backend, browser WebRTC app, and sample data automatically:
```text
@OpenAI Developers, build and run a multilingual language practice voice app called "SpeakFlow" using gpt-live-1.1 over WebRTC.
- Setup Controls: Dropdowns for Practice Language (English, Hindi, Spanish, French), Level (Beginner, Intermediate, Advanced), and Scenario (Cafe Order, Job Interview, Asking Directions).
- Behaviour: SpeakFlow starts the role-play in character, speaks in 1-2 short sentences matching the learner's level, waits patiently when the learner pauses to think, and gently suggests one better phrase after mistakes.
- Keep OPENAI_API_KEY strictly on the server in .env.
```
Wait for Codex to create the files, install dependencies, and start the local server (typically `http://localhost:3000`).

---

### Phase 2: Lock Down Persona, Grounding & Delegation Rules
Once the first version runs, paste this follow-up prompt into Codex to enforce the exact `gpt-live-1.1` behavior and data rules:
```text
Make sure the selected language, level, and scenario are sent to POST /api/session so the gpt-live-1.1 system instruction updates dynamically for each new practice session.
```

---

### Phase 3: Iterate Features & Fix Missed Requirements (One Prompt at a Time)
Because the first build often skips or simplifies details, paste these follow-up prompts **one at a time** into Codex and test the live voice preview after each:
1. **Add 'Repeat Slower' Button** — Paste into Codex:
```text
Add a 'Repeat Slower' button that sends a live instruction over the session data channel asking SpeakFlow to repeat its last line more slowly and clearly.
```

2. **Add Vocabulary & Coaching Tips Sidebar** — Paste into Codex:
```text
Extract helpful phrases and gentle corrections from the transcript into a 'My Practice Notes' panel on the right.
```

3. **Add End-of-Session Summary** — Paste into Codex:
```text
When the user clicks End Conversation, show a 3-bullet summary of what they practiced and 3 key words to review.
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
