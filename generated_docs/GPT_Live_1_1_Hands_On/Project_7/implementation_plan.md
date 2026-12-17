# 🛠️ Project 7: Hands-Free Kitchen / Field Tech Assistant (HandsFreePro)
## Low-Code Step-by-Step Implementation Plan (`implementation_plan.md`)
### Lead Course Director: Deepesh Jain • Build Tool: OpenAI Codex (`@OpenAI Developers` / ChatGPT Plus Plan)

---

### Step 0: Low-Code Setup (Do This First — Zero Manual Coding)
1. Open **OpenAI Codex** (Desktop App or Web) with your **ChatGPT Plus plan** connected and the **`@OpenAI Developers`** docs/MCP integration enabled.
2. Create an empty folder `gpt-live-project-7` and open it in Codex (`This computer`).
3. You can run the app directly through your **connected ChatGPT plan** or optionally add `OPENAI_API_KEY` in the server-only `.env` file when using direct API credits (never paste keys into chat prompts or commit `.env` to Git).

---

### Phase 1: Paste the Starter Prompt Into Codex
Paste this prompt into **Codex** and let it generate the backend, browser WebRTC app, and sample data automatically:
```text
@OpenAI Developers, build and run a hands-free step-by-step voice assistant called "HandsFreePro" using gpt-live-1.1 over WebRTC.
- Sample Data: Create guides.json with 2 multi-step guides (a Masala Chai recipe and a Wi-Fi Router troubleshooting checklist).
- Behaviour: Read strictly ONE step at a time. Ignore background noise and brief acknowledgements like "mm-hmm" or "okay", but respond immediately to "wait", "repeat", "next", or "back".
- Browser UI: Large high-contrast Current Step card synced with the voice progress, plus guide selector.
- Keep OPENAI_API_KEY strictly on the server in .env.
```
Wait for Codex to create the files, install dependencies, and start the local server (typically `http://localhost:3000`).

---

### Phase 2: Lock Down Persona, Grounding & Delegation Rules
Once the first version runs, paste this follow-up prompt into Codex to enforce the exact `gpt-live-1.1` behavior and data rules:
```text
Configure microphone capture with noiseSuppression and echoCancellation enabled, and track the active step index on the sideband WebSocket so the large Step Card in the browser stays in sync.
```

---

### Phase 3: Iterate Features & Fix Missed Requirements (One Prompt at a Time)
Because the first build often skips or simplifies details, paste these follow-up prompts **one at a time** into Codex and test the live voice preview after each:
1. **Add Voice-Triggered Step Timer** — Paste into Codex:
```text
If a step mentions a duration (e.g., 'simmer for 2 minutes'), allow the user to say 'start timer' and display a live countdown on screen.
```

2. **Add Custom Guide Paste Box** — Paste into Codex:
```text
Let the user paste their own numbered steps in the UI before starting a hands-free voice session.
```

3. **Polish Glanceable Mobile Layout** — Paste into Codex:
```text
Make the Current Step text extra large and mobile-friendly so it is easy to read from across a kitchen counter.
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
