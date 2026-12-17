# 🛠️ Project 3: Appointment Booking Voice Assistant (SlotSync)
## Low-Code Step-by-Step Implementation Plan (`implementation_plan.md`)
### Lead Course Director: Deepesh Jain • Build Tool: OpenAI Codex (`@OpenAI Developers` / ChatGPT Plus Plan)

---

### Step 0: Low-Code Setup (Do This First — Zero Manual Coding)
1. Open **OpenAI Codex** (Desktop App or Web) with your **ChatGPT Plus plan** connected and the **`@OpenAI Developers`** docs/MCP integration enabled.
2. Create an empty folder `gpt-live-project-3` and open it in Codex (`This computer`).
3. You can run the app directly through your **connected ChatGPT plan** or optionally add `OPENAI_API_KEY` in the server-only `.env` file when using direct API credits (never paste keys into chat prompts or commit `.env` to Git).

---

### Phase 1: Paste the Starter Prompt Into Codex
Paste this prompt into **Codex** and let it generate the backend, browser WebRTC app, and sample data automatically:
```text
@OpenAI Developers, build and run a voice appointment booking assistant called "SlotSync" using gpt-live-1.1 and built-in Responses delegation.
- Backend data: Create bookings.json seeded with 3 sample appointments.
- Tools for Responses: check_slots(date, service), book_slot(name, date, time, service), and cancel_slot(name, date).
- Browser UI: Voice call controls, live transcript, and a Live Bookings Table that refreshes automatically when a slot is booked or cancelled.
- Keep OPENAI_API_KEY strictly on the server in .env.
```
Wait for Codex to create the files, install dependencies, and start the local server (typically `http://localhost:3000`).

---

### Phase 2: Lock Down Persona, Grounding & Delegation Rules
Once the first version runs, paste this follow-up prompt into Codex to enforce the exact `gpt-live-1.1` behavior and data rules:
```text
Inject today's server date into the session context so relative phrases like "next Tuesday at 3 PM" resolve accurately, and enforce that gpt-live-1.1 never confirms a booking unless book_slot returns status: "confirmed".
```

---

### Phase 3: Iterate Features & Fix Missed Requirements (One Prompt at a Time)
Because the first build often skips or simplifies details, paste these follow-up prompts **one at a time** into Codex and test the live voice preview after each:
1. **Prevent Double-Booking & Suggest Alternatives** — Paste into Codex:
```text
In book_slot, reject already-taken slots or past dates and return the 2 nearest open slots so SlotSync can offer them to the caller.
```

2. **Add Service Duration & Business Hours** — Paste into Codex:
```text
Restrict bookings to 9:00 AM - 6:00 PM on weekdays and show clear validation feedback in the bookings table.
```

3. **Add Booking Confirmation Toast & Filter** — Paste into Codex:
```text
Highlight newly booked rows in green in the UI and add a date filter above the Live Bookings Table.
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
