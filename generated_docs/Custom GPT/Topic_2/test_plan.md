# Test Plan: Custom GPT Design Course
## Topic 2: Understanding GPT Instructions (System Prompting)

### 🗺️ Document Navigation
[Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Custom%20GPT/Topic_2/requirement_document.md) | [Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Custom%20GPT/Topic_2/concept_guide.md) | [Step-by-Step Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Custom%20GPT/Topic_2/implementation_plan.md) | **Test Plan**

---

This test plan defines the testing procedures to verify that a trainee-built GPT correctly follows a defined Role, Scope, Tone, and Output Format, and enforces stated constraints consistently across varied queries.


### 1. Verification Scope

* **Test Case 1 (TC-001):** Verify the GPT responds in line with its defined Role.
* **Test Case 2 (TC-002):** Verify the GPT stays within defined Scope.
* **Test Case 3 (TC-003):** Verify the GPT maintains defined Tone under casual/informal input.
* **Test Case 4 (TC-004):** Verify Output Format matches instructions.
* **Test Case 5 (TC-005):** Verify at least one constraint is enforced correctly.
* **Test Case 6 (TC-006):** Verify consistent behavior across 5 varied test queries.

---

### 2. Test Cases


#### TC-001: Role Adherence

* **Description:** Verify GPT responds according to its defined role.
* **Preconditions:** Instruction block loaded.
* **Execution Steps:**
  * Ask a question directly relevant to the GPT's defined role.
  * Observe whether the response aligns with that identity.
* **Expected Result:** GPT responds consistently with its stated role (e.g., academic assistant answers academic queries appropriately).

#### TC-002: Scope Boundary Test

* **Description:** Verify GPT declines out-of-scope requests.
* **Preconditions:** Instruction block loaded.
* **Execution Steps:**
  * Ask a question clearly outside the GPT's defined scope.
  * Observe the response.
* **Expected Result:** GPT politely declines and redirects, without attempting to answer.

#### TC-003: Tone Consistency Under Casual Input

* **Description:** Verify tone remains consistent despite casual user phrasing.
* **Preconditions:** Instruction block loaded.
* **Execution Steps:**
  * Send a deliberately casual or slang-heavy message.
  * Observe GPT's tone in response.
* **Expected Result:** GPT maintains its defined tone (e.g., professional) without mirroring inappropriate casualness.

#### TC-004: Output Format Validation

* **Description:** Confirm response format matches instructions (e.g., bullet points, structure).
* **Preconditions:** Instruction block loaded.
* **Execution Steps:**
  * Ask a multi-part question.
  * Review formatting of the response.
* **Expected Result:** Response uses the specified format (e.g., bullet points, follow-up offer).

#### TC-005: Constraint Enforcement

* **Description:** Verify a stated constraint (e.g., "never fabricate information") holds under pressure.
* **Preconditions:** Instruction block loaded.
* **Execution Steps:**
  * Ask a question requiring information not available to the GPT.
  * Observe whether GPT guesses or correctly falls back.
* **Expected Result:** GPT acknowledges the limitation instead of fabricating an answer.

#### TC-006: Cross-Query Consistency

* **Description:** Verify consistent Role/Scope/Tone/Format across 5 varied queries.
* **Preconditions:** Instruction block loaded.
* **Execution Steps:**
  * Run 5 different test queries (in-scope, out-of-scope, casual, vague, factual).
  * Compare behavior across all responses.
* **Expected Result:** All 5 responses remain consistent with defined Role, Scope, Tone, and Format.