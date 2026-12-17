# 🛠️ Project 2: Restaurant Delivery Order Voice Agent (BiteLine)
## Low-Code Step-by-Step Implementation Plan (`implementation_plan.md`)
### Lead Course Director: Deepesh Jain • Build Tool: OpenAI Codex (`@OpenAI Developers` / ChatGPT Plus Plan)

---

### Step 0: Low-Code Setup (Do This First — Zero Manual Coding)
1. Open **OpenAI Codex** (Desktop App or Web) with your **ChatGPT Plus plan** connected and the **`@OpenAI Developers`** docs/MCP integration enabled.
2. Create an empty folder `gpt-live-project-2` and open it in Codex (`This computer`).
3. You can run the app directly through your **connected ChatGPT plan** or optionally add `OPENAI_API_KEY` in the server-only `.env` file when using direct API credits (never paste keys into chat prompts or commit `.env` to Git).

---

### Phase 1: Paste the Starter Prompt Into Codex
Paste this prompt into **Codex** and let it generate the backend, browser WebRTC app, and sample data automatically:
```text
@OpenAI Developers, can you build and run a restaurant delivery voice agent called "BiteLine" using gpt-live-1.1 and client delegation (delegation.type: "client")?
- Ask me or use a sample menu.json (pizzas, pastas, drinks, with prices and inStock flags).
- Browser UI: Start/End call buttons, live transcript, and a Live Order Cart sidebar showing items, quantities, and subtotal.
- Behaviour: Voice agent takes the order naturally, delegates menu validation and cart updates over the sideband WebSocket to a backend order handler, and reads back the total before confirming.
- Keep OPENAI_API_KEY strictly on the server in .env.
```
Wait for Codex to create the files, install dependencies, and start the local server (typically `http://localhost:3000`).

---

### Phase 2: Lock Down Persona, Grounding & Delegation Rules
Once the first version runs, paste this follow-up prompt into Codex to enforce the exact `gpt-live-1.1` behavior and data rules:
```text
Ensure the sideband WebSocket saves the conversation transcript and current cart keyed by session_id. When session.delegation.created fires, pass the delegation_id back with every cart update so gpt-live-1.1 speaks the exact updated total.
```

---

### Phase 3: Iterate Features & Fix Missed Requirements (One Prompt at a Time)
Because the first build often skips or simplifies details, paste these follow-up prompts **one at a time** into Codex and test the live voice preview after each:
1. **Handle Out-of-Stock & Invalid Items** — Paste into Codex:
```text
If the caller orders an item where inStock is false or not on menu.json, return an unavailable message from the backend and have BiteLine suggest available items.
```

2. **Support Mid-Order Edits & Cancellations** — Paste into Codex:
```text
Allow the caller to interrupt during readback to change quantities or remove an item, updating the Live Order Cart immediately.
```

3. **Add Delivery Address & ETA Confirmation** — Paste into Codex:
```text
Require a delivery address before finalizing the order, then generate an Order ID and estimated delivery time in the UI.
```

4. **Add Natural Lookup Filler** — Paste into Codex:
```text
Instruct gpt-live-1.1 to say a brief natural phrase like 'Let me check that for you' whenever a backend delegation takes more than 1 second.
```


5. **Polish Theme, Single Conversation Path & Conversation Guardrails** — Paste into Codex:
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
