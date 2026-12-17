# 🛠️ Project 3: Resume Screener (Score + Reasons) (FitCheck)
## Step-by-Step Implementation Plan (`implementation_plan.md`)
### Lead Course Director: Deepesh Jain

---

### Phase 1: Create App & Send Starter Prompt
1. Open `https://aistudio.google.com` → **BUILD → New app** (enable Google Drive when prompted), select the default **Gemini Flash** model, and rename the project to **`Resume Screener`**.

2. Switch the mode selector to **`Plan mode`** (*Create a plan before making changes*), paste the **Starter Prompt** below, and press Enter:
```text
Build a web app called "FitCheck", a resume screener.

INPUT
- A large text box "Job description".
- An area to add up to 5 resumes. Each resume can be pasted text or an uploaded PDF or .txt file. Show each resume as a removable chip with its file name or "Resume 1", "Resume 2".
- A "Screen resumes" button.

BEHAVIOUR
- For each resume, call the Gemini API with the job description and the resume, using the system instruction below, and ask for JSON that follows a fixed schema.
- Show a loading state per resume.
- Show a ranked table: rank, candidate name, score, one-line verdict.
- Clicking a row opens a detail card with matched skills, missing skills, experience fit and the reasons.
- If the job description or all resumes are empty, show a friendly error and make no API call.

DESIGN
- Clean, modern, mobile-friendly, white with a purple accent.
- Score shown as a coloured badge (green 75+, amber 50-74, red below 50).

SYSTEM INSTRUCTION FOR GEMINI
You are a fair, careful recruiter assistant. Compare the resume with the job description. Score only on skills, experience and education that are relevant to the job. Ignore name, gender, age, photo, marital status and nationality. Do not invent facts that are not in the resume. Explain every score with evidence from the resume.
```

### Phase 2: Enforce Structured JSON Output (`responseSchema`)
Paste this follow-up prompt into the Build chat to lock down predictable behavior and structure:
```text
Make each Gemini call return JSON only, using this schema:
{
  "candidateName": string,
  "score": number,
  "verdict": string,
  "matchedSkills": [string],
  "missingSkills": [string],
  "experienceFit": string,
  "reasons": [string]
}
Score rubric: skills match 50 points, experience 30 points, education and certifications 20 points. Parse safely. If parsing fails, retry once, then show an error for that resume.
```

### Phase 3: Iterate Features & Polish UI
Because the first build often skips or simplifies requirements, run these follow-up prompts **one at a time** in Code Assistant and test **Preview** after each build:
#### Step A: Complete Any Requirements Missed in the First Build
Run these targeted prompts one at a time if your initial build skipped validation, error handling, or core rules:
1. **Enforce Input Validation & Per-Resume Loading** — Paste in Code Assistant:
```text
Validate that Job description and at least 1 resume are provided before calling Gemini (show a friendly error and make no API call if empty). Show an independent loading spinner per resume and handle PDFs as inline data.
```

2. **Enforce Rubric Breakdown & Colour Badges** — Paste in Code Assistant:
```text
Ensure each candidate row displays Rank, Candidate Name (extracted from the top of the resume), colour-coded Score badge (green 75+, amber 50-74, red <50), and clicking a row opens Matched Skills, Missing Skills, Experience Fit, and evidence-backed Reasons.
```

#### Step B: Add Iterative Features & Polish UI

1. **Add Editable Weights** — Paste in Code Assistant:
```text
Add three sliders: Skills, Experience, Education. They must add up to 100. Use them in the prompt as the scoring rubric instead of the fixed 50/30/20. Show the weights used above the results.
```

2. **Add CSV Download** — Paste in Code Assistant:
```text
Add a "Download CSV" button that exports rank, name, score, verdict, matched skills and missing skills.
```

3. **Polish the UI** — Paste in Code Assistant:
```text
Add a hero section with a short tagline, example buttons that fill a sample job and sample resumes, and a progress bar while resumes are screened.
```


#### Step C: Hardening & Bonus Extension Prompts
Use these additional prompts to harden edge cases (JSON retries, rate limits) and add bonus features:
1. **JSON Fence Stripping & Strict Score Spread** — Paste in Code Assistant:
```text
Strip markdown fences before parsing JSON, retry once per resume on parse failure, and enforce the full 0-100 scoring range so strong and weak resumes are clearly separated.
```

2. **Interview Question Generator (Bonus)** — Paste in Code Assistant:
```text
In each candidate's detail card, add a 'Generate 5 Interview Questions' button that asks Gemini for tailored technical and behavioural questions based on their missing skills and experience gaps.
```

3. **Side-by-Side Candidate Compare & Bias Check (Bonus)** — Paste in Code Assistant:
```text
Add checkboxes on the ranked table to compare 2 candidates side by side, plus a 'Bias-free re-check' toggle that hides candidate names during scoring.
```

### 🚀 Phase 4: GitHub Sync & Vercel Deployment (Production Workflow)

#### Step A: Sync Your App to GitHub
1. In AI Studio, open the right-side settings panel and click the **GitHub** tab.
2. Click **Create new repository**, name it `resume-screener`, select **Private** (recommended), and click **Create GitHub repository**:
3. Whenever you iterate in AI Studio, return to the GitHub tab and click **Push changes to GitHub**:

#### Step B: Deploy via Vercel (Free Hobby Plan)
1. Sign in at `https://vercel.com` with GitHub → **Add New → Project** → Import `resume-screener` (adjust GitHub App permissions if private).
2. Verify Vite settings (`Build: npm run build`, `Output: dist`, `Install: npm install`, `Root: ./`).
3. **CRITICAL SECURITY STEP:** Under **Environment Variables**, add `GEMINI_API_KEY` with your AI Studio key **before** clicking **Deploy**. Never commit your API key into code or GitHub!
