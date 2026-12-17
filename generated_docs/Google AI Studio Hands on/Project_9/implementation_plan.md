# 🛠️ Project 9: Language Practice Chatbot with Role-Play (TalkBuddy)
## Step-by-Step Implementation Plan (`implementation_plan.md`)
### Lead Course Director: Deepesh Jain

---

### Phase 1: Create App & Send Starter Prompt
1. Open `https://aistudio.google.com` → **BUILD → New app** (enable Google Drive when prompted), select the default **Gemini Flash** model, and rename the project to **`Language Role-Play Coach`**.

2. Switch the mode selector to **`Plan mode`** (*Create a plan before making changes*), paste the **Starter Prompt** below, and press Enter:
```text
Build a web app called "TalkBuddy", a language practice chatbot with role-play.

SETUP SCREEN
- Dropdowns: Practice language, My level (Beginner, Intermediate, Advanced), Scenario (Cafe order, Job interview, Asking directions, Custom).
- If Custom, a text box to describe the scenario.
- A "Start" button.

CHAT SCREEN
- A chat window. The AI speaks first in character.
- The user types a message and sends it.
- Keep the whole conversation and send it with each request so the AI remembers.
- Under each user message show a small feedback card: corrected sentence, one-line reason, and a "Better way to say it" tip.
- A toggle to show or hide the translation of each AI reply into English.
- A "New conversation" button.

DESIGN
- Friendly, bright, rounded chat bubbles, mobile first.

SYSTEM INSTRUCTION FOR GEMINI
You are a patient language partner playing a role in the chosen scenario. Speak only in the practice language. Match the learner's level: short simple sentences for Beginner, natural speech for Intermediate, idiomatic speech for Advanced. Stay in character and keep each reply to 1 to 3 sentences. After each learner message, also give a correction of their sentence if needed, a short reason in simple English, and one better phrase. Be kind. Never mock mistakes.
```

### Phase 2: Enforce Structured JSON Output (`responseSchema`)
Paste this follow-up prompt into the Build chat to lock down predictable behavior and structure:
```text
Make each Gemini call return JSON only, using this schema:
{
  "reply": string,
  "replyTranslation": string,
  "feedback": {
    "hadMistake": boolean,
    "corrected": string,
    "reason": string,
    "betterPhrase": string
  },
  "newWords": [ { "word": string, "meaning": string } ]
}
For the first AI message, leave feedback empty.
Parse safely. If parsing fails, retry once, then show an error.
```

### Phase 3: Iterate Features & Polish UI
Because the first build often skips or simplifies requirements, run these follow-up prompts **one at a time** in Code Assistant and test **Preview** after each build:
#### Step A: Complete Any Requirements Missed in the First Build
Run these targeted prompts one at a time if your initial build skipped validation, error handling, or core rules:
1. **Enforce Empty Message Validation & Role-Play Memory** — Paste in Code Assistant:
```text
If the user tries to send an empty message, show a friendly message and make no API call. Send the full conversation history with every turn so the AI remembers earlier answers, stays in character, and adapts complexity to Beginner/Intermediate/Advanced.
```

2. **Enforce Feedback Card & Translation Toggle** — Paste in Code Assistant:
```text
Under every user message, render the Feedback card (corrected sentence, one-line reason, and 'Better way to say it' tip, or confirm no mistake if hadMistake=false) and wire the English translation toggle on each AI reply.
```

#### Step B: Add Iterative Features & Polish UI

1. **Add Vocabulary List Panel** — Paste in Code Assistant:
```text
Add a "My words" side panel. Collect newWords from every reply, without duplicates, with meaning. Add a "Download list" button.
```

2. **Add Speaking Controls (Optional)** — Paste in Code Assistant:
```text
Add a speaker button on each AI reply that reads it aloud using the browser's speech synthesis in the practice language. Add a microphone button for speech-to-text input if the browser allows it.
```

3. **Polish the UI** — Paste in Code Assistant:
```text
Add scenario cards with icons on the setup screen, show typing dots while the AI replies, show a session summary at the end (mistakes made, words learned), and add a dark mode toggle.
```


#### Step C: Hardening & Bonus Extension Prompts
Use these additional prompts to harden edge cases (JSON retries, rate limits) and add bonus features:
1. **JSON Retry, Character Lock & Error Recovery** — Paste in Code Assistant:
```text
Strip markdown fences before JSON.parse(), retry once on parse failure, keep the AI strictly in character even if the user goes off-topic, and preserve the chat history if an API call fails so the user can retry.
```

2. **Mistake-Based Mini Quiz Mode (Bonus)** — Paste in Code Assistant:
```text
Add a 'Quiz Me on My Mistakes' button that generates 3 quick fill-in-the-blank questions from the learner's mistakes in the current session.
```

3. **Custom Scenario & Streak Counter (Bonus)** — Paste in Code Assistant:
```text
Save completed practice sessions and learned word counts in localStorage to display a daily practice streak badge on the Setup screen.
```

### 🚀 Phase 4: GitHub Sync & Vercel Deployment (Production Workflow)

#### Step A: Sync Your App to GitHub
1. In AI Studio, open the right-side settings panel and click the **GitHub** tab.
2. Click **Create new repository**, name it `language-practice-chatbot`, select **Private** (recommended), and click **Create GitHub repository**:
3. Whenever you iterate in AI Studio, return to the GitHub tab and click **Push changes to GitHub**:

#### Step B: Deploy via Vercel (Free Hobby Plan)
1. Sign in at `https://vercel.com` with GitHub → **Add New → Project** → Import `language-practice-chatbot` (adjust GitHub App permissions if private).
2. Verify Vite settings (`Build: npm run build`, `Output: dist`, `Install: npm install`, `Root: ./`).
3. **CRITICAL SECURITY STEP:** Under **Environment Variables**, add `GEMINI_API_KEY` with your AI Studio key **before** clicking **Deploy**. Never commit your API key into code or GitHub!
