# 📋 Project 3: Appointment Booking Voice Assistant (SlotSync)
## Requirement Document (`requirement_document.md`)
### Lead Course Director: Deepesh Jain

---

### 1. Project Scope
Build an interactive voice scheduling assistant using `gpt-live-1.1` and **Built-In Delegation with Responses**. When a caller asks to book, reschedule, or check availability, `gpt-live-1.1` delegates reasoning and custom calendar tool execution to the Responses backend and speaks the confirmed slot back.

### 2. Functional & Non-Functional Requirements
| ID | Requirement | Priority | Acceptance Criteria |
| :---: | :--- | :---: | :--- |
| **REQ-01** | WebRTC Voice Booking UI | Must Have | Browser voice call interface + live schedule/bookings table. |
| **REQ-02** | Built-In Responses Delegation | Must Have | `gpt-live-1.1` delegates scheduling queries to Responses with custom function tools. |
| **REQ-03** | Availability Check Tool | Must Have | `check_slots(date, service)` returns open time slots without inventing availability. |
| **REQ-04** | Book & Cancel Tools | Must Have | `book_slot(name, date, time, service)` prevents double-booking and persists to `bookings.json`. |
| **REQ-05** | Relative Date Resolution | Must Have | Handles *"next Tuesday at 3 PM"* accurately relative to current server date. |
| **REQ-06** | Error & Conflict Recovery | Must Have | If requested slot is taken, suggests the 2 nearest open slots. |

### 3. Security, Privacy & Latency Gates
* Keep `OPENAI_API_KEY` and calendar storage strictly on the backend server.
* Validate slot boundaries (business hours, no past dates, no double-booking) inside backend tool code.
* Never confirm a booking verbally unless `book_slot` returns `status: "confirmed"`.
