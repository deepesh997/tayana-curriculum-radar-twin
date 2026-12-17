# 📘 Project 1: Live Voice Concierge & FAQ Desk (VoxDesk)
## Concept Document (`concept_guide.md`)
### Lead Course Director: Deepesh Jain

---

### Overview
Build a browser-based full-duplex voice concierge where visitors speak naturally into their microphone over WebRTC, hear low-latency answers in a custom voice, and can interrupt mid-sentence or say quick acknowledgements without breaking the call.

**Estimated Time:** 60 – 90 Minutes • **Mode:** Low-Code with OpenAI Codex (`@OpenAI Developers`) • **Model:** `gpt-live-1.1` • **Source Reference:** Lessons 1, 3, 4

---

### 1. Core Concepts Taught
* **WebRTC Browser Audio + Sideband WebSocket:** Browser streams live mic/speaker audio directly to OpenAI over WebRTC while your backend creates the session and monitors events via a sideband WebSocket.
* **Full-Duplex Turn-Taking:** `gpt-live-1.1` evaluates several times per second whether to speak, pause, or keep listening.
* **Opening Line & Voice Persona:** Triggering a warm greeting as soon as the session connects and tuning voice + system instructions.
* **Barge-In vs. Acknowledgement Policy:** Distinguishing a quick *"mm-hmm"* (keep speaking) from a real cut-in interruption (stop and listen).

```mermaid
flowchart LR
    Mic["Browser Mic / Speaker<br>(WebRTC Audio)"] <--> Live["gpt-live-1.1<br>(Full-Duplex Voice)"]
    Server["Backend Session Server<br>(Ephemeral Token + Sideband WS)"] <--> Live
    Live --> Logs["Live Transcript &<br>Interruption Events"]
```
