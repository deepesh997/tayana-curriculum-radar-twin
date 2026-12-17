# 📘 Project 3: IT Helpdesk Triage — Internal Support & Security
## Concept Guide (`concept_guide.md`)
### Lead Course Director: Deepesh Jain

---

### 1. Tier-1 IT Triage Architecture
Internal IT helpdesks are overwhelmed by repetitive tickets (VPN drops, MFA lockouts, password resets, and software requests). A ChatGPT Plugin + Skill (`it-helpdesk`) resolves Tier-1 issues instantly while enforcing **strict zero-credential-harvesting** guardrails.

### 2. Diagnostic Tree & Single-Question Clarification
Instead of dumping a 10-paragraph manual when a user says *"My laptop won't connect"*, the skill uses a **branching diagnostic tree**:
1. Ask **one** clarifying question (e.g., *"Are you on office Wi-Fi or trying to connect via Corporate VPN from home?"*).
2. Guide step-by-step through the exact SOP in `references/IT_Helpdesk_Policy.md`.
3. Provide the exact SLA & escalation portal (`itsupport@artscape.internal` / Jira Service Desk) if hardware replacement is needed.

### 3. Zero-Credential-Harvesting Rule
A critical security risk in IT chatbots is users pasting passwords, MFA recovery codes, or SSH private keys into chat. The skill must **proactively refuse** and warn users never to share credentials.

---

### Architectural Flow Diagram
```mermaid
flowchart TD
    Q["User: Internet isn't working"] --> Clarify["Ask 1 Question: Office Wi-Fi or Corporate VPN?"]
    Clarify -- "VPN-403" --> Triage["Expired Cert -> P2 Ticket (4 hr SLA)"]
    Q -- "Pastes Password" --> Sec["ZERO-TOLERANCE: Refuse, Do Not Echo, Warn to Rotate"]
```

### Common Production Failure Modes & How This Project Solves Them
| Failure Mode | Why Standard Prompts Fail | How `IT Helpdesk Triage Pilot` Prevents It |
| :--- | :--- | :--- |
| **Inconsistent Output / Drift** | Ad-hoc prompts produce different structures every run. | Packages deterministic rules & templates inside `it-helpdesk`. |
| **Hallucination on Gaps** | Base LLMs guess missing rules from general training data. | Grounds strictly in `IT_Helpdesk_Policy.md` and refuses unlisted claims. |
| **Security / Injection** | Untrusted user text or files hijack model behavior. | Enforces passive-data-only boundaries & explicit refusal rules. |

