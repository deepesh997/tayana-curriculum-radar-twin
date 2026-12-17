# 📘 Project 4: Community RSVP App (Database-Backed) (RunClub RSVP)
## Concept Document (`concept_guide.md`)
### Lead Course Director: Deepesh Jain

---

### Overview
A "Running Club" style community app. Members see upcoming events, tap RSVP (Going or Not going), and see who else is coming. Organisers can add events. Data is saved in a database so it stays after the page is refreshed and is shared by all users.

**Estimated Time:** 60 – 120 Minutes • **Mode:** Google AI Studio Build Mode

---

### 1. Core Concepts Taught
* **Database-Backed Persistence:** Storing events and RSVPs in a shared database (free tier) rather than ephemeral component state.
* **Auth & Ownership Security Rules:** Enforcing one RSVP per user per event and restricting event edits/deletes to the event creator.
* **Capacity & Waitlist Logic:** Automatically routing new RSVPs to a waitlist when capacity is reached and promoting on cancellation.
* **AI Event Description Helper:** Calling Gemini to draft a friendly 2–3 sentence invitation from title, place, and date.

```mermaid
flowchart LR
    Auth["Google Sign-In<br>(or Local Fallback Switcher)"] --> Feed["Upcoming / Past<br>Events Feed"]
    Feed --> RSVP["Tap Going / Not Going<br>(or Join Waitlist)"]
    Feed --> Add["Add Event Form<br>(+ AI Write Description)"]
    RSVP --> DB["Shared Database<br>(Events + RSVPs + Rules)"]
    Add --> DB
```
