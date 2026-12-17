# 📘 Project 9: B2B Sales MEDDPICC Qualifier — Deal Coaching & Scoring
## Concept Guide (`concept_guide.md`)
### Lead Course Director: Deepesh Jain

---

### 1. Structured Deal Qualification via Skills
Enterprise sales reps often write optimistic deal summaries (*"Great call, they love it!"*) while hiding fatal gaps—no **Economic Buyer** access, no quantified **Metrics**, and no **Paper Process** timeline.  
A **MEDDPICC Coaching Skill** (`meddpicc-sales`) forces objective, rubric-driven scoring of raw call transcripts, outputting both a human coaching brief and structured JSON for CRM logging.

### 2. The 8 MEDDPICC Pillars
**M**etrics • **E**conomic Buyer • **D**ecision Criteria • **D**ecision Process • **P**aper Process • **I**mplied Pain • **C**hampion • **C**ompetition.

---

### Architectural Flow Diagram
```mermaid
flowchart LR
    Tr["Raw Call Transcript"] --> Eval["Evaluate 8 MEDDPICC Pillars"]
    Eval -- "Quoted Proof" --> Pts["Award Weighted Points"]
    Eval -- "No Proof" --> Zero["Score 0 + [MISSING EVIDENCE]"]
    Pts & Zero --> Stage{"Total Score"}
    Stage -- ">= 80" --> Com["Commit"]
    Stage -- "55-79" --> Up["Upside"]
    Stage -- "< 55" --> Risk["At Risk + 3 Gap Questions"]
```

### Common Production Failure Modes & How This Project Solves Them
| Failure Mode | Why Standard Prompts Fail | How `MEDDPICC Deal Qualifier Pilot` Prevents It |
| :--- | :--- | :--- |
| **Inconsistent Output / Drift** | Ad-hoc prompts produce different structures every run. | Packages deterministic rules & templates inside `meddpicc-sales`. |
| **Hallucination on Gaps** | Base LLMs guess missing rules from general training data. | Grounds strictly in `MEDDPICC_Scoring_Rubric.md` and refuses unlisted claims. |
| **Security / Injection** | Untrusted user text or files hijack model behavior. | Enforces passive-data-only boundaries & explicit refusal rules. |

