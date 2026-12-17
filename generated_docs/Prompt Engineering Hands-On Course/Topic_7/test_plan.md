# Test Plan: Prompt Engineering Hands-On Course
## Topic 7: Capstone: AI-Powered Business Automation & Decision Systems

### 🗺️ Document Navigation
[Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt%20Engineering%20Hands-On%20Course/Topic_7/requirement_document.md) | [Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt%20Engineering%20Hands-On%20Course/Topic_7/concept_guide.md) | [Step-by-Step Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt%20Engineering%20Hands-On%20Course/Topic_7/implementation_plan.md) | **Test Plan**

---

This test plan defines the validation procedures and checkpoints required to verify that the learner's Capstone project executes multi-stage decision prompting, runs math-verified pricing calculations, designs executive slide decks, and compiles structured post-mortem reports.

---

### 1. Verification Scope

*   **Test Case 1 (TC-001):** Verify Meta-Prompting execution (generating specialized search prompts).
*   **Test Case 2 (TC-002):** Verify CO-STAR prompt design syntax.
*   **Test Case 3 (TC-003):** Verify Q-GoT math-checked pricing calculations (1-year and 3-year TCO values).
*   **Test Case 4 (TC-004):** Verify Cost-Benefit Decision Matrix math.
*   **Test Case 5 (TC-005):** Verify Gantt timeline formatting.
*   **Test Case 6 (TC-006):** Verify Executive Presentation slide separators (`---`).
*   **Test Case 7 (TC-007):** Verify Lessons Learned Report content.
*   **Test Case 8 (TC-008):** Verify GitHub repository layouts.
*   **Test Case 9 (TC-009):** Verify Loom walkthrough video accessibility and contents.

---

### 2. Test Cases

#### TC-001: Meta-Prompting Quality Check
*   **Description:** Validate that the meta-prompt generates a correct system prompt.
*   **Preconditions:** Meta-prompt run.
*   **Execution Steps:**
    1.  Inspect the output of Step 2.
    2.  Verify that it contains a system prompt template designed for B2B CRM research.
    3.  Confirm it includes constraints and formatting guidelines.
*   **Expected Result:** ChatGPT generates an optimized prompt block instead of standard CRM search answers.

#### TC-002: CO-STAR Framework Syntax Check
*   **Description:** Confirm that capstone prompts incorporate all CO-STAR components.
*   **Preconditions:** Prompt files open.
*   **Execution Steps:**
    1.  Open `prompt_portfolio.md`.
    2.  Check for parameters: Context, Objective, Style, Tone, Audience, and Response.
*   **Expected Result:** The templates follow the CO-STAR structure.

#### TC-003: Q-GoT Pricing Calculations Audit
*   **Description:** Verify 1-year and 3-year Total Cost of Ownership (TCO) calculations.
*   **Preconditions:** Q-GoT calculations output open.
*   **Execution Steps:**
    1.  Calculate TCO values manually:
        *   **Salesforce 1-Yr:** `(150 Reps * $150/mo * 12 mos) + $25,000 Setup = $295,000`.
        *   **Salesforce 3-Yr:** `(150 Reps * $150/mo * 36 mos) + $25,000 Setup = $835,000`.
        *   **HubSpot 1-Yr:** `(150 Reps * $90/mo * 12 mos) + $10,000 Setup = $172,000`.
        *   **HubSpot 3-Yr:** `(150 Reps * $90/mo * 36 mos) + $10,000 Setup = $496,000`.
        *   **Zoho 1-Yr:** `(150 Reps * $40/mo * 12 mos) + $5,000 Setup = $77,000`.
        *   **Zoho 3-Yr:** `(150 Reps * $40/mo * 36 mos) + $5,000 Setup = $221,000`.
    2.  Compare these totals with the numbers returned in the report.
*   **Expected Result:** All calculations match the verified mathematical amounts.

#### TC-004: Decision Matrix Calculations Verification
*   **Description:** Audit criteria weights and weighted scores.
*   **Preconditions:** `decision_matrix.md` open.
*   **Execution Steps:**
    1.  Verify the sum of weights equals 1.0 (100%).
    2.  For each cell, calculate: `Weighted Score = Raw Score * Criteria Weight`. Check that this matches the printed value.
*   **Expected Result:** The matrix calculations are mathematically correct.

#### TC-005: Gantt Timeline Layout Check
*   **Description:** Verify Gantt roadmap rendering.
*   **Preconditions:** `implementation_plan.md` open.
*   **Execution Steps:**
    1.  Inspect the roadmap section.
    2.  Verify the presence of a visual ASCII or markdown Gantt calendar showing milestones over a 6-month period.
*   **Expected Result:** The roadmap timeline displays correctly.

#### TC-006: Executive Presentation slide Layout Check
*   **Description:** Verify slide boundaries.
*   **Preconditions:** `executive_presentation.md` open.
*   **Execution Steps:**
    1.  Scan the document code.
    2.  Verify that slides are separated by exactly three dashes (`---`) and that each slide contains a clear title and bulleted points.
*   **Expected Result:** The file is structured as clean markdown slides.

#### TC-007: Lessons Learned Report Validation
*   **Description:** Verify post-mortem report coverage.
*   **Preconditions:** `lessons_learned_report.md` open.
*   **Execution Steps:**
    1.  Check for sections detailing: (1) Hallucination prevention, (2) Context limits and degradation, (3) Prompt framework alignment rules.
*   **Expected Result:** The post-mortem covers all three constraints.

#### TC-008: GitHub Repository Structure Validation
*   **Description:** Confirm public repository structure.
*   **Preconditions:** Public URL is available.
*   **Execution Steps:**
    1.  Open the GitHub link in an Incognito window.
    2.  Check for files: `README.md`, `prompt_portfolio.md`, `decision_matrix.md`, `business_proposal.md`, `implementation_plan.md`, `executive_presentation.md`, and `lessons_learned_report.md`.
*   **Expected Result:** All folders and files are present and render correctly.

#### TC-009: Loom Walkthrough Video Validation
*   **Description:** Verify Loom video length and visibility.
*   **Preconditions:** Loom share link open.
*   **Execution Steps:**
    1.  Play the video link.
    2.  Verify the presenter's face and screen are visible, and the length is between 4 and 6 minutes.
*   **Expected Result:** The student demonstrates the Q-GoT vendor calculation live in ChatGPT.
