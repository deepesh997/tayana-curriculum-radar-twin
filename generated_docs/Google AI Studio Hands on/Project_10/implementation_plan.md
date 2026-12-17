# 🛠️ Project 10: Lost-and-Found Local Noticeboard (FindIt)
## Step-by-Step Implementation Plan (`implementation_plan.md`)
### Lead Course Director: Deepesh Jain

---

### Phase 1: Create App & Send Starter Prompt
1. Open `https://aistudio.google.com` → **BUILD → New app** (enable Google Drive when prompted), select the default **Gemini Flash** model, and rename the project to **`Lost and Found Board`**.

2. Switch the mode selector to **`Plan mode`** (*Create a plan before making changes*), paste the **Starter Prompt** below, and press Enter:
```text
Build a web app called "FindIt", a lost-and-found noticeboard for a neighbourhood.

SCREENS
1. Sign in with Google.
2. Board: cards for each post with photo, title, Lost/Found badge, place, date, tags and status. Filter buttons: All, Lost, Found, Returned. A search box for keywords and place.
3. New post form: type (Lost or Found), title, description, place, date, photo upload.
4. Post detail with a "Mark as returned" button visible only to the person who posted it.

DATA
- Save posts in a database so they are shared between users and survive refresh.

AI FEATURE
- When a photo is uploaded, send it to the Gemini API and fill a suggested description and 3 to 6 tags (colour, type, brand, size). The user can edit them before posting.

SAFETY
- Do not show email or phone numbers on the board.
- Show a reminder: "Do not post ID numbers or addresses in photos."

DESIGN
- Friendly community look, yellow and white, large photos, mobile first.

SYSTEM INSTRUCTION FOR GEMINI
You describe photos of lost or found items for a public board. Describe only what is visible: type, colour, material, size, marks. Do not read out names, ID numbers, card numbers or phone numbers; if visible, say "contains personal details, hide before posting".
```

### Phase 2: Enforce Structured JSON Output (`responseSchema`)
Paste this follow-up prompt into the Build chat to lock down predictable behavior and structure:
```text
Make the photo analysis return JSON only, using this schema:
{
  "description": string,
  "tags": [string],
  "hasPersonalDetails": boolean,
  "warning": string
}
If hasPersonalDetails is true, show the warning above the form.
Parse safely. If parsing fails, retry once, then let the user type manually.
```

### Phase 3: Iterate Features & Polish UI
Because the first build often skips or simplifies requirements, run these follow-up prompts **one at a time** in Code Assistant and test **Preview** after each build:
#### Step A: Complete Any Requirements Missed in the First Build
Run these targeted prompts one at a time if your initial build skipped validation, error handling, or core rules:
1. **Enforce Validation, Ownership & Privacy Rules** — Paste in Code Assistant:
```text
Show a friendly error if Title is empty before saving. Never display user emails or phone numbers on the public board. Restrict the 'Mark as returned' button so only the original poster can use it.
```

2. **Enforce Personal-Detail Warning & Filters** — Paste in Code Assistant:
```text
If Gemini detects visible personal IDs/cards/phone numbers (hasPersonalDetails=true), display a prominent warning banner above the form. Ensure All / Lost / Found / Returned filter buttons and keyword/place search work together.
```

#### Step B: Add Iterative Features & Polish UI

1. **Add AI Possible Matches** — Paste in Code Assistant:
```text
On each Lost post, add a "Find matches" button. Send this post and all Found posts (title, description, tags, place, date) to Gemini and ask for the top 3 matches with a score from 0 to 100 and a one-line reason. Show them as small cards. Return JSON:
{ "matches": [ { "postId": string, "score": number, "reason": string } ] }
```

2. **Add Safe In-App Contact** — Paste in Code Assistant:
```text
Add a "Contact poster" button that opens an in-app message box. The message is saved in the database and shown only to the poster in a "Messages" tab. Do not show anyone's email or phone.
```

3. **Polish the UI** — Paste in Code Assistant:
```text
Add a hero banner: "Lost something? Found something?", show "posted 2 days ago" on cards, add empty states for no results, and show a "Returned" ribbon on returned items.
```

4. **Fallback Only If Free Database Cannot Be Enabled** — Paste in Code Assistant:
```text
Store posts in the browser's localStorage instead, with a fake "current user" switcher (Alice, Bob, Chitra) so I can test different users. Keep the same screens and rules.
```


#### Step C: Hardening & Bonus Extension Prompts
Use these additional prompts to harden edge cases (JSON retries, rate limits) and add bonus features:
1. **Photo Resize, JSON Retry & Safe Error Handling** — Paste in Code Assistant:
```text
Automatically resize uploaded photos to max 1200 px before sending to Gemini, strip markdown fences before JSON.parse(), retry once on failure, and let the user fill description/tags manually if AI fails.
```

2. **Location Pin / Neighbourhood Tag & Auto-Expiry (Bonus)** — Paste in Code Assistant:
```text
Add neighbourhood/landmark quick-filter chips and show an 'Older than 30 days' muted badge on stale posts.
```

3. **Report Unsafe Post & Match Notifications (Bonus)** — Paste in Code Assistant:
```text
Add a 'Flag post' button to hide posts that accidentally contain personal IDs, and show a 'New potential match found' badge on Lost posts.
```

### 🚀 Phase 4: GitHub Sync & Vercel Deployment (Production Workflow)

#### Step A: Sync Your App to GitHub
1. In AI Studio, open the right-side settings panel and click the **GitHub** tab.
2. Click **Create new repository**, name it `lost-and-found-board`, select **Private** (recommended), and click **Create GitHub repository**:
3. Whenever you iterate in AI Studio, return to the GitHub tab and click **Push changes to GitHub**:

#### Step B: Deploy via Vercel (Free Hobby Plan)
1. Sign in at `https://vercel.com` with GitHub → **Add New → Project** → Import `lost-and-found-board` (adjust GitHub App permissions if private).
2. Verify Vite settings (`Build: npm run build`, `Output: dist`, `Install: npm install`, `Root: ./`).
3. **CRITICAL SECURITY STEP:** Under **Environment Variables**, add `GEMINI_API_KEY` with your AI Studio key **before** clicking **Deploy**. Never commit your API key into code or GitHub!
