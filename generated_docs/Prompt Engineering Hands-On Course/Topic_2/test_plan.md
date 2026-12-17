# Test Plan: Prompt Engineering Hands-On Course
## Topic 2: Prompt Engineering Foundations & Structured Frameworks

### 🗺️ Document Navigation
[Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt%20Engineering%20Hands-On%20Course/Topic_2/requirement_document.md) | [Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt%20Engineering%20Hands-On%20Course/Topic_2/concept_guide.md) | [Step-by-Step Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt%20Engineering%20Hands-On%20Course/Topic_2/implementation_plan.md) | **Test Plan**

---

This test plan defines the validation procedures and checklist items to verify that the learner has successfully completed all project milestones, engineered prompt templates for the six content tasks, compiled baseline and optimized portfolios, recorded their presentation, and uploaded all deliverables to GitHub.

---

### 1. Verification Scope

*   **Test Case 1 (TC-001):** Verify ChatGPT accessibility and initial session setup.
*   **Test Case 2 (TC-002):** Verify prompt engineering techniques usage (6 distinct techniques across the 6 tasks).
*   **Test Case 3 (TC-003):** Verify content output formatting rules compliance (whitespace, headings, script columns).
*   **Test Case 4 (TC-004):** Verify the Before vs After Quality Comparison matrix structure and scoring logic.
*   **Test Case 5 (TC-005):** Verify the Prompt Improvement Report narrative analysis.
*   **Test Case 6 (TC-006):** Verify the GitHub repository structure and file names.
*   **Test Case 7 (TC-007):** Verify Loom walkthrough video accessibility, length, and contents.

---

### 2. Test Cases

#### TC-001: ChatGPT Account and Workspace Setup
*   **Description:** Validate that the learner has active access to a clean ChatGPT session.
*   **Preconditions:** Active internet access; web browser open.
*   **Execution Steps:**
    1.  Navigate to `https://chatgpt.com/`.
    2.  Sign in and verify that the interface loads successfully.
    3.  Click **New Chat** to establish a clean thread.
*   **Expected Result:** The chat interface is ready to accept inputs and does not display subscription blocks or rate-limit messages.

#### TC-002: Prompt Engineering Techniques Check
*   **Description:** Confirm that the Prompt Library incorporates all six designated prompting techniques.
*   **Preconditions:** Prompt library file open or accessible.
*   **Execution Steps:**
    1.  Inspect `prompt_library.md`.
    2.  Confirm that:
        *   **Task 1 (Blog Post)** uses RGCCO and Style Transfer guidelines.
        *   **Task 2 (LinkedIn Post)** uses Role Prompting and Zero-Shot rules.
        *   **Task 3 (Email Campaign)** uses One-Shot structure with an explicit email block.
        *   **Task 4 (Instagram Caption)** uses Few-Shot (at least 3 caption examples).
        *   **Task 5 (YouTube Script)** uses Role Prompting and RGCCO.
        *   **Task 6 (Product Description)** uses Few-Shot benefit mapping.
*   **Expected Result:** Every prompt template contains clearly designated placeholder variables in brackets (e.g. `[Insert Topic]`).

#### TC-003: Content Formatting Rules Verification
*   **Description:** Verify that the generated outputs conform to platform-specific layout rules.
*   **Preconditions:** Generated content file (`generated_content.md`) open.
*   **Execution Steps:**
    1.  Inspect the **YouTube Script** output and verify it is formatted in a split-column markdown table with visual and voiceover columns.
    2.  Inspect the **Blog Post** and confirm it uses proper H1, H2 Markdown headers and contains no block paragraphs longer than 4 lines.
    3.  Inspect the **Instagram Caption** and confirm it uses emojis for bullet points and groups hashtags at the bottom.
    4.  Inspect the **LinkedIn Post** and confirm it has a strong 1-2 sentence hook and contains under 150 words.
*   **Expected Result:** Outputs do not display generic AI filler phrases (e.g., "Sure, here is the text you requested:") and strictly follow structural rules.

#### TC-004: Quality Comparison Matrix Audit
*   **Description:** Validate that the comparison table is complete and logically scored.
*   **Preconditions:** Comparison report file open.
*   **Execution Steps:**
    1.  Locate the comparison matrix table.
    2.  Confirm it grades all six tasks.
    3.  Verify that both **Before (Naive)** and **After (Optimized)** versions are evaluated.
    4.  Confirm that numerical grades (1 to 5) are recorded for Relevance, Tone, Formatting, and Length.
*   **Expected Result:** The scoring shows a clear, measurable upward trend indicating that prompt engineering improved content quality.

#### TC-005: Prompt Improvement Report Check
*   **Description:** Verify the qualitative explanation of the prompt modifications.
*   **Preconditions:** `improvement_report.md` open.
*   **Execution Steps:**
    1.  Inspect the analysis for each of the six tasks.
    2.  Confirm there is a written explanation identifying why the naive prompt failed and how the optimized prompt solved the problem.
*   **Expected Result:** The report contains six distinct narrative summaries showing critical reflection on LLM output qualities.

#### TC-006: GitHub Repository Validation
*   **Description:** Verify that the repository is public and matches the required structure.
*   **Preconditions:** Public repository link available.
*   **Execution Steps:**
    1.  Open the GitHub repository URL in an Incognito/Private browser tab (to simulate an external grader's perspective).
    2.  Check for the presence of the following files:
        *   `README.md`
        *   `prompt_library.md`
        *   `generated_content.md`
        *   `improvement_report.md`
    3.  Check that the `README.md` contains the student's name, objectives, and the Loom video URL.
*   **Expected Result:** The repository is accessible without authentication, and all required files are present and formatted correctly in Markdown.

#### TC-007: Loom Walkthrough Video Validation
*   **Description:** Verify that the recorded presentation is accessible, clear, and demonstrates core prompt engineering skills.
*   **Preconditions:** Loom share link open.
*   **Execution Steps:**
    1.  Click the Loom video URL.
    2.  Verify the video plays and that the audio volume is audible.
    3.  Confirm the video length is at least 3 minutes (and preferably under 5 minutes).
    4.  Confirm the video shows both the screen (exhibiting `prompt_library.md` and a live run in ChatGPT) and the presenter's face.
*   **Expected Result:** The learner successfully explains the prompting strategy, shows a live execution in ChatGPT, and outlines quality improvements within the video duration.
