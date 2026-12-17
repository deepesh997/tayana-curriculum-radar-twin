# 📋 Project 6: Customer Support Reply Drafter (Tone Control) (ReplyRight)
## Requirement Document (`requirement_document.md`)
### Lead Course Director: Deepesh Jain

---

### 1. Project Scope
A web app where a support agent pastes a customer message, picks a tone (Friendly, Formal, Apologetic, Concise) and optional company facts. Gemini drafts a reply, flags the customer's mood and issue type, and the agent can edit and copy it.

### 2. Functional & Non-Functional Requirements
| ID | Requirement | Priority | Acceptance Criteria |
| :---: | :--- | :---: | :--- |
| **REQ-01** | Message, Facts & Tone Input | Must Have | Customer message box, Company facts box, 4 tone buttons (Friendly, Formal, Apologetic, Concise), Draft reply button. |
| **REQ-02** | Triage Labels & Policy Grounding | Must Have | Displays mood, topic, urgency badges; replies use only provided facts without invented promises. |
| **REQ-03** | Editable Reply & Copy | Must Have | Editable draft textarea with Copy button and `"Copied"` confirmation toast. |
| **REQ-04** | Validation & Empty State | Must Have | Empty customer message shows friendly error with zero API calls made. |
| **REQ-05** | 3 Alternative Drafts | Nice to Have | `"More options"` button returns 3 reply variants in tabs for the agent to select. |
| **REQ-06** | Language Match Toggle | Nice to Have | `"Reply in customer's language"` toggle detects input language and drafts in that language. |
| **REQ-07** | UI Polish & Samples | Nice to Have | Two-column desktop layout, example message chips, coloured mood/urgency badges, word count, Clear button. |

### 3. Security & Error-Handling Gates
* Never hardcode `GEMINI_API_KEY` in client code or GitHub commits.
* Validate non-empty customer message before calling Gemini.
* Parse JSON safely with 1 automatic retry before showing an error banner.
