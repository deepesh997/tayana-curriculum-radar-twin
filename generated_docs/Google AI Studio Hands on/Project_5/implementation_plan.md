# 🛠️ Project 5: Recipe Card Digitizer (Photo to Structured Recipe) (CardCook)
## Step-by-Step Implementation Plan (`implementation_plan.md`)
### Lead Course Director: Deepesh Jain

---

### Phase 1: Create App & Send Starter Prompt
1. Open `https://aistudio.google.com` → **BUILD → New app** (enable Google Drive when prompted), select the default **Gemini Flash** model, and rename the project to **`Recipe Card Digitizer`**.

2. Switch the mode selector to **`Plan mode`** (*Create a plan before making changes*), paste the **Starter Prompt** below, and press Enter:
```text
Build a web app called "CardCook", a recipe card digitizer.

UPLOAD
- A drag-and-drop area and file picker that accept JPG and PNG.
- Show a preview of the image after upload.
- A "Digitize recipe" button.

BEHAVIOUR
- Send the image to the Gemini API with the system instruction below and ask for JSON output that follows a fixed schema.
- Show a loading state while Gemini reads the card.
- Show the result as a recipe card: title, servings, prep time, cook time, ingredients table (quantity, unit, item), and numbered steps.
- Every field must be editable.
- If the image is not a recipe or is unreadable, show a friendly message and ask the user to try a clearer photo.

DESIGN
- Warm, kitchen feel: cream background, tomato red accent.
- Card layout that looks good on mobile and prints cleanly.

SYSTEM INSTRUCTION FOR GEMINI
You read photos of recipe cards. Extract only what is written. Keep the original quantities and units. If a word is unclear, write it with a question mark, for example "2 tsp jeera?". Never invent ingredients or steps. If the image is not a recipe, say so.
```

### Phase 2: Enforce Structured JSON Output (`responseSchema`)
Paste this follow-up prompt into the Build chat to lock down predictable behavior and structure:
```text
Make the Gemini call return JSON only, using this schema:
{
  "isRecipe": boolean,
  "title": string,
  "servings": number,
  "prepMinutes": number,
  "cookMinutes": number,
  "ingredients": [ { "quantity": number, "unit": string, "item": string } ],
  "steps": [string],
  "unclearParts": [string],
  "notes": string
}
Parse safely. If parsing fails, retry once, then show an error.
```

### Phase 3: Iterate Features & Polish UI
Because the first build often skips or simplifies requirements, run these follow-up prompts **one at a time** in Code Assistant and test **Preview** after each build:
#### Step A: Complete Any Requirements Missed in the First Build
Run these targeted prompts one at a time if your initial build skipped validation, error handling, or core rules:
1. **Enforce Image Validation & Non-Recipe Detection** — Paste in Code Assistant:
```text
Only accept JPG and PNG files (show a friendly error for PDF/.txt with zero API calls) and resize images above 1600 px before sending. If isRecipe is false, display 'This does not look like a recipe' and ask for a clearer photo.
```

2. **Make Every Field Editable & Flag Unclear Words** — Paste in Code Assistant:
```text
Ensure Title, Servings, Prep/Cook time, every Ingredient row (quantity, unit, item), and every numbered Step are editable inputs, and mark unclear handwriting with '?' highlighted clearly.
```

#### Step B: Add Iterative Features & Polish UI

1. **Add Serving Scaler** — Paste in Code Assistant:
```text
Add a servings control (minus, number, plus). When the number changes, scale all ingredient quantities proportionally and show nicely rounded values (for example 0.5 as 1/2).
```

2. **Add Download and Print** — Paste in Code Assistant:
```text
Add "Download as text" and "Print card" buttons. The print view shows only the recipe, no buttons, on one page.
```

3. **Polish the UI** — Paste in Code Assistant:
```text
Add a hero tagline: "Turn grandma's recipe card into a clean digital one", show a skeleton loader while digitizing, highlight unclear words in yellow so the user can fix them, and add a "Try with sample image" button.
```


#### Step C: Hardening & Bonus Extension Prompts
Use these additional prompts to harden edge cases (JSON retries, rate limits) and add bonus features:
1. **Fraction Formatting, Retry & Mobile Camera Polish** — Paste in Code Assistant:
```text
Strip markdown fences before parsing JSON, retry once on failure, format scaled decimals cleanly as kitchen fractions (0.25 -> 1/4, 0.5 -> 1/2, 0.75 -> 3/4), and ensure the upload picker supports mobile camera capture.
```

2. **Unit Converter (Metric <-> US Cups/Oz) (Bonus)** — Paste in Code Assistant:
```text
Add a toggle to convert ingredient quantities between metric (grams/ml) and US customary units (cups/tbsp/oz) while keeping original values recoverable.
```

3. **Dietary Tagging & Nutrition Estimate (Bonus)** — Paste in Code Assistant:
```text
Ask Gemini to also return dietary tags (Vegetarian, Vegan, Gluten-Free, Dairy-Free) and an approximate per-serving calorie estimate badge.
```

### 🚀 Phase 4: GitHub Sync & Vercel Deployment (Production Workflow)

#### Step A: Sync Your App to GitHub
1. In AI Studio, open the right-side settings panel and click the **GitHub** tab.
2. Click **Create new repository**, name it `recipe-card-digitizer`, select **Private** (recommended), and click **Create GitHub repository**:
3. Whenever you iterate in AI Studio, return to the GitHub tab and click **Push changes to GitHub**:

#### Step B: Deploy via Vercel (Free Hobby Plan)
1. Sign in at `https://vercel.com` with GitHub → **Add New → Project** → Import `recipe-card-digitizer` (adjust GitHub App permissions if private).
2. Verify Vite settings (`Build: npm run build`, `Output: dist`, `Install: npm install`, `Root: ./`).
3. **CRITICAL SECURITY STEP:** Under **Environment Variables**, add `GEMINI_API_KEY` with your AI Studio key **before** clicking **Deploy**. Never commit your API key into code or GitHub!
