# Test Plan: Prompt Engineering Hands-On Course
## Topic 5: AI-Assisted Research & Knowledge Verification Architectures

### 🗺️ Document Navigation
[Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt%20Engineering%20Hands-On%20Course/Topic_5/requirement_document.md) | [Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt%20Engineering%20Hands-On%20Course/Topic_5/concept_guide.md) | [Step-by-Step Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt%20Engineering%20Hands-On%20Course/Topic_5/implementation_plan.md) | **Test Plan**

---

This test plan defines the validation procedures and check scripts required to verify that the learner's AI Research Assistant prompts execute factual comparisons, run the Chain of Verification (CoVe) self-correcting logic loop, identify latent assumptions, and compile structured research artifacts.

---

### 1. Verification Scope

*   **Test Case 1 (TC-001):** Verify Generated Knowledge prompt execution (fact gathering).
*   **Test Case 2 (TC-002):** Verify ERA prompting syntax and output sections.
*   **Test Case 3 (TC-003):** Verify Chain of Verification (CoVe) audit execution.
*   **Test Case 4 (TC-004):** Verify Assumption Identification output.
*   **Test Case 5 (TC-005):** Verify Comparison Matrix structure.
*   **Test Case 6 (TC-006):** Verify Executive Summary synthesis and length.
*   **Test Case 7 (TC-007):** Verify GitHub repository files and access settings.
*   **Test Case 8 (TC-008):** Verify Loom walkthrough video accessibility and contents.

---

### 2. Test Cases

#### TC-001: Generated Knowledge Fact Gathering Test
*   **Description:** Validate that the initial prompt produces raw specs instead of high-level advice.
*   **Preconditions:** Prompt 1 executed in ChatGPT.
*   **Execution Steps:**
    1.  Inspect the background knowledge output.
    2.  Verify it compiles specifications for Kubernetes, Swarm, and Fargate without adding comparisons or recommendations.
*   **Expected Result:** The output contains a grounded, factual data sheet of the three technologies.

#### TC-002: ERA Prompting Structure Check
*   **Description:** Verify that the research draft prompt uses Expectation, Role, and Action parameters.
*   **Preconditions:** ERA prompt template reviewed.
*   **Execution Steps:**
    1.  Inspect the prompt in `prompt_documentation.md`.
    2.  Confirm the presence of explicit `[EXPECTATION]`, `[ROLE]`, and `[ACTION]` blocks.
*   **Expected Result:** The prompt matches the ERA framework structure.

#### TC-003: CoVe Loop Audit Check
*   **Description:** Validate the student's CoVe self-correction logs.
*   **Preconditions:** `research_report.md` open.
*   **Execution Steps:**
    1.  Locate the verification section.
    2.  Verify the presence of four distinct verification questions.
    3.  Verify the independent answers are recorded.
    4.  Compare the baseline draft with the final report. Confirm that any errors found during question-answering were corrected in the final version.
*   **Expected Result:** The report contains a clear audit trail showing corrected claims.

#### TC-004: Assumption Auditing Test
*   **Description:** Verify that the model lists hidden assumptions.
*   **Preconditions:** Assumption prompt executed.
*   **Execution Steps:**
    1.  Inspect the output of Step 5.
    2.  Confirm that exactly 3 hidden assumptions are identified and evaluated for bias.
*   **Expected Result:** The output details specific logical biases (e.g. assuming complexity is always superior).

#### TC-005: Comparison Matrix Columns Check
*   **Description:** Confirm the comparison matrix contains required columns.
*   **Preconditions:** `comparison_matrix.md` open.
*   **Execution Steps:**
    1.  Inspect the table structure.
    2.  Verify the presence of columns: Technology, Scalability, Setup Complexity, Operational Overhead, and Cost Model.
*   **Expected Result:** The table compiles the three technologies across all five parameters.

#### TC-006: Executive Summary Word Count Check
*   **Description:** Verify summary length and recommendation.
*   **Preconditions:** `executive_summary.md` open.
*   **Execution Steps:**
    1.  Verify the word count is approximately 150 words.
    2.  Confirm a clear recommendation is given.
*   **Expected Result:** The summary is concise and recommends a single technology with B2B reasoning.

#### TC-007: GitHub Repository Structure Validation
*   **Description:** Confirm public repository structure.
*   **Preconditions:** Public URL is available.
*   **Execution Steps:**
    1.  Open the GitHub link in an Incognito window.
    2.  Check for files: `README.md`, `research_report.md`, `executive_summary.md`, `comparison_matrix.md`, and `prompt_documentation.md`.
*   **Expected Result:** All files are present and render correctly.

#### TC-008: Loom Walkthrough Video Validation
*   **Description:** Verify Loom video length and visibility.
*   **Preconditions:** Loom share link open.
*   **Execution Steps:**
    1.  Play the video link.
    2.  Verify the presenter's face and screen are visible, and the length is between 3 and 5 minutes.
*   **Expected Result:** The student demonstrates the CoVe questions and answers live in ChatGPT.
