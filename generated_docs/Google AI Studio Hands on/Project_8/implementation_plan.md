# 🛠️ Project 8: Expense Receipt Reader (Image to Table) (ReceiptBox)
## Step-by-Step Implementation Plan (`implementation_plan.md`)
### Lead Course Director: Deepesh Jain

---

### Phase 1: Create App & Send Starter Prompt
1. Open `https://aistudio.google.com` → **BUILD → New app** (enable Google Drive when prompted), select the default **Gemini Flash** model, and rename the project to **`Expense Receipt Reader`**.

2. Switch the mode selector to **`Plan mode`** (*Create a plan before making changes*), paste the **Starter Prompt** below, and press Enter:
```text
Build a web app called "ReceiptBox", an expense receipt reader.

UPLOAD
- Drag-and-drop area and file picker for JPG and PNG, multiple files.
- Show thumbnails of uploaded receipts with a status (waiting, reading, done, failed).

BEHAVIOUR
- Send each image to the Gemini API with the system instruction below and ask for JSON that follows a fixed schema.
- Add each result as a row in an Expenses table: date, merchant, category, tax, total, status.
- Clicking a row opens the line items and the receipt image.
- If a receipt is not readable or not a receipt, mark it failed with a clear reason and keep the others.

DESIGN
- Clean finance look, white with a green accent, tabular numbers right-aligned, mobile friendly.

SYSTEM INSTRUCTION FOR GEMINI
You read photos of receipts. Extract only what is printed. Copy numbers exactly. Use the currency shown on the receipt. If the date is unclear, return null. Never guess an amount. If the image is not a receipt, say so. Pick one category: Food, Travel, Office, Utilities, Shopping, Other.
```

### Phase 2: Enforce Structured JSON Output (`responseSchema`)
Paste this follow-up prompt into the Build chat to lock down predictable behavior and structure:
```text
Make the Gemini call return JSON only, using this schema:
{
  "isReceipt": boolean,
  "merchant": string,
  "date": string | null,
  "currency": string,
  "category": string,
  "items": [ { "name": string, "quantity": number, "price": number } ],
  "tax": number,
  "total": number,
  "readabilityNote": string
}
Parse safely. If parsing fails, retry once, then mark the receipt failed.
```

### Phase 3: Iterate Features & Polish UI
Because the first build often skips or simplifies requirements, run these follow-up prompts **one at a time** in Code Assistant and test **Preview** after each build:
#### Step A: Complete Any Requirements Missed in the First Build
Run these targeted prompts one at a time if your initial build skipped validation, error handling, or core rules:
1. **Enforce Multi-File Status & Non-Receipt Handling** — Paste in Code Assistant:
```text
Track each uploaded JPG/PNG thumbnail with its own status (waiting, reading, done, failed). If an image is unreadable or not a receipt (isReceipt=false), mark only that row failed with readabilityNote while processing the other receipts.
```

2. **Enforce Receipt Detail Drawer & Clean Formatting** — Paste in Code Assistant:
```text
Clicking any row in the Expenses table must open the full line-item breakdown alongside the uploaded receipt image. Format dates as YYYY-MM-DD and include the currency code (e.g., INR, USD).
```

#### Step B: Add Iterative Features & Polish UI

1. **Add Arithmetic Mismatch Check** — Paste in Code Assistant:
```text
After reading, compute the sum of item prices times quantities plus tax. If it differs from the total by more than 1 unit, show a yellow warning icon on the row with the difference.
```

2. **Add Edits, Category Totals & CSV** — Paste in Code Assistant:
```text
Let me edit any cell in the Expenses table, show totals by category at the top as small cards, and add a "Download CSV" button with date, merchant, category, tax, total, currency.
```

3. **Polish the UI** — Paste in Code Assistant:
```text
Add a "Try with sample receipt" button, show a skeleton loader while reading, add a date range filter and a search box for merchants, and add a delete button per row.
```


#### Step C: Hardening & Bonus Extension Prompts
Use these additional prompts to harden edge cases (JSON retries, rate limits) and add bonus features:
1. **JSON Retry, Currency Normalization & Duplicate Warning** — Paste in Code Assistant:
```text
Strip markdown fences before JSON.parse(), retry once on parse failure, standardize currency codes (INR, USD, EUR), and warn if two uploaded receipts have the exact same merchant, date, and total.
```

2. **Monthly Spending Summary Chart (Bonus)** — Paste in Code Assistant:
```text
Add a simple horizontal bar chart above the Expenses table showing total spend by category and percentage of total expenses.
```

3. **Base Currency Conversion (Bonus)** — Paste in Code Assistant:
```text
Add a 'Convert all to Base Currency (INR/USD)' option using editable exchange rates so multi-currency trips sum into one grand total.
```

### 🚀 Phase 4: GitHub Sync & Vercel Deployment (Production Workflow)

#### Step A: Sync Your App to GitHub
1. In AI Studio, open the right-side settings panel and click the **GitHub** tab.
2. Click **Create new repository**, name it `expense-receipt-reader`, select **Private** (recommended), and click **Create GitHub repository**:
3. Whenever you iterate in AI Studio, return to the GitHub tab and click **Push changes to GitHub**:

#### Step B: Deploy via Vercel (Free Hobby Plan)
1. Sign in at `https://vercel.com` with GitHub → **Add New → Project** → Import `expense-receipt-reader` (adjust GitHub App permissions if private).
2. Verify Vite settings (`Build: npm run build`, `Output: dist`, `Install: npm install`, `Root: ./`).
3. **CRITICAL SECURITY STEP:** Under **Environment Variables**, add `GEMINI_API_KEY` with your AI Studio key **before** clicking **Deploy**. Never commit your API key into code or GitHub!
