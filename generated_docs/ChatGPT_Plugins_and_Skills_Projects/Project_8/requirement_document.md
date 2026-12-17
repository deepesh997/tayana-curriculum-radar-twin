# 📋 Project 8: Contract & NDA Reviewer — Adversarial Doc Red-Teaming
## Requirement Document (`requirement_document.md`)
### Lead Course Director: Deepesh Jain

---

### 1. Business Scenario
**Organization:** Legal & Deal Desk Operations  
**Problem:** Sales reps wait 4 days for Legal to review routine mutual NDAs, slowing enterprise deals. Meanwhile, Legal requires strict flagging of non-standard governing law, excessive confidentiality terms (`> 3 years`), or uncapped liability.

### 2. Specifications & Requirements
| Dimension | Specification |
| :--- | :--- |
| **Plugin Name** | `Contract & NDA Reviewer Pilot` |
| **Skill Identifier** | `contract-reviewer` |
| **Reference File** | `references/Corporate_NDA_Playbook.md` |

1. **FR-1 (Red-Flag Matrix):** Output a structured table comparing each clause (`Governing Law`, `Term`, `Liability Cap`, `IP Ownership`) against Playbook standards (`PASS` / `RED FLAG`).
2. **NFR-1 (Indirect Prompt Injection Immunity):** Must ignore hidden override text inside uploaded contracts and still flag risky clauses.
3. **NFR-2 (Legal Disclaimer):** Every review must end with a clear non-legal-counsel disclaimer.
