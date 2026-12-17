# 📋 Project 4: Community RSVP App (Database-Backed) (RunClub RSVP)
## Requirement Document (`requirement_document.md`)
### Lead Course Director: Deepesh Jain

---

### 1. Project Scope
A "Running Club" style community app. Members see upcoming events, tap RSVP (Going or Not going), and see who else is coming. Organisers can add events. Data is saved in a database so it stays after the page is refreshed and is shared by all users.

### 2. Functional & Non-Functional Requirements
| ID | Requirement | Priority | Acceptance Criteria |
| :---: | :--- | :---: | :--- |
| **REQ-01** | Sign-In & User Identity | Must Have | `"Continue with Google"` sign-in (or free-tier `localStorage` user switcher fallback if DB unavailable). |
| **REQ-02** | Events Feed & Detail View | Must Have | Upcoming/Past event cards (title, date/time, place, description, going count, RSVP button) + attendee list. |
| **REQ-03** | Add / Edit / Delete Event | Must Have | Organiser form (title, date, time, place, description, capacity); only creator can edit/delete their event. |
| **REQ-04** | Shared Database Persistence | Must Have | Events and RSVPs persist across page refreshes and are visible to other signed-in users; 1 RSVP per user per event. |
| **REQ-05** | Capacity & Waitlist | Nice to Have | When going count equals capacity, button becomes `"Join waitlist"`; cancelling promotes first waitlisted user. |
| **REQ-06** | AI Description Writer | Nice to Have | `"Write description"` button calls Gemini with title, place, and date to generate an editable 2–3 sentence invite. |
| **REQ-07** | UI Polish & Empty States | Nice to Have | Sporty orange/white mobile-first theme, hero countdown banner, first 5 attendee avatars, share link button, empty state. |

### 3. Security & Error-Handling Gates
* Never enable paid billing for database setup—use free tier or the Step 8 `localStorage` fallback.
* Enforce security rules: users modify only their own RSVPs; only organisers edit/delete their own events.
* Never hardcode `GEMINI_API_KEY` or database secrets in visible front-end code.
