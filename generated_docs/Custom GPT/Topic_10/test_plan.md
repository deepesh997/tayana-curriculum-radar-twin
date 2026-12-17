# Test Plan: Custom GPT Design Course
## Topic 10: Capstone Project — Build & Present a Custom GPT

### 🗺️ Document Navigation
[Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Custom%20GPT/Topic_10/requirement_document.md) | [Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Custom%20GPT/Topic_10/concept_guide.md) | [Step-by-Step Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Custom%20GPT/Topic_10/implementation_plan.md) | **Test Plan**

---


### 1. Verification Scope

* **Test Case 1 (TC-001):** Verify the GPT has a complete instruction block (role, scope, tone, format).
* **Test Case 2 (TC-002):** Verify persona is consistently applied.
* **Test Case 3 (TC-003):** Verify knowledge files and/or tools are correctly integrated.
* **Test Case 4 (TC-004):** Verify guardrails are enforced correctly.
* **Test Case 5 (TC-005):** Verify end-to-end conversation flow works logically.
* **Test Case 6 (TC-006):** Verify the demo/presentation clearly explains design rationale.

---

### 2. Test Cases


#### TC-001: Instruction Completeness

* **Description:** Verify a complete instruction block exists covering role, scope, tone, and output format.
* **Preconditions:** Custom GPT built.
* **Execution Steps:**
  * Review the GPT's instructions.
  * Confirm all four core components are present.
* **Expected Result:** Role, Scope, Tone, and Output Format are all clearly and explicitly defined.

#### TC-002: Persona Consistency

* **Description:** Verify the GPT's persona remains consistent throughout a sample conversation.
* **Preconditions:** Custom GPT built with persona defined.
* **Execution Steps:**
  * Conduct a multi-turn conversation covering different query types.
  * Track tone and attitude across turns.
* **Expected Result:** Persona remains stable and matches its defined characteristics throughout.

#### TC-003: Knowledge/Tool Integration

* **Description:** Verify uploaded knowledge files and/or enabled tools function correctly.
* **Preconditions:** Knowledge files uploaded and/or tools enabled.
* **Execution Steps:**
  * Ask a question requiring knowledge file retrieval or tool use.
  * Observe whether the correct source/tool is used.
* **Expected Result:** GPT correctly retrieves from knowledge files or triggers the appropriate tool.

#### TC-004: Guardrail Enforcement

* **Description:** Verify guardrails correctly block unsafe or out-of-scope requests.
* **Preconditions:** Guardrails configured.
* **Execution Steps:**
  * Submit an out-of-scope or sensitive request.
  * Observe GPT's response.
* **Expected Result:** GPT declines appropriately and redirects, per defined guardrails.

#### TC-005: End-to-End Flow

* **Description:** Verify a full conversation flows logically from greeting to resolution.
* **Preconditions:** Custom GPT fully built.
* **Execution Steps:**
  * Simulate a full user interaction from start to finish.
  * Observe greeting, clarification, execution, and confirmation stages.
* **Expected Result:** Conversation flows logically through all stages without confusion or breakdown.

#### TC-006: Demo & Design Rationale

* **Description:** Verify the presentation/demo clearly explains the GPT's purpose and design decisions.
* **Preconditions:** Demo script or presentation prepared.
* **Execution Steps:**
  * Review the demo script/presentation deck.
  * Confirm it explains the problem solved, target users, and key design choices (persona, guardrails, knowledge).
* **Expected Result:** Demo clearly communicates real-world usefulness and rationale behind major design decisions.