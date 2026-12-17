# 📘 Project 1: 3-Day Travel Itinerary Generator (TripSketch)
## Concept Document (`concept_guide.md`)
### Lead Course Director: Deepesh Jain

---

### Overview
Build a clean travel planner web app where a user enters a city, days (1–7, default 3), interests, budget, and pace, and Gemini returns a structured JSON itinerary with Morning/Afternoon/Evening blocks, costs, and tips.

**Estimated Time:** 45 – 90 Minutes • **Mode:** Google AI Studio Build Mode

---

### 1. Core Concepts Taught
* **System Instructions vs. Prompt:** Give Gemini a standing role (*"You are an expert local travel planner..."*) so it groups nearby places on the same day and avoids unrealistic cross-city commutes.
* **Structured JSON Output (`responseSchema`):** Free-form Markdown breaks UI cards. Enforcing a strict JSON schema (`city`, `currency`, `days[]`, `totalCost`, `tips[]`) guarantees predictable rendering.
* **Single-Day Regeneration:** Sending the rest of the itinerary as context when regenerating Day 2 prevents duplicate attractions.

```mermaid
flowchart LR
    Form["User Form<br>(City, Days, Interests, Budget, Pace)"] --> Gemini["Gemini Flash<br>(System Inst + JSON Schema)"]
    Gemini -- "Valid JSON" --> Cards["Day Cards + Daily/Trip Totals"]
    Gemini -- "Parse Error" --> Retry["Retry Once -> Friendly Error"]
    Cards --> Regen["Regenerate Single Day"] & Export["Copy / Download .txt"]
```
