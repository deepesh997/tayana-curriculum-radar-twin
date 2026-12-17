# 🛠️ Project 2: PDF Analyzer (Summary + Q&A) (DocLens)
## Step-by-Step Implementation Plan (`implementation_plan.md`)
### Lead Course Director: Deepesh Jain

---

### Phase 1: Create App & Send Starter Prompt
1. Open `https://aistudio.google.com` → **BUILD → New app** (enable Google Drive when prompted), select the default **Gemini Flash** model, and rename the project to **`PDF Analyzer`**.

2. Switch the mode selector to **`Plan mode`** (*Create a plan before making changes*), paste the **Starter Prompt** below, and press Enter:
```text
Build a web app called "DocLens", a PDF analyzer.

UPLOAD
- A file picker and a drag-and-drop area that accept PDF files only.
- Show the file name and page count after upload.

BEHAVIOUR
- Send the uploaded PDF to the Gemini API with a system instruction (below) and ask for JSON output that follows a fixed schema.
- Show a loading state while Gemini reads the PDF.
- Render three sections: "Summary" (5-8 lines), "Key points" (bulleted list) and "Important fields" (a two-column table of field and value: names, dates, amounts, reference numbers).
- Below these, a "Ask about this document" box. The user types a question and the app sends the PDF plus the question to Gemini and shows the answer. Each answer ends with "Source: page X" or the section name it used.
- If no PDF is uploaded, the question box is disabled.
- If the file is not a PDF or is too large, show a friendly error.

DESIGN
- Clean, modern, mobile-friendly, white with a deep green accent.
- Sticky header with the app name, rounded cards, readable text.

SYSTEM INSTRUCTION FOR GEMINI
You are a careful document analyst. Read the PDF the user uploads. Write a faithful summary and key points. Never invent facts that are not in the document. For every answer, say which page or section you used. If the answer is not in the document, say "Not found in this document".
```

### Phase 2: Enforce Structured JSON Output (`responseSchema`)
Paste this follow-up prompt into the Build chat to lock down predictable behavior and structure:
```text
Make the Gemini call return JSON only, using a response schema:
{
  "title": string,
  "summary": string,
  "keyPoints": [string],
  "fields": [ { "name": string, "value": string } ],
  "documentType": string
}
For the Q&A call, return:
{ "answer": string, "source": string, "found": boolean }
Parse the JSON safely. If parsing fails, retry once, then show an error.
```

### Phase 3: Iterate Features & Polish UI
Because the first build often skips or simplifies requirements, run these follow-up prompts **one at a time** in Code Assistant and test **Preview** after each build:
#### Step A: Complete Any Requirements Missed in the First Build
Run these targeted prompts one at a time if your initial build skipped validation, error handling, or core rules:
1. **Enforce Input Validation & File Error Handling** — Paste in Code Assistant:
```text
Validate before calling Gemini: only accept .pdf files (show a friendly error for .txt/.jpg or oversized files with zero API calls), disable the question box until a PDF is uploaded, and show a friendly message if the user clicks Ask with an empty question.
```

2. **Enforce Grounded Citations & 'Not Found' Rule** — Paste in Code Assistant:
```text
Ensure every Q&A answer ends with 'Source: page X' or the exact section name. If the answer is not in the uploaded PDF, return found=false and display 'Not found in this document' without inventing facts.
```

#### Step B: Add Iterative Features & Polish UI

1. **Add Follow-Up Questions Thread** — Paste in Code Assistant:
```text
Keep the earlier questions and answers as a chat thread under the document sections. Each new question is sent with the conversation so far, so the user can ask follow-ups like "and when is it due?". Show the newest answer at the bottom.
```

2. **Add Download Summary** — Paste in Code Assistant:
```text
Add a "Download summary" button that saves the summary, key points and fields table as one readable .txt file. Show a small "Saved" confirmation.
```

3. **Polish the UI** — Paste in Code Assistant:
```text
Add a hero section with a short tagline, a skeleton loader while Gemini reads, example question chips ("What is this document about?", "List all dates") that fill the question box when clicked, and a "Clear" button that removes the PDF and resets the app.
```


#### Step C: Hardening & Bonus Extension Prompts
Use these additional prompts to harden edge cases (JSON retries, rate limits) and add bonus features:
1. **JSON Fence Stripping & Rate-Limit Recovery** — Paste in Code Assistant:
```text
Strip any markdown code fences (```json) before JSON.parse(), retry once on parse failure, and show a friendly 'Rate limit reached — please wait and retry' banner on 429/network errors without clearing the uploaded PDF.
```

2. **Multi-Language Q&A & Suggested Questions** — Paste in Code Assistant:
```text
Allow the user to ask questions in Hindi or another language on an English PDF and answer in the same language while still citing 'Source: page X'. Add 3 auto-generated suggested questions after the PDF finishes analyzing.
```

3. **Compare Two PDFs Side-by-Side (Bonus)** — Paste in Code Assistant:
```text
Add an optional 'Compare second PDF' mode that highlights key differences in dates, totals, or terms between two uploaded documents.
```

### 🚀 Phase 4: GitHub Sync & Vercel Deployment (Production Workflow)

#### Step A: Sync Your App to GitHub
1. In AI Studio, open the right-side settings panel and click the **GitHub** tab.
2. Click **Create new repository**, name it `pdf-analyzer`, select **Private** (recommended), and click **Create GitHub repository**:
3. Whenever you iterate in AI Studio, return to the GitHub tab and click **Push changes to GitHub**:

#### Step B: Deploy via Vercel (Free Hobby Plan)
1. Sign in at `https://vercel.com` with GitHub → **Add New → Project** → Import `pdf-analyzer` (adjust GitHub App permissions if private).
2. Verify Vite settings (`Build: npm run build`, `Output: dist`, `Install: npm install`, `Root: ./`).
3. **CRITICAL SECURITY STEP:** Under **Environment Variables**, add `GEMINI_API_KEY` with your AI Studio key **before** clicking **Deploy**. Never commit your API key into code or GitHub!
