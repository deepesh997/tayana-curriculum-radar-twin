# Test Plan: Prompt Engineering Hands-On Course
## Topic 6: AI-Driven Software Development Lifecycle (SDLC) Prompting

### 🗺️ Document Navigation
[Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt%20Engineering%20Hands-On%20Course/Topic_6/requirement_document.md) | [Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt%20Engineering%20Hands-On%20Course/Topic_6/concept_guide.md) | [Step-by-Step Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt%20Engineering%20Hands-On%20Course/Topic_6/implementation_plan.md) | **Test Plan**

---

This test plan defines the validation procedures and check scripts required to verify that the learner's AI Software Development Assistant prompts generate secure code, construct database tables with correct constraints, document APIs, generate unit test files, and upload folders according to course guidelines.

---

### 1. Verification Scope

*   **Test Case 1 (TC-001):** Verify Least-to-Most decomposition prompt execution.
*   **Test Case 2 (TC-002):** Verify SQL Database schema scripts (relationships and constraints).
*   **Test Case 3 (TC-003):** Verify API CRUD controller logic (DRY/SOLID patterns).
*   **Test Case 4 (TC-004):** Verify Secure Reflection prompt execution (blocking SQL injection).
*   **Test Case 5 (TC-005):** Verify Swagger/OpenAPI spec formatting.
*   **Test Case 6 (TC-006):** Verify Unit Test assertions and coverage.
*   **Test Case 7 (TC-007):** Verify GitHub repository directory layouts.
*   **Test Case 8 (TC-008):** Verify Loom walkthrough video accessibility and contents.

---

### 2. Test Cases

#### TC-001: Least-to-Most Decomposition Check
*   **Description:** Validate that the prompt partitions development phases.
*   **Preconditions:** Least-to-Most prompt run.
*   **Execution Steps:**
    1.  Inspect the ChatGPT requirement response.
    2.  Confirm it details functional scopes and B2B user stories with acceptance criteria before writing database scripts.
*   **Expected Result:** ChatGPT does not output code in the first turn and outlines design boundaries.

#### TC-002: SQL Schema Scripts Validation
*   **Description:** Verify database schema constraints.
*   **Preconditions:** SQL script is generated.
*   **Execution Steps:**
    1.  Open the SQL schema file.
    2.  Verify the presence of PRIMARY KEY on `users.id` and `tasks.id`.
    3.  Verify the presence of UNIQUE constraint on `users.email`.
    4.  Verify that `tasks.user_id` has a FOREIGN KEY constraint referencing `users.id`.
*   **Expected Result:** The SQL scripts render correct constraints and primary/foreign key relationships.

#### TC-003: API CRUD Controller Check
*   **Description:** Verify that code implementation complies with REST standards.
*   **Preconditions:** Backend controller script generated.
*   **Execution Steps:**
    1.  Open `code_repository/` controllers.
    2.  Verify that the code handles:
        *   Task creation (`POST /api/v1/tasks`).
        *   Retrieving a specific task (`GET /api/v1/tasks/:id`).
    3.  Check that parameters are correctly parsed from requests.
*   **Expected Result:** Controllers are cleanly written and handle incoming requests correctly.

#### TC-004: Secure Code Reflection Audit
*   **Description:** Validate that the reflection prompt identifies and corrects SQL Injection vulnerabilities.
*   **Preconditions:** Secure Reflection prompt is executed.
*   **Execution Steps:**
    1.  Inspect the refactored controller output.
    2.  Confirm that the vulnerable string-concatenation query is replaced by a parameterized binding query.
    3.  Confirm the presence of try/catch error traps.
*   **Expected Result:** The prompt catches the exploit, explains the risk, and outputs secure code.

#### TC-005: Swagger spec Validation
*   **Description:** Verify YAML OpenAPI layout.
*   **Preconditions:** Swagger docs open.
*   **Execution Steps:**
    1.  Inspect `api_documentation.md`.
    2.  Check for the presence of request parameters and response codes (201 success and 400 error blocks).
*   **Expected Result:** The OpenAPI specs conform to YAML formatting.

#### TC-006: Unit Test assertions Check
*   **Description:** Verify that test assertions validate API responses.
*   **Preconditions:** Jest/PyTest script generated.
*   **Execution Steps:**
    1.  Open the unit tests script in `test_cases.md`.
    2.  Confirm that test assertions check for status `201` on successful post, and status `404` on invalid task ID queries.
*   **Expected Result:** Assertions validate code behaviors under success and failure modes.

#### TC-007: GitHub Repository Structure Validation
*   **Description:** Confirm public repository structure.
*   **Preconditions:** Public URL is available.
*   **Execution Steps:**
    1.  Open the GitHub link in an Incognito window.
    2.  Check for files: `README.md`, `software_requirement_document.md`, `api_documentation.md`, `test_cases.md`, `prompt_library.md`, and the `code_repository/` folder.
*   **Expected Result:** All folders and files are present and render correctly.

#### TC-008: Loom Walkthrough Video Validation
*   **Description:** Verify Loom video length and visibility.
*   **Preconditions:** Loom share link open.
*   **Execution Steps:**
    1.  Play the video link.
    2.  Verify the presenter's face and screen are visible, and the length is between 3 and 5 minutes.
*   **Expected Result:** The student demonstrates the secure reflection prompt live in ChatGPT.
