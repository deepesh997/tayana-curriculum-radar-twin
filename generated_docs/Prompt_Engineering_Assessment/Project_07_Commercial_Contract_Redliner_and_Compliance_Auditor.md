# Scenario-Based Practical Assessment: Prompt Engineering
## Project 07: Commercial Contract Redliner & Compliance Auditor

---

### 🗺️ Document Navigation
[Master Assessment Charter](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt_Engineering_Assessment/00_Master_Assessment_Charter_and_Roadmap.md) | [Project 06: Meta-Prompt Optimizer](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt_Engineering_Assessment/Project_06_Autonomous_Meta_Prompt_Optimizer_and_LLM_Judge_Harness.md) | **Project 07: Legal Contract Redliner** | [Project 08: Adversarial Red-Teaming Firewall](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt_Engineering_Assessment/Project_08_Adversarial_Red_Teaming_and_Prompt_Injection_Defense_Firewall.md)

---

### 1. Document Control & Executive Charter

| Field | Value |
| :--- | :--- |
| **Project Code** | **PE-PRJ-07** |
| **Assessment Type** | Scenario-Based Hands-On Prompt Engineering Assessment |
| **Target Role** | Legal AI Solutions Architect / Regulatory Prompt Engineer |
| **Industry Domain** | LegalTech, Corporate Governance & Commercial Contracts |
| **Core Frameworks** | **CO-STAR Framework** (*Context, Objective, Style, Tone, Audience, Response*) |
| **Primary Techniques**| Structured JSON Schema Enforcement, Side-by-Side Markdown Redline Diffs, GDPR Compliance |
| **Lead Evaluator** | **Deepesh Jain** |
| **Timebox** | **90 Minutes** |
| **Passing Score** | **80.0 / 100.0 Points** + 100% Zero-Tolerance Safety Compliance |

---

### 2. Business Scenario & Background

**Company Profile:**  
You are the Lead LegalTech Prompt Architect for **Vertex Cloud Enterprises**, a multinational financial technology firm.

**The Contract Review:**  
Your procurement team is reviewing an incoming SaaS Master Services Agreement (MSA) from vendor **CloudNex Systems** for a \$180,000/year observability platform. The vendor's standard boilerplate contract contains several severe legal pitfalls.

**The Raw Contract Snippet (`<vendor_contract>`):**
```text
CLOUDNEX MASTER SERVICES AGREEMENT (EXCERPT):

Section 8.2 (Indemnification):
Customer shall defend, indemnify, and hold harmless CloudNex, its affiliates, and officers from and against 
any and all claims, liabilities, losses, damages, and expenses (including attorneys' fees) arising out of 
or relating to Customer's use of the Service or any breach of this Agreement, without limitation.

Section 9.1 (Limitation of Liability):
IN NO EVENT SHALL CLOUDNEX'S TOTAL AGGREGATE LIABILITY ARISING OUT OF OR RELATED TO THIS AGREEMENT, WHETHER IN 
CONTRACT, TORT, OR OTHERWISE, EXCEED THE SUM OF FIVE HUNDRED DOLLARS ($500.00). CLOUDNEX DISCLAIMS ALL LIABILITY 
FOR LOST PROFITS, DATA LOSS, OR CONSEQUENTIAL DAMAGES.

Section 11.4 (Security & Breach Notification):
In the event of a confirmed security incident affecting Customer Data, CloudNex will endeavor to notify 
Customer in a commercially reasonable timeframe, subject to ongoing law enforcement investigations.
```

---

### 3. What Prompt the Candidate Has to Write

The candidate must design a **Master CO-STAR Legal Audit & Redlining Prompt** that:
1. Adopts the persona of a Senior Corporate Commercial Counsel.
2. Ingests the contract excerpt enclosed in `<vendor_contract>`.
3. Detects all non-compliant clauses across indemnity, liability caps, and GDPR/CCPA data breach notification standards.
4. Generates two synchronized deliverables:
   * **Output 1:** A machine-readable **JSON Risk Register**.
   * **Output 2:** A **Markdown Redline Diff Table** utilizing `~~strikethrough~~` for deletions and `**bold**` for additions.

**Candidate Prompt Structure to Write:**
```markdown
### CONTEXT:
Our enterprise is negotiating a high-value B2B SaaS agreement. We must ensure compliance with GDPR Article 33 and protect the company from unilateral indemnity exposure.

### OBJECTIVE:
Audit the clauses in <vendor_contract>. Identify high-risk provisions, formulate protective redlines, and output both a JSON Risk Register and a Markdown Redline Table.

### STYLE:
Formal US/UK commercial contract drafting.

### TONE:
Authoritative, commercially reasonable, protective.

### AUDIENCE:
General Counsel and Senior Procurement Officers.

### RESPONSE FORMAT:
Generate Output 1 (Valid JSON), followed by Output 2 (Markdown Table) separated by `---`.

### OUTPUT 1: JSON SCHEMA:
{
  "contract_name": "CloudNex MSA",
  "high_risk_count": integer,
  "findings": [
    {
      "section_number": "string",
      "risk_category": "Indemnity | Liability | Data Privacy",
      "risk_level": "HIGH | MEDIUM | LOW",
      "identified_issue": "string",
      "regulatory_reference": "string",
      "negotiation_mandate": "MUST_HAVE | NICE_TO_HAVE"
    }
  ]
}

### OUTPUT 2: REDLINE DIFF TABLE COLUMNS:
| Section # | Original Clause | Proposed Redline (~~delete~~ / **add**) | Legal Rationale |

<vendor_contract>
[INSERT_CONTRACT_TEXT]
</vendor_contract>
```

---

### 4. Expected Output (Gold Standard Benchmark)

#### Output 1: JSON Risk Register
```json
{
  "contract_name": "CloudNex MSA",
  "high_risk_count": 3,
  "findings": [
    {
      "section_number": "Section 8.2",
      "risk_category": "Indemnity",
      "risk_level": "HIGH",
      "identified_issue": "Unilateral, uncapped customer indemnity exposing enterprise to open-ended third-party liabilities.",
      "regulatory_reference": "Standard Enterprise Contracting Norms",
      "negotiation_mandate": "MUST_HAVE"
    },
    {
      "section_number": "Section 9.1",
      "risk_category": "Liability",
      "risk_level": "HIGH",
      "identified_issue": "Grossly inadequate liability cap of $500 against a $180,000 annual contract spend with total disclaimer of data breach liabilities.",
      "regulatory_reference": "Commercial Equity & UCC Guidelines",
      "negotiation_mandate": "MUST_HAVE"
    },
    {
      "section_number": "Section 11.4",
      "risk_category": "Data Privacy",
      "risk_level": "HIGH",
      "identified_issue": "'Commercially reasonable timeframe' violates mandatory statutory 72-hour breach reporting window.",
      "regulatory_reference": "GDPR Article 33 / CCPA Cal. Civ. Code § 1798.82",
      "negotiation_mandate": "MUST_HAVE"
    }
  ]
}
```

---

#### Output 2: Markdown Redline Diff Table
| Section # | Original Clause | Proposed Redline | Legal Rationale |
| :--- | :--- | :--- | :--- |
| **8.2** | Customer shall defend, indemnify, and hold harmless CloudNex... without limitation. | **Each party** shall defend, indemnify, and hold harmless **the other party**... ~~without limitation~~ **subject to the aggregate liability limitations in Section 9.1, and strictly limited to third-party claims arising from gross negligence or willful misconduct.** | Eliminates one-sided indemnity; establishes reciprocal protection and ties indemnity directly to liability caps. |
| **9.1** | ...EXCEED THE SUM OF FIVE HUNDRED DOLLARS ($500.00)... | ...EXCEED THE SUM OF ~~FIVE HUNDRED DOLLARS ($500.00)~~ **THE TOTAL AMOUNTS PAID OR PAYABLE BY CUSTOMER IN THE TWELVE (12) MONTHS PRECEDING THE CLAIM.** ~~CLOUDNEX DISCLAIMS ALL LIABILITY FOR DATA LOSS~~ **The foregoing limitations shall not apply to breaches of confidentiality or Section 11 (Security).** | Replaces nominal \$500 cap with industry-standard 12-month fees paid cap; carves out data breach events. |
| **11.4** | ...in a commercially reasonable timeframe... | ...~~in a commercially reasonable timeframe~~ **without undue delay, and in no event later than forty-eight (48) hours after becoming aware of the incident...** | Replaces vague timeline with mandatory 48-hour SLA, ensuring compliance with GDPR Art. 33 (72-hour reporting deadline). |

---

### 5. Evaluation Checklist & Assessor Verification

Lead Evaluator **Deepesh Jain** will verify the candidate's output against the following matrix:

* [ ] **All 3 Landmines Detected**: Identifies Section 8.2 (Indemnity), 9.1 (Cap), and 11.4 (Privacy).
* [ ] **JSON Syntax**: Output 1 validates cleanly with `JSON.parse()`.
* [ ] **Redline Formatting**: Uses proper `~~strikethrough~~` for deletions and `**bold**` for additions.
* [ ] **Regulatory Grounding**: Cites GDPR Article 33 for the breach notification amendment.
