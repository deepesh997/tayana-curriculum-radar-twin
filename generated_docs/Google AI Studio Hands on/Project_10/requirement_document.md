# 📋 Project 10: Lost-and-Found Local Noticeboard (FindIt)
## Requirement Document (`requirement_document.md`)
### Lead Course Director: Deepesh Jain

---

### 1. Project Scope
A community noticeboard where people post items they lost or found, with a photo, place and date. Gemini helps by describing the photo, suggesting tags, and matching new "lost" posts with existing "found" posts. Posts are saved in a database so everyone sees them.

### 2. Functional & Non-Functional Requirements
| ID | Requirement | Priority | Acceptance Criteria |
| :---: | :--- | :---: | :--- |
| **REQ-01** | Sign-In & Noticeboard Feed | Must Have | Google sign-in (or Step 8 `localStorage` switcher); cards with photo, Lost/Found badge, place, date, tags, status, filters, search. |
| **REQ-02** | AI Photo Tagging & Privacy Check | Must Have | Uploaded photo generates editable description + 3–6 tags and warns if `hasPersonalDetails` is true. |
| **REQ-03** | Database Persistence & Ownership | Must Have | Posts survive refresh and share across users; only original poster sees/uses `"Mark as returned"`. |
| **REQ-04** | Validation & Privacy Rules | Must Have | Empty title blocked cleanly; never display email or phone numbers publicly on the board. |
| **REQ-05** | AI Match Finder | Nice to Have | `"Find matches"` on Lost posts compares against Found posts and returns top 3 scored matches (`0–100` + reason). |
| **REQ-06** | Safe In-App Contact | Nice to Have | `"Contact poster"` saves in-app messages visible only to the poster in a `"Messages"` tab. |
| **REQ-07** | UI Polish & States | Nice to Have | Yellow/white community theme, hero banner, relative timestamps (`"posted 2 days ago"`), empty states, `"Returned"` ribbon. |

### 3. Security & Error-Handling Gates
* Never enable paid billing for database setup—use free tier or the Step 8 `localStorage` fallback.
* Do not expose user emails or phone numbers on the public board; warn on photos containing personal IDs.
* Never hardcode `GEMINI_API_KEY` in client code or GitHub commits; resize photos to max 1200 px.
