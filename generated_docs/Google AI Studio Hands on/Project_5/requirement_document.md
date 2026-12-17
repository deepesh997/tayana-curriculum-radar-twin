# 📋 Project 5: Recipe Card Digitizer (Photo to Structured Recipe) (CardCook)
## Requirement Document (`requirement_document.md`)
### Lead Course Director: Deepesh Jain

---

### 1. Project Scope
A web app where a user uploads a photo of a handwritten or printed recipe card. Gemini reads the image and returns a clean recipe: title, servings, time, ingredients with quantities, and numbered steps. The user can edit the result, scale servings, and download it.

### 2. Functional & Non-Functional Requirements
| ID | Requirement | Priority | Acceptance Criteria |
| :---: | :--- | :---: | :--- |
| **REQ-01** | Image Upload & Preview | Must Have | Drag-and-drop and picker for JPG/PNG with thumbnail preview; friendly error for non-image files. |
| **REQ-02** | Structured Recipe Extraction | Must Have | Extracts title, servings, prep/cook time, ingredients (`quantity`, `unit`, `item`), numbered steps, and `unclearParts[]`. |
| **REQ-03** | Editable Fields & Honesty | Must Have | Every field is editable; unclear words marked with `?`; non-recipe photos rejected kindly via `isRecipe: false`. |
| **REQ-04** | Servings Scaler | Nice to Have | Minus/number/plus control scales all ingredient quantities proportionally and formats clean fractions. |
| **REQ-05** | Download & Print View | Nice to Have | `"Download as text"` and `"Print card"` buttons; print layout hides buttons and fits on one page. |
| **REQ-06** | UI Polish & Samples | Nice to Have | Warm cream/tomato-red kitchen palette, skeleton loader, yellow highlights on unclear words, `"Try with sample image"` button. |

### 3. Security & Error-Handling Gates
* Never hardcode `GEMINI_API_KEY` in client code or GitHub commits.
* Validate image MIME type (JPG/PNG only) and resize large images (max 1600 px) before sending.
* Parse JSON safely with 1 automatic retry before showing a user-friendly error.
