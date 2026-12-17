# 📘 Project 7: Meeting Notes to Action Items (ActionPad)
## Concept Document (`concept_guide.md`)
### Lead Course Director: Deepesh Jain

---

### Overview
A web app where a user pastes meeting notes or a transcript (or uploads a text file). Gemini returns a short summary, decisions, and an action-item table with owner, task, due date and priority. The user can tick items off, edit them and export.

**Estimated Time:** 45 – 90 Minutes • **Mode:** Google AI Studio Build Mode

---

### 1. Core Concepts Taught
* **Extracting Structure from Messy Transcripts:** Turning unstructured chat/meeting notes into Summary, Decisions, and Action Items.
* **Honest Null Handling:** Representing missing owners or dates as `null` (`"Unassigned"` / `"No date"`) instead of guessing.
* **Relative Date Resolution:** Resolving phrases like `"next Friday"` against an optional meeting date.
* **Interactive Checklist & Export:** Editable action rows, done checkboxes, CSV export, and AI follow-up email drafting.

```mermaid
flowchart LR
    Notes["Meeting Notes / .txt<br>(+ Optional Date/Attendees)"] --> Gemini["Gemini Flash<br>(Secretary Prompt + Schema)"]
    Gemini --> Output["Summary + Decisions +<br>Interactive Action Table"]
    Output --> Track["Tick Done / Group by Owner"] & Export["CSV / Follow-up Email Draft"]
```
