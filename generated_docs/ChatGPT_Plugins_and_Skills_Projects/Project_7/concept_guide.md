# 📘 Project 7: BrewCraft Campaign Studio — Collaborative Project Workspace
## Concept Guide (`concept_guide.md`)
### Lead Course Director: Deepesh Jain

---

### 1. Why a ChatGPT Project Workspace Instead of a Standalone Skill?
A **Q4 Product Launch Campaign** is not a one-off stateless query—it is an ongoing, multi-week initiative where copywriters, designers, and brand leads share campaign briefs, iterate on drafts across multiple chats, and preserve persistent files together.  
That makes **ChatGPT Projects** (left sidebar → **Projects**) the ideal architecture, optionally paired with connected creative plugins like **Canva**.

### 2. Enforcing Brand Voice & Anti-Cliché Rules
Project-level Custom Instructions act as an always-on brand editor:
* **Voice:** Warm, sensory, artisanal coffeehouse craft.
* **Negative Constraints:** Strictly ban corporate buzzwords (*"synergy", "disruptive", "game-changer", "leverage"*).

---

### Architectural Flow Diagram
```mermaid
flowchart TD
    Proj["ChatGPT Project: BrewCraft Winter Campaign"] --> Files["Persistent Project Files<br>(BrewCraft_Brand_Guidelines.md)"]
    Proj --> Inst["Project Instructions<br>(Artisanal Tone + Banned Words)"]
    Proj --> C1["Chat 1: Instagram & Canva Brief"]
    Proj --> C2["Chat 2: Email Newsletter"]
    Proj --> C3["Chat 3: Wholesale Pitch"]
```

### Common Production Failure Modes & How This Project Solves Them
| Failure Mode | Why Standard Prompts Fail | How `BrewCraft Winter Campaign` Prevents It |
| :--- | :--- | :--- |
| **Inconsistent Output / Drift** | Ad-hoc prompts produce different structures every run. | Packages deterministic rules & templates inside `Project Instructions`. |
| **Hallucination on Gaps** | Base LLMs guess missing rules from general training data. | Grounds strictly in `BrewCraft_Brand_Guidelines.md` and refuses unlisted claims. |
| **Security / Injection** | Untrusted user text or files hijack model behavior. | Enforces passive-data-only boundaries & explicit refusal rules. |

