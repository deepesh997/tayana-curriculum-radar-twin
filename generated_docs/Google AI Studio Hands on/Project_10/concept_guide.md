# 📘 Project 10: Lost-and-Found Local Noticeboard (FindIt)
## Concept Document (`concept_guide.md`)
### Lead Course Director: Deepesh Jain

---

### Overview
A community noticeboard where people post items they lost or found, with a photo, place and date. Gemini helps by describing the photo, suggesting tags, and matching new "lost" posts with existing "found" posts. Posts are saved in a database so everyone sees them.

**Estimated Time:** 60 – 120 Minutes • **Mode:** Google AI Studio Build Mode

---

### 1. Core Concepts Taught
* **Database + Multimodal AI Synergy:** Persisting community posts in a shared database while using Gemini Vision to auto-tag uploaded item photos.
* **Privacy & Personal-Detail Guardrails:** Detecting visible IDs, card numbers, or phone numbers (`hasPersonalDetails: true`) and warning before posting.
* **AI Cross-Post Matching:** Scoring a Lost post against all Found posts (`0–100` + one-line reason) to surface top 3 candidates.
* **Safe In-App Messaging:** Letting users contact posters via database-backed private messages without exposing emails or phone numbers.

```mermaid
flowchart LR
    Post["New Lost/Found Post<br>(Photo Upload)"] --> Vision["Gemini Vision<br>(Description + Tags + Privacy Check)"]
    Vision --> DB["Shared Database<br>(Posts + Safe Messages)"]
    DB --> Board["Noticeboard Feed<br>(Filter / Search / Returned)"]
    Board --> Match["Find Matches (Lost -> Found)<br>Top 3 Scored Cards"]
```
