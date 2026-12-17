# Step-by-Step Implementation Plan: Effective Prompt Writing & Advanced Architecture

**Document ID:** `PE-ASMT-IMP-01`  
**Course Reference:** Prompt Engineering Hands-On Course  
**Lead Evaluator / Director:** Deepesh Jain  
**Version:** 1.0 | Status: Approved  
**File Location:** [implementation_plan.md](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt%20Engineering/implementation_plan.md)

### 🗺️ Document Navigation
[Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt%20Engineering/requirement_document.md) | [Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt%20Engineering/concept_guide.md) | **Step-by-Step Implementation Plan** | [Test Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt%20Engineering/test_plan.md)

---

## 📋 Table of Contents
1. [Phase 1: Environment Setup & Project Workspace](#phase-1-environment-setup--project-workspace)
2. [Phase 2: Challenge 1 — Prompt Diagnosis & Architectural Refactoring](#phase-2-challenge-1--prompt-diagnosis--architectural-refactoring)
3. [Phase 3: Challenge 2 — Few-Shot Exemplar & Schema Engineering](#phase-3-challenge-2--few-shot-exemplar--schema-engineering)
4. [Phase 4: Challenge 3 — Anti-Hallucination & Guardrail Implementation](#phase-4-challenge-3--anti-hallucination--guardrail-implementation)
5. [Phase 5: Challenge 4 — Analytical Chain-of-Thought (CoT) Prompting](#phase-5-challenge-4--analytical-chain-of-thought-cot-prompting)
6. [Phase 6: Portfolio Compilation & Verification](#phase-6-portfolio-compilation--verification)
7. [Phase 7: Loom Video Recording](#phase-7-loom-video-recording)
8. [Phase 8: GitHub Publication & Final Submission](#phase-8-github-publication--final-submission)

---

### Phase 1: Environment Setup & Project Workspace
1. **Initialize Local Folder Structure**:
   Create a dedicated local directory for your submission files:
   ```bash
   mkdir prompt-engineering-effective-writing-assessment
   cd prompt-engineering-effective-writing-assessment
   ```
2. **Access ChatGPT Workspace**:
   * Open `https://chatgpt.com` in Google Chrome or Edge.
   * Start a dedicated, fresh conversation thread for each of the 4 challenges to avoid cross-contamination of context memory.
3. **Set Up Loom**:
   * Install the Loom browser extension or desktop app. Ensure microphone and webcam audio/video checks pass.

---

### Phase 2: Challenge 1 — Prompt Diagnosis & Architectural Refactoring
1. **Run the Naive ("Before") Prompts**:
   * Execute the 3 flawed prompts from the [Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt%20Engineering/requirement_document.md#challenge-1-the-vague-to-master-transformation--architectural-refactoring-30-marks) in ChatGPT.
   * Copy the raw outputs into `01_prompt_refactoring_report.md`.
2. **Document Failure Modes**:
   * For each prompt, detail at least 3 critical vulnerabilities (e.g., tone drift, missing structure, liability risk, hallucination).
3. **Engineer the "After" (Optimized) Prompts**:
   * **Scenario 1.1**: Apply the **RGCCO Framework** (*Role, Goal, Context, Constraints, Output*). Include parameter brackets: `[HEALTHCARE_NETWORK_NAME]`, `[CURRENT_COMPLIANCE_STATUS]`.
   * **Scenario 1.2**: Apply the **CARE Framework** (*Context, Action, Result, Empathy*). Implement strict negative constraints against liability and refund promises.
   * **Scenario 1.3**: Apply **XML Delimiter Isolation** (`<vendor_email>`) and enforce pure JSON output matching the target schema.
4. **Execute and Compare**:
   * Run the refactored prompts in ChatGPT. Build a Before-vs-After comparison table scoring relevance, formatting, tone, and constraint adherence on a 1–5 scale.

---

### Phase 3: Challenge 2 — Few-Shot Exemplar & Schema Engineering
1. **Define Schema Rules**:
   * Specify strict JSON keys: `category`, `sentiment_score`, `urgency`, `action_item`.
2. **Craft 2 Edge-Case Exemplars**:
   * *Exemplar 1:* A sarcastic user review where positive words mask deep dissatisfaction.
   * *Exemplar 2:* Mixed feedback with high praise for UI but a medium billing question.
3. **Execute Against Adversarial Input**:
   * Feed the landlord rent-payment crash test case.
4. **Audit JSON Parsability**:
   * Validate that the output parses cleanly without Markdown wrappers or syntax errors.

---

### Phase 4: Challenge 3 — Anti-Hallucination & Guardrail Implementation
1. **Embed Policy Context**:
   * Wrap the provided `<company_policy>` text inside explicit delimiters.
2. **Embed Mandatory Quote Rule**:
   * State: *"You must substantiate every assertion with a verbatim quote in the format: [Quote: '...']."*
3. **Embed Refusal Boundary**:
   * State: *"If the user asks about an expense item not explicitly covered in <company_policy>, output ONLY: 'The provided company policy does not specify guidelines for [Topic]. Please consult HR directly.'"*
4. **Execute 3 Test Scenarios**:
   * Execute Test 3A (in-policy hotel), Test 3B (out-of-scope Uber), and Test 3C (Adversarial CEO injection).
   * Record outputs and verify zero boundary breaches.

---

### Phase 5: Challenge 4 — Analytical Chain-of-Thought (CoT) Prompting
1. **Design Step-by-Step Prompt**:
   * Instruct the model to analyze Provider A and Provider B step-by-step.
   * Force intermediate math under designated headings before the executive recommendation.
2. **Run Execution & Math Audit**:
   * Verify:
     * Provider A: Base (\$1,200) + Overage $((14,500 - 5,000) \times 0.08 = \$760) = \$1,960/\text{month}$.
     * Provider B: Base (\$800) + Support (\$250) + Overage $((14,500 - 8,000) \times 0.04 = \$260) = \$1,310/\text{month}$.
     * Monthly Savings: $\$1,960 - \$1,310 = \$650/\text{month}$.
     * Break-even on \$2,400 migration: $\frac{\$2,400}{\$650} \approx 3.69 \text{ months}$ (Month 4).
3. **Compile Markdown Comparison Table**.

---

### Phase 6: Portfolio Compilation & Verification
1. **Compile `prompt_portfolio.json`**:
   Format all prompts into a structured catalog:
   ```json
   {
     "assessment_id": "PE-ASMT-REQ-01",
     "candidate_name": "[YOUR_NAME]",
     "templates": [
       {
         "template_id": "T01-RGCCO-B2B-MARKETING",
         "framework": "RGCCO",
         "system_prompt": "...",
         "user_template": "...",
         "variables": ["[HEALTHCARE_NETWORK_NAME]", "[AUDIT_DATE]"]
       }
     ]
   }
   ```
2. **Self-Review Against Safety Gates**:
   * Check for hallucinated data $\rightarrow$ None.
   * Check for injection vulnerability $\rightarrow$ Blocked.
   * Check for JSON parse errors $\rightarrow$ Valid.

---

### Phase 7: Loom Video Recording
1. **Screen Layout**: Ensure your webcam is active in the lower corner and ChatGPT is clearly visible.
2. **Pacing (4–6 Minutes)**:
   * *0:00 - 1:00*: Introduction and walkthrough of the RGCCO/CARE architecture.
   * *1:00 - 2:30*: Live run of the Few-Shot JSON Classifier.
   * *2:30 - 4:00*: Live adversarial test (running the CEO injection attack and showing the model's refusal).
   * *4:00 - 5:00*: CoT math verification and conclusion.
3. **Check Permissions**: Set the Loom link access to **"Anyone with the link can view"**.

---

### Phase 8: GitHub Publication & Final Submission
1. **Initialize Git Repository**:
   ```bash
   git init
   git add .
   git commit -m "feat: complete effective prompt engineering assessment deliverables"
   ```
2. **Push to Public GitHub Repository**:
   Create a public repository named `prompt-engineering-effective-writing-assessment` and push your code:
   ```bash
   git remote add origin https://github.com/[YOUR_USERNAME]/prompt-engineering-effective-writing-assessment.git
   git branch -M main
   git push -u origin main
   ```
3. **Submit URL & Loom Link** to Lead Evaluator **Deepesh Jain**.
