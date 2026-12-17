# 📋 Project 9: Language Practice Chatbot with Role-Play (TalkBuddy)
## Requirement Document (`requirement_document.md`)
### Lead Course Director: Deepesh Jain

---

### 1. Project Scope
A chat app where a learner practises a language through role-play scenarios (ordering at a cafe, job interview, asking directions). The AI plays the other person, keeps replies at the learner's level, and after each learner message gently shows corrections and a better phrase.

### 2. Functional & Non-Functional Requirements
| ID | Requirement | Priority | Acceptance Criteria |
| :---: | :--- | :---: | :--- |
| **REQ-01** | Setup Screen | Must Have | Dropdowns for Practice language, Level (Beginner/Intermediate/Advanced), Scenario (Cafe/Interview/Directions/Custom), Start button. |
| **REQ-02** | Multi-Turn Role-Play Chat | Must Have | AI speaks first in character; full chat history sent each turn; `"New conversation"` reset button. |
| **REQ-03** | Feedback Card & Translation | Must Have | Under each user message: corrected sentence, one-line reason, better phrase tip; toggle for English translation of AI replies. |
| **REQ-04** | Validation & Empty Message | Must Have | Empty message shows friendly prompt without calling Gemini. |
| **REQ-05** | Vocabulary Side Panel | Nice to Have | `"My words"` panel deduplicating `newWords[]` with meanings + `"Download list"` button. |
| **REQ-06** | Speech Synthesis / STT (Optional) | Nice to Have | Speaker button reads AI reply aloud; optional microphone button for voice input. |
| **REQ-07** | UI Polish & Summary | Nice to Have | Scenario icon cards, typing dots indicator, end-of-session summary (mistakes & words learned), dark mode toggle. |

### 3. Security & Error-Handling Gates
* Never hardcode `GEMINI_API_KEY` in client code or GitHub commits.
* Validate non-empty user message before calling Gemini.
* Parse JSON safely with 1 automatic retry before showing an error banner.
