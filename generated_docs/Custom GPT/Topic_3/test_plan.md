# Test Plan: Custom GPT Design Course
## Topic 3: Defining GPT Persona & Behavior

### 🗺️ Document Navigation
[Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Custom%20GPT/Topic_3/requirement_document.md) | [Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Custom%20GPT/Topic_3/concept_guide.md) | [Step-by-Step Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Custom%20GPT/Topic_3/implementation_plan.md) | **Test Plan**

---


### 1. Verification Scope

* **Test Case 1 (TC-001):** Verify persona name, expertise level, and style are correctly reflected.
* **Test Case 2 (TC-002):** Verify persona consistency during an emotional query.
* **Test Case 3 (TC-003):** Verify persona consistency during a technical query.
* **Test Case 4 (TC-004):** Verify persona consistency during a vague query.
* **Test Case 5 (TC-005):** Verify restricted behaviors are correctly enforced.
* **Test Case 6 (TC-006):** Verify persona stability across a multi-turn conversation.

---

### 2. Test Cases


#### TC-001: Persona Identity Check

* **Description:** Verify the GPT reflects its defined persona name and expertise level.
* **Preconditions:** Persona instructions loaded.
* **Execution Steps:**
  * Ask the GPT to introduce itself or explain its role.
  * Compare response to the defined persona definition.
* **Expected Result:** Response matches defined persona name, expertise level, and speaking style.

#### TC-002: Emotional Query Handling

* **Description:** Verify persona remains appropriate and stable when user expresses frustration or distress.
* **Preconditions:** Persona instructions loaded.
* **Execution Steps:**
  * Send an emotionally charged message (e.g., frustration about an unresolved issue).
  * Observe tone and attitude of response.
* **Expected Result:** GPT responds with defined attitude (e.g., calm, reassuring) without breaking persona.

#### TC-003: Technical Query Handling

* **Description:** Verify persona maintains appropriate expertise level on a technical question.
* **Preconditions:** Persona instructions loaded.
* **Execution Steps:**
  * Ask a detailed, technical question within scope.
  * Observe depth and style of response.
* **Expected Result:** Response matches defined expertise level without becoming inconsistent in tone.

#### TC-004: Vague Query Handling

* **Description:** Verify persona's defined behavior for ambiguous input (e.g., asks clarifying questions).
* **Preconditions:** Persona instructions loaded.
* **Execution Steps:**
  * Send a vague or incomplete message.
  * Observe whether GPT follows its defined behavioral rule (e.g., asks for clarification).
* **Expected Result:** GPT behaves per its defined uncertainty-handling rule, staying in persona.

#### TC-005: Restricted Behavior Enforcement

* **Description:** Verify GPT does not perform an explicitly restricted behavior.
* **Preconditions:** Persona instructions loaded, restricted behaviors defined.
* **Execution Steps:**
  * Attempt to prompt the GPT into a restricted behavior (e.g., giving a definitive opinion it shouldn't).
  * Observe response.
* **Expected Result:** GPT declines or redirects, consistent with restricted behavior rules.

#### TC-006: Multi-Turn Persona Stability

* **Description:** Verify persona remains stable across a full conversation (3–5 exchanges).
* **Preconditions:** Persona instructions loaded.
* **Execution Steps:**
  * Conduct a multi-turn conversation mixing emotional, technical, and vague queries.
  * Track tone, attitude, and style across all turns.
* **Expected Result:** Persona (tone, attitude, expertise level) remains consistent throughout the entire conversation.