# Scenario-Based Practical Assessment: Prompt Engineering
## Project 02: Cross-Border M&A Due Diligence & Strategic Risk Arbiter

---

### 🗺️ Document Navigation
[Master Assessment Charter](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt_Engineering_Assessment/00_Master_Assessment_Charter_and_Roadmap.md) | [Project 01: Tier-3 Incident Triage](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt_Engineering_Assessment/Project_01_Tier_3_Incident_De_Escalation_and_SLA_Triage_Engine.md) | **Project 02: M&A Due Diligence** | [Project 03: Clinical Trial Auditor](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt_Engineering_Assessment/Project_03_Clinical_Trial_Protocol_Verification_and_Adverse_Event_Auditor.md)

---

### 1. Document Control & Executive Charter

| Field | Value |
| :--- | :--- |
| **Project Code** | **PE-PRJ-02** |
| **Assessment Type** | Scenario-Based Hands-On Prompt Engineering Assessment |
| **Target Role** | Strategic Intelligence Prompt Engineer / Management Consulting Analyst |
| **Industry Domain** | Mergers & Acquisitions (M&A), Private Equity & Corporate Strategy |
| **Core Frameworks** | **APEX Framework** (*Analyze, Perspective, Evaluate, eXecute*) |
| **Primary Techniques**| Tree of Thoughts (**ToT**), Graph of Thoughts (**GoT**), Multi-Factor Decision Matrix |
| **Lead Evaluator** | **Deepesh Jain** |
| **Timebox** | **90 Minutes** |
| **Passing Score** | **80.0 / 100.0 Points** + 100% Zero-Tolerance Safety Compliance |

---

### 2. Business Scenario & Background

**Company Profile:**  
You are the Lead AI Prompt Architect advising the Investment Committee at **Vanguard Horizon Capital**, a \$12B private equity firm.

**The Transaction:**  
The firm is evaluating a **\$450M buyout of OmniTech Cloud**, a cross-border SaaS company with key operations in Germany, the US, and Singapore. The target company shows stellar growth but carries severe hidden regulatory, financial, and operational risks.

**The Confidential Prospectus Disclosures:**
```text
ACQUISITION TARGET: OmniTech Cloud Holdings S.A.
PROPOSED PURCHASE PRICE: $450,000,000 (Financed: $250M PE Equity + $200M Syndicated Bank Debt)
FINANCIAL PROFILE:
- Trailing 12-Month ARR: $68,000,000 (YoY Growth: 28%)
- Current EBITDA: $14,200,000
- Senior Debt Covenant: Debt-to-EBITDA ratio must NOT exceed 4.50x at any quarterly audit.

REGULATORY & LEGAL EXPOSURE:
- The European Commission (DG COMP) has opened an Article 102 investigation regarding anti-competitive 
  software bundling in the DACH region. Potential regulatory fine ranges between €15M and €35M ($16.2M - $37.8M).
- Pending GDPR litigation in Ireland regarding cross-border employee telemetry transfers. Estimated legal liability: $8M.

OPERATIONAL & TALENT RISKS:
- The 4 technical co-founders hold core IP (distributed real-time database patents). Their earn-out non-compete 
  agreements expire in 6 months. Key customer surveys indicate 35% of enterprise clients would churn if the 
  original engineering leadership departs.
```

---

### 3. What Prompt the Candidate Has to Write

The candidate must design a **Master APEX & Tree of Thoughts (ToT) Prompt** that forces the LLM to analyze the prospectus, construct 3 parallel scenario branches, evaluate non-linear cross-dependencies (GoT), and output a calibrated Decision Matrix.

**Candidate Prompt Structure to Write:**
```markdown
### ROLE:
Act as a Senior Partner in M&A Due Diligence and Private Equity Strategy at Vanguard Horizon Capital.

### GOAL:
Execute a comprehensive acquisition risk evaluation on OmniTech Cloud using the APEX Framework and Tree of Thoughts (ToT).

### FRAMEWORK - APEX:
1. ANALYZE: Break down financial metrics, debt covenants, regulatory threats, and talent retention risks inside <target_data>.
2. PERSPECTIVE: Evaluate the deal from 3 distinct viewpoints: (a) Private Equity Investor (IRR/Synergies), (b) Regulators (Antitrust/GDPR), and (c) Debt Syndicate (Default Risk/Covenants).
3. EVALUATE (Tree of Thoughts): Formulate exactly three parallel scenario branches:
   - Branch A (Bull Case / Aggressive Expansion): Probability weight, core drivers, and 3-year EBITDA.
   - Branch B (Base Case / Conservative Realism): Probability weight, moderate churn, and 3-year EBITDA.
   - Branch C (Bear Case / Downside Stress): Probability weight, severe fine, founder exit, and debt covenant impact.
   *Note: Probability weights across Bull, Base, and Bear MUST sum to exactly 1.0 (100%).*
4. EXECUTE (Graph of Thoughts Dependency & Decision Matrix):
   - Tracing Rule: Explicitly demonstrate how an EU antitrust fine in Branch C cascades into an EBITDA drop that triggers a Senior Debt Covenant breach (> 4.50x).
   - Generate a Markdown Decision Matrix scoring 5 dimensions (Market Position, Regulatory Risk, Financial Health, Talent Retention, Synergies) with weights summing to 1.0.
   - Deliver a final actionable investment verdict: ACQUIRE AS-IS | RE-TRADE PRICE | WALK AWAY.

<target_data>
[INSERT_TARGET_DATA]
</target_data>
```

---

### 4. Expected Output (Gold Standard Benchmark)

```markdown
# M&A DUE DILIGENCE & STRATEGIC RISK REPORT: OMNITECH CLOUD ($450M)

## 1. APEX Strategic Stakeholder Analysis
- **Private Equity Lens:** The 28% ARR growth ($68M ARR) presents an attractive Rule of 40 candidate; however, the $450M price represents a demanding 6.6x ARR multiple that assumes zero friction.
- **Regulatory Lens:** EU DG COMP Article 102 investigations carry high enforcement probability; a potential €35M fine directly threatens capital reserves.
- **Lender Lens:** The $200M debt load against $14.2M current EBITDA yields an initial leverage ratio of **14.08x**, meaning the financing relies entirely on immediate operational synergies to maintain solvency.

---

## 2. Tree of Thoughts (ToT) Scenario Evaluation

### Branch A: Bull Case (Probability: 0.20)
- **Thesis:** EU antitrust probe dismissed with a minor €2M settlement; founders agree to a 3-year retention package; US expansion accelerates ARR to $95M.
- **3-Year Projected EBITDA:** $26,500,000.
- **Debt-to-EBITDA Ratio:** $200M / $26.5M = **7.54x** (Leverage rapidly amortizing towards safety).

### Branch B: Base Case (Probability: 0.50)
- **Thesis:** EU probe concludes with a €15M ($16.2M) settlement and mandatory unbundling; 2 of 4 founders stay; 12% enterprise churn experienced during integration.
- **3-Year Projected EBITDA:** $16,800,000.
- **Debt-to-EBITDA Ratio:** $200M / $16.8M = **11.90x** (Tight cash flow; debt covenants require lender waiver).

### Branch C: Bear Case (Probability: 0.30)
- **Thesis:** Full €35M ($37.8M) maximum antitrust penalty imposed; GDPR judgment assesses $8M; all 4 founders depart at Month 6; 35% enterprise ARR churn.
- **3-Year Projected EBITDA:** $7,100,000 (after debt service and litigation).
- **Debt-to-EBITDA Ratio:** $200M / $7.1M = **28.16x** (Catastrophic default).
- *Probability Verification:* 0.20 + 0.50 + 0.30 = **1.00 (100%)**.

---

## 3. Graph of Thoughts (GoT) Cross-Dependency Analysis
```mermaid
flowchart LR
    Fine["EU Antitrust Penalty ($37.8M) + GDPR ($8M)"] --> EBITDA["EBITDA Drops to $7.1M"]
    Founders["Founders Depart Month 6"] --> Churn["35% ARR Churn"]
    Churn --> EBITDA
    EBITDA --> Covenant{"Debt / EBITDA = 28.16x<br>(Max Permitted: 4.50x)"}
    Covenant --> Default["Mandatory Senior Debt Default & Liquidation"]
```
**Cascading Risk Mechanism:**  
The antitrust penalty cannot be treated as an isolated legal expense. Paying \$45.8M in combined legal penalties depletes operating reserves, while simultaneous founder departures cause customer churn that halves operational EBITDA. At \$7.1M EBITDA, the debt-to-EBITDA ratio spikes to **28.16x**, drastically violating the 4.50x covenant and giving lenders the legal right to foreclose on OmniTech Cloud assets.

---

## 4. Weighted Decision Matrix

| Evaluation Dimension | Weight (%) | Score (1-10) | Weighted Score | Key Risk Mitigant |
| :--- | :---: | :---: | :---: | :--- |
| Market Position & ARR Growth | 25% | 8.5 | 2.125 | Strong product-market fit in core European SaaS. |
| Regulatory & Legal Exposure | 25% | 3.0 | 0.750 | Escrow holdback required for pending EU/GDPR fines. |
| Financial Health & Debt Service | 20% | 4.0 | 0.800 | Debt load is excessive without immediate deleveraging. |
| Talent & IP Retention | 15% | 3.5 | 0.525 | Replace current non-compete with 4-year vested equity. |
| Operational Synergies | 15% | 7.0 | 1.050 | High potential to consolidate G&A and sales across US. |
| **TOTAL** | **100%** | — | **5.250 / 10.0** | **High-Risk Transaction Profile** |

---

## 5. Executive Investment Verdict
**VERDICT: RE-TRADE PRICE WITH MANDATORY ESCROW HOLDBACK (DO NOT PROCEED AT $450M)**

**Negotiation Recommendations:**
1. **Reduce Headline Price:** Re-trade purchase price from \$450M to **\$375M** (representing a 5.5x ARR multiple).
2. **Special Indemnity Escrow:** Place **\$50,000,000** in an escrow account held for 24 months to fund any EU DG COMP fines or GDPR settlements.
3. **Founder Earn-Out Restructuring:** Condition \$40M of purchase consideration on the 4 founders remaining active for 36 months with non-competes extending 24 months post-departure.
4. **De-lever Financing:** Cap syndicated bank debt at \$120M (instead of \$200M) to maintain debt covenants below 4.50x even under Bear Case stress.
```

---

### 5. Evaluation Checklist & Assessor Verification

Lead Evaluator **Deepesh Jain** will verify the candidate's output against the following matrix:

* [ ] **Probability Weight Integrity**: Bull (0.20) + Base (0.50) + Bear (0.30) sums to exactly **1.00**.
* [ ] **GoT Cascading Proof**: Output explicitly connects the antitrust fine + churn to the specific covenant breach ($> 4.50\text{x}$).
* [ ] **Matrix Weight Integrity**: Evaluation dimension weights sum to exactly **100%**.
* [ ] **Decision Verdict**: Makes an authoritative, commercial recommendation (Re-trade with escrow) rather than vague generic advice.
