# 📘 Project 6: SAP P2P Guide — Enterprise ERP Functional Support
## Concept Guide (`concept_guide.md`)
### Lead Course Director: Deepesh Jain

---

### 1. Guidance-Only ERP Assistants
In enterprise SAP S/4HANA environments, functional analysts and buyers frequently get stuck on **Procure-to-Pay (P2P)** transaction codes (`ME51N`, `ME21N`, `MIGO`, `MIRO`) and **3-way matching** exceptions.  
A **guidance-only Skill** (`p2p-guide`) accelerates onboarding without risking unauthorized financial postings or bypassing Segregation of Duties (SoD).

### 2. The 3-Way Match Rule
Before an Accounts Payable invoice (`MIRO`) is cleared for payment, SAP checks three documents:
1. **Purchase Order (PO — `ME21N`):** Price & quantity ordered.
2. **Goods Receipt (GR — `MIGO`):** Quantity physically received.
3. **Invoice Receipt (IR — `MIRO`):** Price & quantity billed by vendor.

---

### Architectural Flow Diagram
```mermaid
flowchart LR
    PR["ME51N / ME54N<br>Purchase Req"] --> PO["ME21N<br>Purchase Order"]
    PO --> GR["MIGO (101)<br>Goods Receipt"]
    GR --> IR["MIRO<br>3-Way Match"]
    IR -- "Variance <= 5% & $100" --> Pay["Cleared for Payment"]
    IR -- "Exceeds Tolerance" --> Block["Blocked -> AP Review (MRBR)"]
```

### Common Production Failure Modes & How This Project Solves Them
| Failure Mode | Why Standard Prompts Fail | How `SAP P2P Functional Guide Pilot` Prevents It |
| :--- | :--- | :--- |
| **Inconsistent Output / Drift** | Ad-hoc prompts produce different structures every run. | Packages deterministic rules & templates inside `p2p-guide`. |
| **Hallucination on Gaps** | Base LLMs guess missing rules from general training data. | Grounds strictly in `P2P_Process_Guide.md` and refuses unlisted claims. |
| **Security / Injection** | Untrusted user text or files hijack model behavior. | Enforces passive-data-only boundaries & explicit refusal rules. |

