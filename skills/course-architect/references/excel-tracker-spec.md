# Excel Curriculum Tracker Specification (`.xlsx` Only)

## Rules
* **Format:** Always generate `.xlsx` using `openpyxl`. **Never** create `.csv` files unless explicitly requested by the user.
* **Styling:**
  * Row 1: Bold Course Title (14pt Navy `#1B365D`).
  * Row 2: Italic Subtitle (Model, Build Tool, Lead Course Director).
  * Row 4: Frozen Header Row (`ws.freeze_panes = "A5"`), Navy fill `#1B365D`, white bold text, wrapped & centered.
  * Alternating data rows (`#FFFFFF` / `#F7F9FC`), thin `#CBD5E0` borders, wrapped text, explicit column widths and row heights.

## Recommended Sheets
1. **Main Curriculum / Projects Tab** (`#`, `Course`, `Target Audience`, `Project / Module Title`, `Key Technical Focus`, `Build Method / Source`, `Est. Time (min)`, `Prompt Count`, `Deliverables`, `Path / URL`).
2. **Assets & References Tab** (when source PDFs, videos, labs, or image archives exist).
3. **Executive Summary Tab** (Total Units, Total Time, Embedded Screenshots, Target Model, Course Director).
