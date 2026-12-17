# 🛠️ Project 6: Customer Support Reply Drafter (Tone Control) (ReplyRight)
## Step-by-Step Implementation Plan (`implementation_plan.md`)
### Lead Course Director: Deepesh Jain

---

### Phase 1: Create App & Send Starter Prompt
1. Open `https://aistudio.google.com` → **BUILD → New app** (enable Google Drive when prompted), select the default **Gemini Flash** model, and rename the project to **`Support Reply Drafter`**.

2. Switch the mode selector to **`Plan mode`** (*Create a plan before making changes*), paste the **Starter Prompt** below, and press Enter:
```text
Build a web app called "ReplyRight", a customer support reply drafter.

INPUT
- Large box: "Customer message".
- Box: "Company facts" (policies, product details, agent name).
- Tone buttons: Friendly, Formal, Apologetic, Concise.
- A "Draft reply" button.

BEHAVIOUR
- Send the message, facts and tone to the Gemini API with the system instruction below, and ask for JSON that follows a fixed schema.
- Show a loading state.
- Show labels for customer mood, topic and urgency.
- Show the draft reply in an editable text area with Copy button and a "Copied" confirmation.
- If the message is empty, show a friendly error and make no call.

DESIGN
- Clean, professional, blue and white, two-column on desktop (input left, result right), stacked on mobile.

SYSTEM INSTRUCTION FOR GEMINI
You are a senior customer support agent. Write a helpful reply in the requested tone. Use only the company facts provided. Never promise refunds, dates or discounts that are not in the facts. If information is missing, say you will check and ask a clear follow-up question. Start by acknowledging the customer's feeling. Keep replies short.
```

### Phase 2: Enforce Structured JSON Output (`responseSchema`)
Paste this follow-up prompt into the Build chat to lock down predictable behavior and structure:
```text
Make the Gemini call return JSON only, using this schema:
{
  "mood": "happy" | "neutral" | "frustrated" | "angry",
  "topic": string,
  "urgency": "low" | "medium" | "high",
  "reply": string,
  "missingInfo": [string]
}
Parse safely. If parsing fails, retry once, then show an error.
```

### Phase 3: Iterate Features & Polish UI
Because the first build often skips or simplifies requirements, run these follow-up prompts **one at a time** in Code Assistant and test **Preview** after each build:
#### Step A: Complete Any Requirements Missed in the First Build
Run these targeted prompts one at a time if your initial build skipped validation, error handling, or core rules:
1. **Enforce Empty Validation & Policy-Only Grounding** — Paste in Code Assistant:
```text
If Customer message is empty, show a friendly error and make no API call. Strictly ground the drafted reply in the Company facts box—if policy details are missing, list them in missingInfo and state that the agent will check.
```

2. **Enforce Triage Badges & Editable Copy Area** — Paste in Code Assistant:
```text
Display Mood, Topic, and Urgency badges clearly above an editable reply textarea, with a Copy button that shows a 'Copied' confirmation toast.
```

#### Step B: Add Iterative Features & Polish UI

1. **Add Alternative Drafts** — Paste in Code Assistant:
```text
Add a "More options" button that returns 3 different drafts of the reply. Show them as tabs. The user can pick one into the editor.
```

2. **Add Customer Language Toggle** — Paste in Code Assistant:
```text
Add a toggle "Reply in customer's language". When on, detect the language of the customer message and write the reply in it. Show the detected language.
```

3. **Polish the UI** — Paste in Code Assistant:
```text
Add example message chips that fill the message box, colour badges for mood and urgency, a word count under the draft, and a "Clear" button.
```


#### Step C: Hardening & Bonus Extension Prompts
Use these additional prompts to harden edge cases (JSON retries, rate limits) and add bonus features:
1. **Length Limit, JSON Retry & Rate-Limit Handling** — Paste in Code Assistant:
```text
Strip markdown fences before JSON.parse(), enforce a 120-word maximum on drafted replies, retry once on parse failure, and show a friendly retry banner on 429/network errors.
```

2. **FAQ / Policy File Upload Grounding (Bonus)** — Paste in Code Assistant:
```text
Add an optional '.txt / .md Policy Upload' button to populate the Company facts box automatically from a saved support playbook.
```

3. **Escalation Flag & Ticket History (Bonus)** — Paste in Code Assistant:
```text
Highlight high-urgency angry tickets with a 'Recommend Manager Escalation' badge, and save the last 10 drafted replies in localStorage history.
```

### 🚀 Phase 4: GitHub Sync & Vercel Deployment (Production Workflow)

#### Step A: Sync Your App to GitHub
1. In AI Studio, open the right-side settings panel and click the **GitHub** tab.
2. Click **Create new repository**, name it `support-reply-drafter`, select **Private** (recommended), and click **Create GitHub repository**:
3. Whenever you iterate in AI Studio, return to the GitHub tab and click **Push changes to GitHub**:

#### Step B: Deploy via Vercel (Free Hobby Plan)
1. Sign in at `https://vercel.com` with GitHub → **Add New → Project** → Import `support-reply-drafter` (adjust GitHub App permissions if private).
2. Verify Vite settings (`Build: npm run build`, `Output: dist`, `Install: npm install`, `Root: ./`).
3. **CRITICAL SECURITY STEP:** Under **Environment Variables**, add `GEMINI_API_KEY` with your AI Studio key **before** clicking **Deploy**. Never commit your API key into code or GitHub!
