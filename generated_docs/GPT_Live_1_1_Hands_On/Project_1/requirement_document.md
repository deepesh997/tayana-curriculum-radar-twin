# 📋 Project 1: Live Voice Concierge & FAQ Desk (VoxDesk)
## Requirement Document (`requirement_document.md`)
### Lead Course Director: Deepesh Jain

---

### 1. Project Scope
Build a browser-based full-duplex voice concierge where visitors speak naturally into their microphone over WebRTC, hear low-latency answers in a custom voice, and can interrupt mid-sentence or say quick acknowledgements without breaking the call.

### 2. Functional & Non-Functional Requirements
| ID | Requirement | Priority | Acceptance Criteria |
| :---: | :--- | :---: | :--- |
| **REQ-01** | Microphone & WebRTC Connect | Must Have | Connect button requests mic permission, fetches ephemeral session from backend, and establishes WebRTC audio. |
| **REQ-02** | Sideband WebSocket Monitor | Must Have | Backend opens sideband WebSocket using session ID to log live transcripts and send session updates. |
| **REQ-03** | Custom Voice & Opening Line | Must Have | Agent greets caller immediately on connect using configured voice and FAQ persona. |
| **REQ-04** | Full-Duplex Barge-In | Must Have | Speaking over the agent stops its current output cleanly and responds to the new question. |
| **REQ-05** | Acknowledgement Tolerance | Nice to Have | Short *"mm-hmm"* / *"okay"* backchannels do not derail or restart the agent's answer. |
| **REQ-06** | Mute & End-Call Controls | Must Have | Clean UI buttons to mute mic, view live transcript, and hang up without orphan sessions. |

### 3. Security, Privacy & Latency Gates
* Never expose `OPENAI_API_KEY` in browser JavaScript—mint ephemeral client secrets on the backend server only.
* Handle denied microphone permissions and WebRTC ICE failures with a clear, friendly UI message.
* Close both the WebRTC peer connection and sideband WebSocket cleanly when the user ends the call.
