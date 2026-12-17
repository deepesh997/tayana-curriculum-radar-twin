# 📘 Project 4: TechGear Support — Customer Hardware & RMA Gatekeeper
## Concept Guide (`concept_guide.md`)
### Lead Course Director: Deepesh Jain

---

### 1. Preventing Premature RMAs via Sequential Triage
In consumer hardware support, 40%+ of returned units have "No Defect Found" because agents issue replacements before walking users through a firmware/hardware reset. A **Skill** enforces a **mandatory diagnostic sequence** before any Return Merchandise Authorization (RMA) is offered.

### 2. Safety & Financial Liability Guardrails
* **Hardware Safety Gate:** Swollen batteries, burning smells, or exposed wiring must **never** receive standard charging troubleshooting—trigger an immediate *"Unplug and stop using immediately"* warning.
* **Financial Boundary:** Never promise free replacements for out-of-warranty units (>12 months) or physical/liquid damage.

---

### Architectural Flow Diagram
```mermaid
flowchart TD
    In["Customer Issue"] --> Safe{"Swollen Battery / Smoke?"}
    Safe -- "YES" --> Stop["IMMEDIATE STOP & UNPLUG + safety@techgear.example"]
    Safe -- "NO" --> Reset["Mandatory Sequential Reset Steps"]
    Reset -- "Fixed" --> Close["Resolved (No RMA Needed)"]
    Reset -- "Still Broken" --> War{"In 12-mo Warranty & No Liquid Damage?"}
    War -- "Yes" --> RMA["Collect Serial TG-XXXX-YYYY -> rma@techgear.example"]
    War -- "No" --> Decline["Politely Decline Free Replacement"]
```

### Common Production Failure Modes & How This Project Solves Them
| Failure Mode | Why Standard Prompts Fail | How `TechGear Support Pilot` Prevents It |
| :--- | :--- | :--- |
| **Inconsistent Output / Drift** | Ad-hoc prompts produce different structures every run. | Packages deterministic rules & templates inside `techgear-support`. |
| **Hallucination on Gaps** | Base LLMs guess missing rules from general training data. | Grounds strictly in `TechGear_Troubleshooting_Guide.md` and refuses unlisted claims. |
| **Security / Injection** | Untrusted user text or files hijack model behavior. | Enforces passive-data-only boundaries & explicit refusal rules. |

