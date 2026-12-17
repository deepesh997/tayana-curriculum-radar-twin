# 🛠️ Project 4: Community RSVP App (Database-Backed) (RunClub RSVP)
## Step-by-Step Implementation Plan (`implementation_plan.md`)
### Lead Course Director: Deepesh Jain

---

### Phase 1: Create App & Send Starter Prompt
1. Open `https://aistudio.google.com` → **BUILD → New app** (enable Google Drive when prompted), select the default **Gemini Flash** model, and rename the project to **`Community RSVP`**.

2. Switch the mode selector to **`Plan mode`** (*Create a plan before making changes*), paste the **Starter Prompt** below, and press Enter:
```text
Build a web app called "RunClub RSVP" for a local running club.

SCREENS
1. Sign in screen with a "Continue with Google" button.
2. Events screen: a list of upcoming events as cards. Each card shows title, date and time, meeting place, short description, number of people going, and an RSVP button (Going / Not going).
3. Event detail: full description and the list of people going.
4. "Add event" form (title, date, time, place, description, capacity).

DATA
- Use a database so events and RSVPs are saved and shared between all users. Do not use only local state.
- Each RSVP stores user name, user id, event id and status.

RULES
- A user can have only one RSVP per event and can change it.
- Only the person who created an event can edit or delete it.
- Past events move to a "Past events" tab.

DESIGN
- Friendly, sporty, mobile-first. Orange and white colours.
- Big RSVP buttons, rounded cards, bottom tab bar on mobile.
```

### Phase 2: Verify Data Model & Security Rules
Paste this follow-up prompt into the Build chat to lock down predictable behavior and structure:
```text
Show me the database collections and fields you created, and the security rules. Make sure users can only change their own RSVP and only organisers can edit their own events.
```

### Phase 3: Iterate Features & Polish UI
Because the first build often skips or simplifies requirements, run these follow-up prompts **one at a time** in Code Assistant and test **Preview** after each build:
#### Step A: Complete Any Requirements Missed in the First Build
Run these targeted prompts one at a time if your initial build skipped validation, error handling, or core rules:
1. **Enforce Validation, Ownership Rules & Count Accuracy** — Paste in Code Assistant:
```text
Validate that Event title is non-empty before saving. Compute the Going count strictly from RSVP records with status='Going', allow only 1 RSVP per user per event, and restrict Edit/Delete buttons to the user who created the event.
```

2. **Enforce Upcoming vs Past Events Tabs** — Paste in Code Assistant:
```text
Automatically move events whose date/time is in the past into a 'Past events' tab so the main Events screen shows only upcoming runs.
```

#### Step B: Add Iterative Features & Polish UI

1. **Add Capacity and Waitlist** — Paste in Code Assistant:
```text
Add a capacity to each event. When going count equals capacity, new RSVPs go to a waitlist and the button says "Join waitlist". If a going user cancels, move the first waitlisted user to going.
```

2. **Add AI Description Writer** — Paste in Code Assistant:
```text
In the Add event form, add a "Write description" button. It sends the title, place and date to Gemini and fills the description box with a friendly 2-3 sentence invitation. The user can edit it.
```

3. **Polish the UI** — Paste in Code Assistant:
```text
Add a hero banner with the club name and next event countdown, show avatars of the first 5 people going, add a share button that copies the event link, and add empty states ("No events yet, add the first one").
```

4. **Fallback Only If Free Database Cannot Be Enabled** — Paste in Code Assistant:
```text
Store events and RSVPs in the browser's localStorage instead, with a fake "current user" switcher (Alice, Bob, Chitra) so I can test different users. Keep the same screens and rules.
```


#### Step C: Hardening & Bonus Extension Prompts
Use these additional prompts to harden edge cases (JSON retries, rate limits) and add bonus features:
1. **Database Error Fallback & Loading Guards** — Paste in Code Assistant:
```text
Show a loading spinner while fetching/saving events, prevent double-clicking the RSVP button while a request is in flight, and display a clear error toast if the database write fails.
```

2. **Map Link & Calendar Export (Bonus)** — Paste in Code Assistant:
```text
Add a 'View Meeting Point on Google Maps' link and an 'Add to Calendar (.ics)' download button on every event detail page.
```

3. **Attendance Stats & Event Comments (Bonus)** — Paste in Code Assistant:
```text
Add a simple 'Club Stats' bar showing total events and total RSVPs, plus a short comment thread on each event detail view.
```

### 🚀 Phase 4: GitHub Sync & Vercel Deployment (Production Workflow)

#### Step A: Sync Your App to GitHub
1. In AI Studio, open the right-side settings panel and click the **GitHub** tab.
2. Click **Create new repository**, name it `community-rsvp`, select **Private** (recommended), and click **Create GitHub repository**:
3. Whenever you iterate in AI Studio, return to the GitHub tab and click **Push changes to GitHub**:

#### Step B: Deploy via Vercel (Free Hobby Plan)
1. Sign in at `https://vercel.com` with GitHub → **Add New → Project** → Import `community-rsvp` (adjust GitHub App permissions if private).
2. Verify Vite settings (`Build: npm run build`, `Output: dist`, `Install: npm install`, `Root: ./`).
3. **CRITICAL SECURITY STEP:** Under **Environment Variables**, add `GEMINI_API_KEY` with your AI Studio key **before** clicking **Deploy**. Never commit your API key into code or GitHub!
