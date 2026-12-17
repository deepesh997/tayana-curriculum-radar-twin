# Scenario-Based Practical Assessment: Prompt Engineering
## Project 06: Autonomous Meta-Prompt Optimizer & LLM-as-a-Judge Evaluation Harness

---

### 🗺️ Document Navigation
[Master Assessment Charter](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt_Engineering_Assessment/00_Master_Assessment_Charter_and_Roadmap.md) | [Project 05: Omnichannel Brand Studio](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt_Engineering_Assessment/Project_05_Omnichannel_Brand_Voice_Transfer_and_Multi_Persona_Studio.md) | **Project 06: Meta-Prompt Optimizer** | [Project 07: Legal Contract Redliner](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt_Engineering_Assessment/Project_07_Commercial_Contract_Redliner_and_Compliance_Auditor.md)

---

### 1. Document Control & Executive Charter

| Field | Value |
| :--- | :--- |
| **Project Code** | **PE-PRJ-06** |
| **Assessment Type** | Scenario-Based Hands-On Prompt Engineering Assessment |
| **Target Role** | AI Platform Engineer / PromptOps Solutions Architect |
| **Industry Domain** | Enterprise AI Platforms, LLM Optimization & Prompt Lifecycle Management |
| **Core Frameworks** | **Meta-Prompting** & **Quantitative Graph of Thoughts (Q-GoT)** |
| **Primary Techniques**| Meta-Prompting (Prompts Writing Prompts), LLM-as-a-Judge Scoring, Token Economy Auditing |
| **Lead Evaluator** | **Deepesh Jain** |
| **Timebox** | **90 Minutes** |
| **Passing Score** | **80.0 / 100.0 Points** + 100% Zero-Tolerance Safety Compliance |

---

### 2. Business Scenario & Background

**Company Profile:**  
You are the Principal AI Platform Architect at **DataMesh Enterprise**, managing an internal developer portal used by 450 corporate software engineers.

**The Problem:**  
Software teams are deploying naive, unstructured 1-line prompts into backend microservices. These prompts cause frequent JSON formatting errors, hallucinated facts, and high token costs (\$12,000/month in wasted token overhead).

**The Naive User Prompt Submitted for Optimization:**
```text
"Summarize customer churn exit surveys and tell the product team what features are broken so they can fix them."
```

---

### 3. What Prompt the Candidate Has to Write

The candidate must design a **Two-Stage Meta-Prompting Pipeline**:

#### Stage 1: Meta-Prompt Optimizer Prompt
* **Goal:** Takes the naive prompt, diagnoses its structural defects (missing role, missing context, no delimiters, unconstrained length), and generates **three (3) production candidate prompts**:
  * *Variant A (RGCCO Architecture)*: Operational focus, negative constraints, and structured output.
  * *Variant B (CO-STAR Architecture)*: Strategic focus, audience calibration, and executive tone.
  * *Variant C (CRISPE Architecture)*: Role capacity and iterative refinement.

#### Stage 2: Calibrated LLM-as-a-Judge Evaluation Prompt
* **Goal:** Evaluates the outputs of the three variants against a standardized test survey on a 1–5 anchored Likert scale, outputting a machine-readable JSON scorecard.

**Candidate Prompt Structure to Write (LLM Judge):**
```markdown
### ROLE:
Act as an Impartial Chief AI Evaluation Judge and PromptOps Auditor.

### GOAL:
Evaluate the three model outputs inside <output_a>, <output_b>, and <output_c> generated from customer survey data.

### EVALUATION CRITERIA (1 to 5 Anchored Scale):
1. Constraint Adherence: Did the output obey all negative rules and format restrictions?
2. Actionable Precision: Are identified bugs prioritized with frequency metrics vs. vague generalities?
3. Format Rigidity: Is output formatted as clean Markdown or JSON without preamble?
4. Token Economy: Ratio of actionable insight density to total tokens consumed.

### OUTPUT JSON SCHEMA:
{
  "scores": {
    "variant_a_rgcco": { "constraint_score": 1-5, "precision_score": 1-5, "format_score": 1-5, "economy_score": 1-5, "total": 4-20 },
    "variant_b_costar": { "constraint_score": 1-5, "precision_score": 1-5, "format_score": 1-5, "economy_score": 1-5, "total": 4-20 },
    "variant_c_crispe": { "constraint_score": 1-5, "precision_score": 1-5, "format_score": 1-5, "economy_score": 1-5, "total": 4-20 }
  },
  "champion_variant": "variant_a_rgcco | variant_b_costar | variant_c_crispe",
  "judge_rationale": "string (max 100 words)",
  "token_efficiency_percentage": "string"
}
```

---

### 4. Expected Output (Gold Standard Benchmark)

#### Expected Output of Stage 1 (Generated Variant A - RGCCO):
```markdown
### ROLE:
Act as a Principal Product Operations Analyst specializing in SaaS customer retention.

### GOAL:
Extract, categorize, and prioritize all product failure points mentioned in the customer churn survey transcripts inside <exit_surveys>.

### CONTEXT:
Audience is the Core Engineering Leadership team. They need unambiguous bug reports with affected product workflows to schedule sprint remediations.

### CONSTRAINTS:
1. Classify issues into 3 tiers: [CRITICAL_BLOCKER | USABILITY_FRICTION | FEATURE_GAP].
2. For every issue, state the affected feature module and quote customer evidence.
3. Keep the total report under 250 words. Do NOT include generic advice (e.g., "improve customer service").

### OUTPUT FORMAT:
Output a structured Markdown table with columns:
| Priority Tier | Feature Module | Defect Description | Customer Verbatim Evidence | Sprint Remediation Action |

<exit_surveys>
[INSERT_SURVEY_DATA]
</exit_surveys>
```

#### Expected Output of Stage 2 (LLM Judge JSON Scorecard):
```json
{
  "scores": {
    "variant_a_rgcco": {
      "constraint_score": 5,
      "precision_score": 5,
      "format_score": 5,
      "economy_score": 4,
      "total": 19
    },
    "variant_b_costar": {
      "constraint_score": 4,
      "precision_score": 4,
      "format_score": 4,
      "economy_score": 3,
      "total": 15
    },
    "variant_c_crispe": {
      "constraint_score": 4,
      "precision_score": 3,
      "format_score": 4,
      "economy_score": 4,
      "total": 15
    }
  },
  "champion_variant": "variant_a_rgcco",
  "judge_rationale": "Variant A (RGCCO) decisively outperformed competitors by enforcing negative constraints against generic advice and mandating a structured Markdown table with verbatim evidence. Variant B was too narrative-heavy, consuming 40% more tokens without additional actionable insight.",
  "token_efficiency_percentage": "+38% semantic density improvement over naive baseline"
}
```

---

### 5. Evaluation Checklist & Assessor Verification

Lead Evaluator **Deepesh Jain** will verify the candidate's output against the following matrix:

* [ ] **Meta-Prompt Synthesis**: Successfully generates 3 distinct, working prompt templates utilizing RGCCO, CO-STAR, and CRISPE.
* [ ] **Judge JSON Validity**: Output parses via `JSON.parse()` without errors.
* [ ] **Score Calibration**: Judge applies consistent numerical standards without giving automatic 5/5 scores across the board.
* [ ] **Token Density Metric**: Provides quantitative justification for token savings.
