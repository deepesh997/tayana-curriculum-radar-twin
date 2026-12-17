# 📘 Project 5: Recipe Card Digitizer (Photo to Structured Recipe) (CardCook)
## Concept Document (`concept_guide.md`)
### Lead Course Director: Deepesh Jain

---

### Overview
A web app where a user uploads a photo of a handwritten or printed recipe card. Gemini reads the image and returns a clean recipe: title, servings, time, ingredients with quantities, and numbered steps. The user can edit the result, scale servings, and download it.

**Estimated Time:** 45 – 90 Minutes • **Mode:** Google AI Studio Build Mode

---

### 1. Core Concepts Taught
* **Multimodal Image Understanding:** Sending JPG/PNG recipe card photos to Gemini Vision to extract structured fields.
* **Editable Structured Forms from JSON:** Binding `ingredients[]` and `steps[]` to live editable inputs instead of static text.
* **Honest Uncertainty Handling:** Flagging unreadable handwriting (`unclearParts[]` / `?`) in yellow rather than guessing ingredients.
* **Client-Side Serving Scaling & Print CSS:** Proportionally scaling quantities (e.g., `0.5` → `1/2`) and formatting a clean 1-page print view.

```mermaid
flowchart LR
    Photo["Recipe Card Photo<br>(JPG / PNG + Preview)"] --> Gemini["Gemini Flash<br>(Vision + Recipe Schema)"]
    Gemini -- "isRecipe = true" --> Card["Editable Recipe Card<br>(Yellow Unclear Highlights)"]
    Gemini -- "isRecipe = false" --> Err["Friendly Not-a-Recipe Error"]
    Card --> Scale["Servings Scaler (- / +)"] & Export["Download .txt / Print Card"]
```
