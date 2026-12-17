# 📋 Project 9: Voice Wrapper for Legacy CRM Text Agent (VoiceBridge)
## Requirement Document (`requirement_document.md`)
### Lead Course Director: Deepesh Jain

---

### 1. Project Scope
Take an existing multi-tool text agent (CRM lookup, note logger, follow-up task creator) and put a `gpt-live-1.1` full-duplex voice front-end in front of it via **Client Delegation**—without rewriting the underlying text agent.

### 2. Functional & Non-Functional Requirements
| ID | Requirement | Priority | Acceptance Criteria |
| :---: | :--- | :---: | :--- |
| **REQ-01** | Existing Text CRM Agent | Must Have | Standalone text agent supporting `get_account`, `log_note`, and `create_followup`. |
| **REQ-02** | Client Delegation Bridge | Must Have | `gpt-live-1.1` delegates CRM requests over sideband WebSocket without duplicating tool code. |
| **REQ-03** | Spoken Summarization | Must Have | Long CRM records are summarized into concise 1–2 sentence spoken updates. |
| **REQ-04** | Multi-Turn Context | Must Have | Rep can say *"Log a note on that account"* and bridge resolves the active account ID. |
| **REQ-05** | Live CRM Activity Feed | Nice to Have | Browser UI shows updated CRM notes and follow-up tasks in real time. |

### 3. Security, Privacy & Latency Gates
* Keep `OPENAI_API_KEY` and CRM database access strictly on the backend server.
* Validate write actions (`log_note`, `create_followup`) with explicit account ID confirmation.
* Handle text-agent timeouts gracefully with a spoken retry prompt.
