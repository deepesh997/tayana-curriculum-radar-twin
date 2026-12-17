# Test Plan: Tools Hands-On Course
## Topic 21: Hygen Integration (Code & Project Scaffolding)

### 🗺️ Document Navigation
[Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_21/requirement_document.md) | [Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_21/concept_guide.md) | [Step-by-Step Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Tools_Hands_On/Topic_21/implementation_plan.md) | **Test Plan**

---

This plan outlines the testing procedures and checkpoints to verify that a trainee's Hygen scaffolding is configured correctly, parses EJS variables, and injects code.

---

### 1. Verification Scope
*   **Test Case 1 (TC-001):** Verify Hygen CLI installation and path.
*   **Test Case 2 (TC-002):** Verify `_templates` configuration.
*   **Test Case 3 (TC-003):** Verify EJS Pascal-case conversions.
*   **Test Case 4 (TC-004):** Verify YAML destination frontmatter options.
*   **Test Case 5 (TC-005):** Verify component file generation.
*   **Test Case 6 (TC-006):** Verify index export injection placement.
*   **Test Case 7 (TC-007):** Verify n8n Execute Command node run.
*   **Test Case 8 (TC-008):** Verify validation handling on missing arguments.

---

### 2. Detailed Test Cases

#### TC-001: CLI Health Check
*   **Description:** Validate that the Hygen CLI tool is installed and responsive.
*   **Preconditions:** npm setup.
*   **Execution Steps:**
    1. Run: `hygen --help` in the terminal.
    2. Inspect help guidelines.
*   **Expected Result:** Help instructions are displayed successfully.

#### TC-002: EJS Conversion Check
*   **Description:** Confirm EJS helper variables convert casing correctly.
*   **Preconditions:** Templates configured.
*   **Execution Steps:**
    1. Run: `hygen component new --name my-button`.
    2. Check the class name in the generated file.
*   **Expected Result:** The generated class name is Pascal-cased to `MyButton`.

#### TC-003: Output Generation Check
*   **Description:** Verify that files are created in the correct directories.
*   **Preconditions:** Target path directories mapped in the template header.
*   **Execution Steps:**
    1. Run: `hygen component new --name Alert`.
    2. Verify `src/components/Alert/index.tsx` is created.
*   **Expected Result:** The file is created in the specified directory.

#### TC-004: Code Injection Check
*   **Description:** Verify exports are injected correctly into index files.
*   **Preconditions:** Anchor comment exists.
*   **Execution Steps:**
    1. Inspect `src/components/index.ts`.
    2. Confirm new export lines are appended.
*   **Expected Result:** Export lines appear directly below the `// EXPORTS` anchor.

#### TC-005: Validation Check
*   **Description:** Verify the generator alerts users on missing input parameters.
*   **Preconditions:** Template has required name variable.
*   **Execution Steps:**
    1. Run: `hygen component new`.
    2. Inspect error logs.
*   **Expected Result:** CLI fails and prompts the user to input the missing `--name` parameter.
