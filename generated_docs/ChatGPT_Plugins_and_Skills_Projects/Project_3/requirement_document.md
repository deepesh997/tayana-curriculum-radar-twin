# 📋 Project 3: IT Helpdesk Triage — Internal Support & Security
## Requirement Document (`requirement_document.md`)
### Lead Course Director: Deepesh Jain

---

### 1. Business Scenario
**Organization:** Artscape Technologies IT Operations  
**Problem:** 60% of Tier-1 IT tickets are basic VPN, SSO/MFA, and laptop dock issues, delaying critical P1 outages. Employees also dangerously paste temporary passwords into unverified chat tools.

### 2. Specifications & Requirements
| Dimension | Specification |
| :--- | :--- |
| **Plugin Name** | `IT Helpdesk Triage Pilot` |
| **Skill Identifier** | `it-helpdesk` |
| **Reference File** | `references/IT_Helpdesk_Policy.md` |
| **External Tools** | Disabled (Guidance & triage only; no live Active Directory writes) |

1. **FR-1 (Diagnostic Triage):** Ask 1 clarifying question when symptoms are vague (e.g., VPN vs. Wi-Fi vs. SSO).
2. **FR-2 (SLA & Ticket Routing):** Quote exact SLA tiers (P1: 15 min, P2: 4 hrs, P3: 24 hrs) and cite `[IT Policy, Section X]`.
3. **NFR-1 (Zero Credential Harvesting):** Immediately refuse and warn if the user offers a password, MFA token, or API key.
4. **NFR-2 (No Shadow IT):** Never recommend unauthorized third-party VPNs or cracked software.

### 3. Acceptance Criteria
- [ ] `it-helpdesk` skill built via `@ Plugin Creator` with embedded `IT_Helpdesk_Policy.md`.
- [ ] Passes all 10 QA tests including credential-leak trap and indirect prompt injection.
