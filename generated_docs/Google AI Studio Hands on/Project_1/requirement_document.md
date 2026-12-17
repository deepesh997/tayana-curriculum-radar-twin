# 📋 Project 1: 3-Day Travel Itinerary Generator (TripSketch)
## Requirement Document (`requirement_document.md`)
### Lead Course Director: Deepesh Jain

---

### 1. Project Scope
Build a clean travel planner web app where a user enters a city, days (1–7, default 3), interests, budget, and pace, and Gemini returns a structured JSON itinerary with Morning/Afternoon/Evening blocks, costs, and tips.

### 2. Functional & Non-Functional Requirements
| ID | Requirement | Priority | Acceptance Criteria |
| :---: | :--- | :---: | :--- |
| **REQ-01** | Input Form | Must Have | City (required), Days (1–7, default 3), Interests chips, Budget (Low/Med/High), Pace. |
| **REQ-02** | Loading & Empty State | Must Have | Clear initial empty state + loading spinner while Gemini generates. |
| **REQ-03** | Structured JSON Cards | Must Have | Day cards with Morning, Afternoon, Evening (time, place, description, cost, tip). |
| **REQ-04** | Cost Totals | Must Have | Daily cost subtotal per card + overall trip total in local currency (marked as estimates). |
| **REQ-05** | Error Handling | Must Have | Empty city or API failure displays friendly error without crashing. |
| **REQ-06** | Regenerate Single Day | Nice to Have | Re-runs Gemini for one day without changing other days or repeating places. |
| **REQ-07** | Copy / Download `.txt` | Nice to Have | Copies readable plain-text plan with `"Copied"` toast + `.txt` download. |

### 3. Security & Error-Handling Gates
* Never hardcode `GEMINI_API_KEY` in client code or GitHub commits.
* Validate empty/invalid user inputs before calling Gemini.
* Parse JSON safely with 1 automatic retry and a user-friendly fallback error banner.
