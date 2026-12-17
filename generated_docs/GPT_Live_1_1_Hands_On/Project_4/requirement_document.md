# 📋 Project 4: Deterministic IT Helpdesk Router (DeskRoute)
## Requirement Document (`requirement_document.md`)
### Lead Course Director: Deepesh Jain

---

### 1. Project Scope
Build an IT Helpdesk voice agent using `gpt-live-1.1` and **Built-In Delegation with Decisions**. Instead of letting an LLM guess which tools to call, deterministic **Decisions** triggers inspect the conversation and route callers into strict workflows (Password Reset, VPN Outage Check, or Tier-2 Escalation).

### 2. Functional & Non-Functional Requirements
| ID | Requirement | Priority | Acceptance Criteria |
| :---: | :--- | :---: | :--- |
| **REQ-01** | WebRTC Voice Helpdesk UI | Must Have | Voice call interface + live Routing Decision & Ticket Log panel. |
| **REQ-02** | Decisions Trigger Configuration | Must Have | Configure Decisions triggers to classify `issue_type` (`password`, `vpn`, `hardware`, `other`) and `severity`. |
| **REQ-03** | Deterministic Route Execution | Must Have | Each classified route executes its exact backend handler and returns structured status to `gpt-live-1.1`. |
| **REQ-04** | Transcript Trigger Firing | Must Have | Trigger fires automatically when employee ID and issue description are captured. |
| **REQ-05** | Live Routing Audit Panel | Nice to Have | UI displays which Decisions rule fired, extracted fields, and created ticket ID. |

### 3. Security, Privacy & Latency Gates
* Keep `OPENAI_API_KEY` and internal IT workflow endpoints strictly on the backend server.
* Validate `employee_id` format before triggering sensitive actions like password reset.
* Never allow prompt injection in voice transcripts to bypass Decisions routing rules.
