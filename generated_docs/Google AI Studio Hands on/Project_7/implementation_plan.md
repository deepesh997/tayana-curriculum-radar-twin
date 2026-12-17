# 🛠️ Project 7: Meeting Notes to Action Items (ActionPad)
## Step-by-Step Implementation Plan (`implementation_plan.md`)
### Lead Course Director: Deepesh Jain

---

### Phase 1: Create App & Send Starter Prompt
1. Open `https://aistudio.google.com` → **BUILD → New app** (enable Google Drive when prompted), select the default **Gemini Flash** model, and rename the project to **`Meeting Notes to Actions`**.

2. Switch the mode selector to **`Plan mode`** (*Create a plan before making changes*), paste the **Starter Prompt** below, and press Enter:
```text
Build a web app called "ActionPad", which turns meeting notes into action items.

INPUT
- A large box "Paste meeting notes" and an upload button for .txt files.
- Optional fields: meeting title, meeting date, attendees (comma separated).
- A "Extract actions" button.

BEHAVIOUR
- Send the notes and fields to the Gemini API with the system instruction below, and ask for JSON that follows a fixed schema.
- Show a loading state.
- Show: Summary, Decisions (bullets), Action items (table with checkbox, task, owner, due date, priority).
- Owners or dates that are not in the notes show as "Unassigned" or "No date" in grey.
- Action items are editable and can be ticked as done.
- If the notes are empty, show a friendly error and make no API call.

DESIGN
- Clean office look, white with a teal accent, readable table, mobile friendly (table becomes cards on small screens).

SYSTEM INSTRUCTION FOR GEMINI
You are a meticulous meeting secretary. Extract only what the notes say. Do not invent owners, dates or tasks. Resolve relative dates such as "next Friday" using the meeting date if given, otherwise keep the original words. Write tasks starting with a verb. Mark priority high only if the notes say it is urgent or blocking.
```

### Phase 2: Enforce Structured JSON Output (`responseSchema`)
Paste this follow-up prompt into the Build chat to lock down predictable behavior and structure:
```text
Make the Gemini call return JSON only, using this schema:
{
  "title": string,
  "summary": string,
  "decisions": [string],
  "actions": [
    { "task": string, "owner": string | null, "dueDate": string | null, "priority": "high" | "medium" | "low" }
  ],
  "openQuestions": [string]
}
Parse safely. If parsing fails, retry once, then show an error.
```

### Phase 3: Iterate Features & Polish UI
Because the first build often skips or simplifies requirements, run these follow-up prompts **one at a time** in Code Assistant and test **Preview** after each build:
#### Step A: Complete Any Requirements Missed in the First Build
Run these targeted prompts one at a time if your initial build skipped validation, error handling, or core rules:
1. **Enforce Empty Validation & Honest Null Handling** — Paste in Code Assistant:
```text
If meeting notes are empty, show a friendly error and make no API call. When owner or due date is missing in the notes, return null and display 'Unassigned' or 'No date' in grey—never invent owners or dates. Resolve relative dates like 'next Friday' using the optional meeting date.
```

2. **Enforce Editable Action Rows & Checkboxes** — Paste in Code Assistant:
```text
Make every action row's task, owner, due date, and priority editable inline, and allow ticking checkboxes to mark items done.
```

#### Step B: Add Iterative Features & Polish UI

1. **Add Export Buttons** — Paste in Code Assistant:
```text
Add "Copy as text" and "Download CSV" buttons for the action items. CSV columns: task, owner, due date, priority, done.
```

2. **Add Follow-Up Email Draft** — Paste in Code Assistant:
```text
Add a "Draft follow-up email" button. It asks Gemini to write a short email to the attendees with the summary, decisions and each person's actions. Show it in an editable box with a Copy button.
```

3. **Polish the UI** — Paste in Code Assistant:
```text
Add a sample notes button that fills the box, show progress "3 of 7 done" above the actions, group actions by owner with a toggle, and strike through done items.
```


#### Step C: Hardening & Bonus Extension Prompts
Use these additional prompts to harden edge cases (JSON retries, rate limits) and add bonus features:
1. **Duplicate Action Merge & JSON Retry** — Paste in Code Assistant:
```text
Strip markdown fences before JSON.parse(), retry once on parse failure, merge duplicate action items that mean the same thing, and display both the resolved date and the original phrase (e.g., '2026-12-11 (next Friday)').
```

2. **Filter by Owner & Priority Badge Colours (Bonus)** — Paste in Code Assistant:
```text
Add a filter dropdown by Owner and Priority (high=red, medium=amber, low=grey), plus a 'Copy Unfinished Actions Only' button.
```

3. **Meeting History Persistence (Bonus)** — Paste in Code Assistant:
```text
Save processed meetings in localStorage so the user can reopen past meeting summaries and checklists without re-running Gemini.
```

### 🚀 Phase 4: GitHub Sync & Vercel Deployment (Production Workflow)

#### Step A: Sync Your App to GitHub
1. In AI Studio, open the right-side settings panel and click the **GitHub** tab.
2. Click **Create new repository**, name it `meeting-notes-actions`, select **Private** (recommended), and click **Create GitHub repository**:
3. Whenever you iterate in AI Studio, return to the GitHub tab and click **Push changes to GitHub**:

#### Step B: Deploy via Vercel (Free Hobby Plan)
1. Sign in at `https://vercel.com` with GitHub → **Add New → Project** → Import `meeting-notes-actions` (adjust GitHub App permissions if private).
2. Verify Vite settings (`Build: npm run build`, `Output: dist`, `Install: npm install`, `Root: ./`).
3. **CRITICAL SECURITY STEP:** Under **Environment Variables**, add `GEMINI_API_KEY` with your AI Studio key **before** clicking **Deploy**. Never commit your API key into code or GitHub!
