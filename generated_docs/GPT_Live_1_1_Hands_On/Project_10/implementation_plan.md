# 🛠️ Project 10: Automated Voice Eval & Latency Benchmark Suite (VoiceEval)
## Low-Code Step-by-Step Implementation Plan (`implementation_plan.md`)
### Lead Course Director: Deepesh Jain • Build Tool: OpenAI Codex (`@OpenAI Developers` / ChatGPT Plus Plan)

---

### Step 0: Low-Code Setup (Do This First — Zero Manual Coding)
1. Open **OpenAI Codex** (Desktop App or Web) with your **ChatGPT Plus plan** connected and the **`@OpenAI Developers`** docs/MCP integration enabled.
2. Create an empty folder `gpt-live-project-10` and open it in Codex (`This computer`).
3. You can run the app directly through your **connected ChatGPT plan** or optionally add `OPENAI_API_KEY` in the server-only `.env` file when using direct API credits (never paste keys into chat prompts or commit `.env` to Git).

---

### Phase 1: Paste the Starter Prompt Into Codex
Paste this prompt into **Codex** and let it generate the backend, browser WebRTC app, and sample data automatically:
```text
@OpenAI Developers, build and run "VoiceEval", a Crawl-Walk-Run evaluation harness for a gpt-live-1.1 voice app (following the duplex_voice_agent_evaluation cookbook pattern).
- Scenarios: Create eval_scenarios.json with 6 scenarios (happy path, barge-in interruption, background speech noise, phone-line audio, invalid input, delegation failure).
- Stages: Support single-turn audio evals (Crawl) and multi-turn simulated caller runs with 3 attempts per scenario (Walk/Run).
- Report UI: Display task completion pass rate, P50 and P90 response latency, and full transcripts per attempt.
- Keep OPENAI_API_KEY strictly on the server in .env.
```
Wait for Codex to create the files, install dependencies, and start the local server (typically `http://localhost:3000`).

---

### Phase 2: Lock Down Persona, Grounding & Delegation Rules
Once the first version runs, paste this follow-up prompt into Codex to enforce the exact `gpt-live-1.1` behavior and data rules:
```text
Separate conversational grading from backend state assertions in the grader so the report clearly shows whether a failure happened in gpt-live-1.1 or in the backend delegation tool.
```

---

### Phase 3: Iterate Features & Fix Missed Requirements (One Prompt at a Time)
Because the first build often skips or simplifies details, paste these follow-up prompts **one at a time** into Codex and test the live voice preview after each:
1. **Add Audio Profile Simulation** — Paste into Codex:
```text
Include toggles/variants for Clean Audio, Background Speech, and Phone-Line audio conditions in the eval runner.
```

2. **Add Max-Turn Guardrail** — Paste into Codex:
```text
Enforce a max_turns cap (e.g., 8 turns) on simulated callers so failed calls terminate cleanly instead of looping.
```

3. **Add Exportable Eval Report (JSON / HTML)** — Paste into Codex:
```text
Add a button to download the benchmark report showing P50/P90 latency and pass rates.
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
