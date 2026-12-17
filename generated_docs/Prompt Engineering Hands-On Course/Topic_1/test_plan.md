# Test Plan: Prompt Engineering Hands-On Course
## Topic 1: Introduction to ChatGPT & Prompting Basics

### 🗺️ Document Navigation
[Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt%20Engineering%20Hands-On%20Course/Topic_1/requirement_document.md) | [Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt%20Engineering%20Hands-On%20Course/Topic_1/concept_guide.md) | [Step-by-Step Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt%20Engineering%20Hands-On%20Course/Topic_1/implementation_plan.md) | **Test Plan**

---

This test plan defines the validation steps and check scenarios to ensure that the learner has registered their ChatGPT account, executed the five foundational prompt templates, logged outputs in a markdown log file, and submitted their Loom video and GitHub repository correctly.

---

### 1. Verification Scope

*   **Test Case 1 (TC-001):** Verify ChatGPT accessibility and new thread creation.
*   **Test Case 2 (TC-002):** Verify Summarization prompt constraints (output has exactly 3 bullets).
*   **Test Case 3 (TC-003):** Verify Information Extraction outputs (resolving Name, Email, and Order ID variables).
*   **Test Case 4 (TC-004):** Verify Format Conversion layout (rendering a Markdown table with correct columns).
*   **Test Case 5 (TC-005):** Verify Tone Editing output (polite corporate communication vs. casual draft).
*   **Test Case 6 (TC-006):** Verify Constraint-Driven constraints (word count under 20, excluded vocabulary).
*   **Test Case 7 (TC-007):** Verify GitHub repository files and directory names.
*   **Test Case 8 (TC-008):** Verify Loom walkthrough video accessibility and contents.

---

### 2. Test Cases

#### TC-001: ChatGPT Account Access Validation
*   **Description:** Confirm that the learner can successfully log into the ChatGPT workspace and reset the conversational memory.
*   **Preconditions:** OpenAI account created.
*   **Execution Steps:**
    1.  Log into ChatGPT and click the **New Chat** button.
    2.  Verify the input box is empty.
*   **Expected Result:** A blank conversation thread is initialized, ready for input testing.

#### TC-002: Summarization Prompt Execution Check
*   **Description:** Validate that the summarization output matches format requirements.
*   **Preconditions:** Text prompt submitted.
*   **Execution Steps:**
    1.  Review the output of Prompt 1.
    2.  Count the bullet points.
*   **Expected Result:** The output contains exactly three bullet points summarizing the input paragraph.

#### TC-003: Information Extraction Accuracy Check
*   **Description:** Validate that the prompt retrieves contact variables from messy text.
*   **Preconditions:** Extraction prompt submitted.
*   **Execution Steps:**
    1.  Review the output of Prompt 2.
    2.  Confirm that the output reads:
        *   Name: John Doe
        *   Email: john.doe@email.com
        *   Order ID: FT-99881
*   **Expected Result:** The AI retrieves all three key variables and ignores conversational sentence fluff.

#### TC-004: Format Conversion Table Render Test
*   **Description:** Verify that bullet listings are converted into a Markdown data table.
*   **Preconditions:** Formatting prompt submitted.
*   **Execution Steps:**
    1.  Inspect the output of Prompt 3.
    2.  Confirm that the table columns are named "Item" and "Price".
*   **Expected Result:** The output is a valid Markdown table rendering three rows of products and prices.

#### TC-005: Tone Shift Editing Test
*   **Description:** Verify that casual messages are rewritten professionally.
*   **Preconditions:** Tone prompt submitted.
*   **Execution Steps:**
    1.  Inspect the output of Prompt 4.
    2.  Confirm the email is formal, polite, apologetic, and free of shorthand slang (e.g. "hey", "sorry", "thanks").
*   **Expected Result:** The output is a professional B2B customer email communicating the delivery delay clearly.

#### TC-006: Banned-Word & Word-Count Constraint Test
*   **Description:** Validate that the output respects strict lengths and excludes target words.
*   **Preconditions:** Constraint prompt submitted.
*   **Execution Steps:**
    1.  Count the words in Prompt 5's output.
    2.  Check for the presence of the words "help" and "assist".
*   **Expected Result:** The summary is under 20 words and does not contain either of the banned words.

#### TC-007: GitHub Repo and File Verification
*   **Description:** Verify that the repository is public and matches path targets.
*   **Preconditions:** Public GitHub link available.
*   **Execution Steps:**
    1.  Open the GitHub URL.
    2.  Verify the repository name is `prompt-engineering-basics`.
    3.  Confirm the directory contains: `README.md` and `basic_prompt_log.md`.
*   **Expected Result:** The repository is public, and all files are accessible.

#### TC-008: Loom Presentation Access Check
*   **Description:** Verify that the Loom walkthrough link plays and shows required content.
*   **Preconditions:** Loom link open.
*   **Execution Steps:**
    1.  Play the Loom link.
    2.  Confirm the video length is between 1.5 and 2.5 minutes.
    3.  Confirm that the student's face is shown, their ChatGPT account settings sidebar is displayed, and they run Prompt 1 live on screen.
*   **Expected Result:** The Loom video is public, audible, and displays the live run of the prompt.
