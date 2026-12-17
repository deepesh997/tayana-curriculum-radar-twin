# 📘 Project 9: Language Practice Chatbot with Role-Play (TalkBuddy)
## Concept Document (`concept_guide.md`)
### Lead Course Director: Deepesh Jain

---

### Overview
A chat app where a learner practises a language through role-play scenarios (ordering at a cafe, job interview, asking directions). The AI plays the other person, keeps replies at the learner's level, and after each learner message gently shows corrections and a better phrase.

**Estimated Time:** 60 – 90 Minutes • **Mode:** Google AI Studio Build Mode

---

### 1. Core Concepts Taught
* **Persona & Level Control:** System instructions that adapt vocabulary/length for Beginner, Intermediate, and Advanced learners.
* **Multi-Turn Conversation Memory:** Sending full conversation history with each turn so context persists.
* **Dual-Purpose JSON (`reply` + `feedback`):** Returning the in-character response, translation, gentle grammar correction, and `newWords[]` together.
* **Vocabulary Panel & Web Speech (Optional):** Deduplicating learned words into a downloadable list and adding optional TTS/STT.

```mermaid
flowchart LR
    Setup["Setup Screen<br>(Language, Level, Scenario)"] --> Chat["Chat Window<br>(AI Speaks First in Character)"]
    Chat --> Turn["User Message + History"]
    Turn --> Gemini["Gemini Flash<br>(Role-Play + Feedback Schema)"]
    Gemini --> Bubble["AI Reply + Translation Toggle<br>+ Gentle Feedback Card"]
    Gemini --> Vocab["My Words Side Panel<br>(Download List)"]
```
