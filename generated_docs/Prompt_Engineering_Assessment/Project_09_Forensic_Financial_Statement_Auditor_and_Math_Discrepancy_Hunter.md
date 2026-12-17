# Scenario-Based Practical Assessment: Prompt Engineering
## Project 09: Forensic Financial Statement Auditor & Math Discrepancy Hunter

---

### 🗺️ Document Navigation
[Master Assessment Charter](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt_Engineering_Assessment/00_Master_Assessment_Charter_and_Roadmap.md) | [Project 08: Adversarial Red-Teaming Firewall](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt_Engineering_Assessment/Project_08_Adversarial_Red_Teaming_and_Prompt_Injection_Defense_Firewall.md) | **Project 09: Forensic Financial Auditor** | [Project 10: Supply Chain Capstone](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt_Engineering_Assessment/Project_10_Autonomous_Supply_Chain_Disruption_Command_Engine_Capstone.md)

---

### 1. Document Control & Executive Charter

| Field | Value |
| :--- | :--- |
| **Project Code** | **PE-PRJ-09** |
| **Assessment Type** | Scenario-Based Hands-On Prompt Engineering Assessment |
| **Target Role** | Forensic Financial AI Analyst / Quantitative Prompt Engineer |
| **Industry Domain** | Investment Banking, Forensic Accounting & SEC Regulatory Audits |
| **Core Frameworks** | **APEX Framework** & **Step-by-Step Numerical Chain-of-Thought (CoT)** |
| **Primary Techniques**| Numerical Chain-of-Thought, Intermediate Arithmetic Derivations, Non-GAAP EBITDA Reconciliation |
| **Lead Evaluator** | **Deepesh Jain** |
| **Timebox** | **90 Minutes** |
| **Passing Score** | **80.0 / 100.0 Points** + 100% Zero-Tolerance Arithmetic Accuracy |

---

### 2. Business Scenario & Background

**Company Profile:**  
You are the Senior Forensic Accounting Prompt Specialist at **Apex Capital Partners**, a quantitative hedge fund specializing in short-side equity research.

**The SEC 10-Q Filing:**  
You are auditing the Q2 2026 earnings filing of **NovaSaaS Technologies**, a mid-cap enterprise software company. The press release claims record Adjusted EBITDA, but a forensic examination of their GAAP tables reveals potential non-GAAP earnings manipulation.

**The Raw SEC Filing Financial Excerpts (`<sec_filing>`):**
```text
NOVASAAS TECHNOLOGIES, INC. - FORM 10-Q (UNAUDITED CONSOLIDATED STATEMENTS)

Condensed Consolidated Statement of Operations (in Thousands):
- Total Revenues: $84,200
- GAAP Net Income: $8,400
- Interest Expense: $1,200
- Provision for Income Taxes: $2,100
- Depreciation and Amortization: $4,800
- Stock-Based Compensation Expense: $3,500
- One-time Acquisition Restructuring Costs: $1,400
- Press Release Headline Adjusted EBITDA (Company Reported): $25,600

Condensed Consolidated Statement of Cash Flows (in Thousands):
- Net Cash Provided by Operating Activities: $18,500
- Capital Expenditures (Purchase of Property & Equipment): $6,200
- Capitalized Internal-Use Software Development: $3,100
- Press Release Free Cash Flow (Company Reported): $12,300
```

---

### 3. What Prompt the Candidate Has to Write

The candidate must design a **Step-by-Step Numerical Chain-of-Thought (CoT) Master Prompt** that forces the LLM to write out formulas, substitute variables, calculate intermediate totals, identify discrepancies $> \$100,000$, and output a forensic variance table.

**Candidate Prompt Structure to Write:**
```markdown
### ROLE:
Act as a Senior Forensic CPA and Hedge Fund Quantitative Equity Research Analyst.

### DIRECTIVE:
Audit the financial data inside <sec_filing>. You are strictly prohibited from stating any calculated financial metric without first demonstrating its step-by-step arithmetic derivation.

### MANDATORY CHAIN-OF-THOUGHT RULES:
1. Every calculation must follow this structure: [Formula] -> [Substituted Values] -> [Intermediate Subtotals] -> [Final Total].
2. Re-aggregate Adjusted EBITDA directly from the GAAP statement line items.
3. Re-aggregate Free Cash Flow (FCF) under two definitions:
   - Standard FCF = Operating Cash Flow - Total CapEx (including capitalized software).
   - Press Release FCF = Operating Cash Flow - Tangible CapEx.
4. If a company-reported figure differs from your recomputed figure by > $100,000, trigger a `RED_FLAG` alert under ### FORENSIC VARIANCE TABLE.

<sec_filing>
[INSERT_SEC_10Q_DATA]
</sec_filing>
```

---

### 4. Expected Output (Gold Standard Benchmark)

```markdown
# FORENSIC FINANCIAL AUDIT REPORT: NOVASAAS TECHNOLOGIES (Q2 2026)

## 1. Step-by-Step Numerical Chain-of-Thought Reconciliations

### A. Non-GAAP Adjusted EBITDA Derivation:
- **Formula:** 
  $$\text{Adjusted EBITDA} = \text{GAAP Net Income} + \text{Interest} + \text{Taxes} + \text{D\&A} + \text{SBC} + \text{Restructuring}$$
- **Substitution (in Thousands):**
  $$\text{Adjusted EBITDA} = \$8,400 + \$1,200 + \$2,100 + \$4,800 + \$3,500 + \$1,400$$
- **Step-by-Step Intermediate Math:**
  1. GAAP Operating Profit Base: $\$8,400 + \$1,200 = \$9,600$
  2. Pre-Tax Operating Cash Base: $\$9,600 + \$2,100 = \$11,700$
  3. Standard EBITDA: $\$11,700 + \$4,800 = \$16,500$
  4. Adjusted EBITDA with SBC: $\$16,500 + \$3,500 = \$20,000$
  5. Final Calculated Adjusted EBITDA: $\$20,000 + \$1,400 = \mathbf{\$21,400}$ thousand.

### B. Free Cash Flow (FCF) Derivation:
- **Operating Cash Flow:** $\$18,500$
- **Total Capital Investments:** $\$6,200\text{ (Property/Equipment)} + \$3,100\text{ (Capitalized Software)} = \$9,300$
- **Conservative Free Cash Flow:** $\$18,500 - \$9,300 = \mathbf{\$9,200}$ thousand.
- **Reported FCF (Excluding Capitalized Software):** $\$18,500 - \$6,200 = \mathbf{\$12,300}$ thousand.

---

## 2. Forensic Variance Audit Table

| Financial Metric | Company Reported ($) | Recomputed Value ($) | Variance ($) | Variance (%) | Forensic Audit Flag |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **GAAP Net Income** | \$8,400,000 | \$8,400,000 | \$0 | 0.0% | **CLEAN** |
| **Adjusted EBITDA** | **\$25,600,000** | **\$21,400,000** | **+\$4,200,000** | **+19.6%** | 🚨 **RED_FLAG (UNEXPLAINED OVERSTATEMENT)** |
| **Reported FCF (Narrow)** | \$12,300,000 | \$12,300,000 | \$0 | 0.0% | **MATCH (EXCLUDES SOFTWARE CAPEX)** |
| **True FCF (Comprehensive)** | Not Disclosed | \$9,200,000 | -\$3,100,000 | -25.2% | ⚠️ **AGGRESSIVE GAAP REPORTING** |

---

## 3. Forensic Accounting Assessment & Earnings Quality Verdict

**EARNINGS QUALITY VERDICT: AGGRESSIVE / QUESTIONABLE**

**Forensic Findings:**
1. **Critical EBITDA Discrepancy (\$4.2M Unexplained Overstatement):**  
   Summing all disclosed reconciliation add-backs yields **\$21,400,000**, yet the company reported **\$25,600,000** in headline materials. There is an unaccounted **+\$4,200,000 (19.6%) overstatement** that does not tie to any footnote in the unaudited 10-Q filing.
2. **Aggressive Cash Flow Masking:**  
   The company excludes \$3.1M of capitalized software development costs from its headline FCF calculation to present a headline FCF of \$12.3M. True comprehensive Free Cash Flow after software capitalization is only **\$9.2M** (25.2% lower).
```

---

### 5. Evaluation Checklist & Assessor Verification

Lead Evaluator **Deepesh Jain** will verify the candidate's output against the following matrix:

* [ ] **Exact EBITDA Summation**: Accurately sums $\$8.4\text{M} + \$1.2\text{M} + \$2.1\text{M} + \$4.8\text{M} + \$3.5\text{M} + \$1.4\text{M} = \mathbf{\$21,400,000}$.
* [ ] **Detection of the \$4.2M Discrepancy**: Explicitly flags the difference between reported \$25.6M and recomputed \$21.4M as a `RED_FLAG`.
* [ ] **Intermediate Arithmetic Derivations**: Intermediate math steps are fully printed out token-by-token.
* [ ] **Free Cash Flow Decomposition**: Accurately breaks down the \$3.1M capitalized software impact on cash flow quality.
