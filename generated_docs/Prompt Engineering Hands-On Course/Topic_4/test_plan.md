# Test Plan: Prompt Engineering Hands-On Course
## Topic 4: Business Consultation Prompting & Analytical Reasoning Frameworks

### 🗺️ Document Navigation
[Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt%20Engineering%20Hands-On%20Course/Topic_4/requirement_document.md) | [Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt%20Engineering%20Hands-On%20Course/Topic_4/concept_guide.md) | [Step-by-Step Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt%20Engineering%20Hands-On%20Course/Topic_4/implementation_plan.md) | **Test Plan**

---

This test plan defines the validation checkpoints and check scripts required to verify that the learner's AI Business Consultant prompts execute logic sequences correctly, analyze quantitative case study data, generate decision matrices with valid math, outline timelines, and publish deliverables according to standards.

---

### 1. Verification Scope

*   **Test Case 1 (TC-001):** Verify APEX Diagnostic prompt execution (SWOT, root cause, and gap analysis).
*   **Test Case 2 (TC-002):** Verify Tree of Thoughts (ToT) branching and evaluation outputs.
*   **Test Case 3 (TC-003):** Verify Decision Matrix criteria weights and score math.
*   **Test Case 4 (TC-004):** Verify Planning Prompting execution for the 12-month roadmap.
*   **Test Case 5 (TC-005):** Verify Risk Mitigation log structures.
*   **Test Case 6 (TC-006):** Verify Prompt Collection variable configurations.
*   **Test Case 7 (TC-007):** Verify GitHub repository files and access settings.
*   **Test Case 8 (TC-008):** Verify Loom walkthrough video accessibility and contents.

---

### 2. Test Cases

#### TC-001: APEX Diagnostic Prompt Execution Check
*   **Description:** Validate that the diagnostic prompt performs structured SWOT and root-cause audits on the case study dossier.
*   **Preconditions:** APEX Diagnostic prompt is executed in ChatGPT.
*   **Execution Steps:**
    1.  Inspect the ChatGPT diagnostic response.
    2.  Confirm that the output includes:
        *   SWOT analysis (Strengths, Weaknesses, Opportunities, Threats).
        *   Isolating manual inventory tracking as the core bottleneck.
        *   A Gap Analysis table/list.
*   **Expected Result:** The prompt triggers deep, step-by-step diagnostic reasoning details and avoids generic, high-level advice.

#### TC-002: Tree of Thoughts (ToT) Branching Check
*   **Description:** Verify that the ToT prompt generates and evaluates 3 distinct strategic paths.
*   **Preconditions:** ToT prompt is run.
*   **Execution Steps:**
    1.  Inspect the generated branches (Branch A: E-Commerce, Branch B: Downsizing, Branch C: Wholesale Pivot).
    2.  Verify that each branch is evaluated against Impact, CapEx, and Risk.
*   **Expected Result:** ChatGPT details strategic pros/cons for all 3 paths and recommends the optimal candidate.

#### TC-003: Decision Matrix Math Verification
*   **Description:** Audit the weighted decision matrix scores for mathematical correctness.
*   **Preconditions:** `decision_matrix.md` open.
*   **Execution Steps:**
    1.  Confirm that the sum of the criteria weights equals exactly 1.0 (or 100%).
    2.  For each row, calculate: `Weighted Score = Raw Score * Criteria Weight`. Check that this matches the printed value.
    3.  Sum the weighted scores for each option. Verify that the option with the highest total is selected as the recommended path.
*   **Expected Result:** The matrix math is correct, and the selected winner has the highest mathematical score.

#### TC-004: Roadmap Planning Prompt check
*   **Description:** Verify that the roadmap prompt constructs a phased, detailed implementation timeline.
*   **Preconditions:** Roadmap prompt executed.
*   **Execution Steps:**
    1.  Inspect `implementation_roadmap.md`.
    2.  Confirm the roadmap spans 12 months.
    3.  Verify that it details Phase 1, Phase 2, and Phase 3 with milestones, key activities, and RACI roles.
*   **Expected Result:** The roadmap outlines a sequential project rollout without missing phases or details.

#### TC-005: Risk Registry Formatting Check
*   **Description:** Verify that risk estimates contain probability, impact, and mitigation.
*   **Preconditions:** Risk prompt executed.
*   **Execution Steps:**
    1.  Locate the risk registry table.
    2.  Verify that it contains 3 distinct risk events.
    3.  Verify that each risk specifies Probability, Impact, and a Mitigation Strategy.
*   **Expected Result:** The risk registry table contains all columns and details actionable countermeasures.

#### TC-006: Prompt Collection Parameter Check
*   **Description:** Confirm that templates inside the prompt library are reusable and parameter-driven.
*   **Preconditions:** `prompt_collection.md` open.
*   **Execution Steps:**
    1.  Review prompt templates.
    2.  Ensure variables are enclosed in brackets, e.g., `[Insert Client Metrics]`, `[Insert Weights]`.
*   **Expected Result:** Prompts are parameterized templates ready for use with different corporate dossiers.

#### TC-007: GitHub Repository Structure Validation
*   **Description:** Confirm public repository structure.
*   **Preconditions:** Public URL is available.
*   **Execution Steps:**
    1.  Open the GitHub link in an Incognito window.
    2.  Check for files: `README.md`, `business_analysis_report.md`, `prompt_collection.md`, `decision_matrix.md`, and `implementation_roadmap.md`.
*   **Expected Result:** All files are present and render correctly.

#### TC-008: Loom Walkthrough Video Validation
*   **Description:** Verify Loom video length and visibility.
*   **Preconditions:** Loom share link open.
*   **Execution Steps:**
    1.  Play the video link.
    2.  Verify the presenter's face and screen are visible, and the length is between 3 and 5 minutes.
*   **Expected Result:** The student demonstrates the APEX and ToT prompts live in ChatGPT and explains decision score logic.
