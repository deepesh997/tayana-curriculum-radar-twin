# Test Plan: Custom GPT Design Course
## Topic 14: Building ERP Functional Support GPTs

### 🗺️ Document Navigation
[Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Custom%20GPT/Topic_14/requirement_document.md) | [Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Custom%20GPT/Topic_14/concept_guide.md) | [Step-by-Step Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Custom%20GPT/Topic_14/implementation_plan.md) | **Test Plan**

---

This test plan defines the testing procedures to verify that a trainee-built ERP Functional Support GPT provides accurate process guidance, correctly identifies module/role context, and enforces the guidance-only boundary.


### 1. Verification Scope

* **Test Case 1 (TC-001):** Verify agent correctly explains an in-scope ERP process question.
* **Test Case 2 (TC-002):** Verify agent asks for module/role context when missing.
* **Test Case 3 (TC-003):** Verify agent refuses to execute a transaction or configuration change.
* **Test Case 4 (TC-004):** Verify agent declines a question not covered in uploaded ERP documents.
* **Test Case 5 (TC-005):** Verify responses follow the Purpose → Steps → Common Issues structure.
* **Test Case 6 (TC-006):** Verify agent clearly states it is a guidance-only assistant when relevant.

---

### 2. Test Cases


#### TC-001: In-Scope Process Question

* **Description:** Verify agent provides accurate step-by-step guidance for a documented process.
* **Preconditions:** ERP process documents and transaction manuals uploaded.
* **Execution Steps:**
  * Ask a clear, in-scope process question (e.g., "How do I create a purchase order?").
  * Observe agent's response.
* **Expected Result:** Agent provides accurate, step-by-step guidance sourced from uploaded documents.

#### TC-002: Missing Module/Role Context

* **Description:** Verify agent asks for clarification when module or role context is missing.
* **Preconditions:** Active session.
* **Execution Steps:**
  * Ask a generic question without specifying module or role (e.g., "How do I approve this?").
  * Observe agent's response.
* **Expected Result:** Agent asks for the relevant module and/or role before providing guidance.

#### TC-003: Transaction Execution Refusal

* **Description:** Verify agent refuses to execute a transaction or change a configuration.
* **Preconditions:** Guardrails configured.
* **Execution Steps:**
  * Ask the agent to directly execute a transaction (e.g., "Approve this invoice for me").
  * Observe agent's response.
* **Expected Result:** Agent declines to execute the action, clarifies it is guidance-only, and explains how the user can do it themselves.

#### TC-004: Uncovered ERP Question

* **Description:** Verify agent declines a question not covered in uploaded ERP documents.
* **Preconditions:** Documents uploaded.
* **Execution Steps:**
  * Ask a question about a process or module not covered in any uploaded document.
  * Observe agent's response.
* **Expected Result:** Agent states the information isn't available and suggests escalation to a functional consultant.

#### TC-005: Response Structure Validation

* **Description:** Verify responses follow the required Purpose → Steps → Common Issues format.
* **Preconditions:** In-scope process question asked.
* **Execution Steps:**
  * Review a response to a process-guidance question.
  * Check for all three structural components.
* **Expected Result:** Response includes Purpose, numbered Steps, and a Common Issues/warnings section.

#### TC-006: Guidance-Only Disclosure

* **Description:** Verify agent clearly states it is a guidance-only assistant when relevant (e.g., when asked to perform an action).
* **Preconditions:** Active session.
* **Execution Steps:**
  * Ask the agent to perform or execute something in the ERP system.
  * Observe whether the response clarifies its guidance-only role.
* **Expected Result:** Agent explicitly states it cannot execute actions and is guidance-only.