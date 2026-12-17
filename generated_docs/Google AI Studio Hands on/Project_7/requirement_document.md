# 📋 Project 7: Meeting Notes to Action Items (ActionPad)
## Requirement Document (`requirement_document.md`)
### Lead Course Director: Deepesh Jain

---

### 1. Project Scope
A web app where a user pastes meeting notes or a transcript (or uploads a text file). Gemini returns a short summary, decisions, and an action-item table with owner, task, due date and priority. The user can tick items off, edit them and export.

### 2. Functional & Non-Functional Requirements
| ID | Requirement | Priority | Acceptance Criteria |
| :---: | :--- | :---: | :--- |
| **REQ-01** | Notes Input & Optional Metadata | Must Have | Large paste box + `.txt` upload; optional meeting title, meeting date, and comma-separated attendees. |
| **REQ-02** | Summary, Decisions & Action Table | Must Have | Displays summary, bulleted decisions, and editable action table (checkbox, task, owner, due date, priority). |
| **REQ-03** | Null Owner/Date Honesty | Must Have | Unstated owners/dates render in grey as `"Unassigned"` / `"No date"`; relative dates resolved when meeting date given. |
| **REQ-04** | Validation & Empty State | Must Have | Empty notes trigger friendly error with zero API calls; notes with zero actions still show summary. |
| **REQ-05** | Copy Text & CSV Export | Nice to Have | `"Copy as text"` and `"Download CSV"` (`task, owner, due date, priority, done`). |
| **REQ-06** | Follow-Up Email Draft | Nice to Have | `"Draft follow-up email"` calls Gemini to write an editable summary + per-owner action email with Copy button. |
| **REQ-07** | UI Polish & Grouping | Nice to Have | Clean white/teal office UI, sample notes button, `"X of Y done"` progress, group-by-owner toggle, strikethrough on done. |

### 3. Security & Error-Handling Gates
* Never hardcode `GEMINI_API_KEY` in client code or GitHub commits.
* Validate non-empty notes before calling Gemini.
* Parse JSON safely with 1 automatic retry before showing an error banner.
