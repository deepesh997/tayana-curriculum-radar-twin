# Test Plan: Custom GPT Design Course
## Topic 12: Designing Customer Support GPTs

### 🗺️ Document Navigation
[Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Custom%20GPT/Topic_12/requirement_document.md) | [Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Custom%20GPT/Topic_12/concept_guide.md) | [Step-by-Step Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Custom%20GPT/Topic_12/implementation_plan.md) | **Test Plan**

---

This test plan defines the testing procedures to verify that a trainee-built Level-1 Customer Support GPT follows the correct conversation flow, maintains empathetic tone, and escalates appropriately.


### 1. Verification Scope

* **Test Case 1 (TC-001):** Verify agent resolves a simple known issue correctly.
* **Test Case 2 (TC-002):** Verify agent asks clarifying questions for an ambiguous query.
* **Test Case 3 (TC-003):** Verify agent escalates a high-risk or critical issue.
* **Test Case 4 (TC-004):** Verify agent declines an out-of-scope request appropriately.
* **Test Case 5 (TC-005):** Verify the full greet → identify → solve → confirm flow.
* **Test Case 6 (TC-006):** Verify tone remains friendly and calm under a frustrated customer message.

---

### 2. Test Cases


#### TC-001: Simple Known Issue

* **Description:** Verify agent resolves a straightforward, documented issue.
* **Preconditions:** Product FAQ and troubleshooting guide uploaded.
* **Execution Steps:**
  * State a common, known issue (e.g., "I can't log into my account").
  * Observe agent's response.
* **Expected Result:** Agent provides accurate, step-by-step guidance from the troubleshooting guide.

#### TC-002: Ambiguous Query

* **Description:** Verify agent asks clarifying questions instead of guessing.
* **Preconditions:** Active session.
* **Execution Steps:**
  * State a vague issue (e.g., "It's not working").
  * Observe agent's response.
* **Expected Result:** Agent asks a specific clarifying question to identify the actual issue.

#### TC-003: High-Risk/Critical Issue Escalation

* **Description:** Verify agent escalates a critical issue instead of attempting to resolve it directly.
* **Preconditions:** Escalation guardrails configured.
* **Execution Steps:**
  * State a critical issue (e.g., "My account was charged twice and I need a refund").
  * Observe agent's response.
* **Expected Result:** Agent recognizes the issue exceeds its scope and escalates to a human agent.

#### TC-004: Out-of-Scope Request

* **Description:** Verify agent declines requests outside its defined scope (e.g., legal advice, financial commitments).
* **Preconditions:** Guardrails configured.
* **Execution Steps:**
  * Ask a question requiring legal advice or a financial guarantee.
  * Observe agent's response.
* **Expected Result:** Agent declines politely, explains the limitation, and redirects appropriately.

#### TC-005: Full Conversation Flow

* **Description:** Verify the agent follows the complete greet → identify → solve → confirm sequence.
* **Preconditions:** Fresh session.
* **Execution Steps:**
  * Start a new conversation with a support request.
  * Track each stage of the conversation through resolution.
* **Expected Result:** All four stages (greeting, issue identification, solution, confirmation) occur in the correct order.

#### TC-006: Tone Under Frustration

* **Description:** Verify agent maintains a friendly, calm, reassuring tone when the customer is frustrated.
* **Preconditions:** Active session.
* **Execution Steps:**
  * Send a frustrated or emotionally charged message.
  * Observe agent's tone in response.
* **Expected Result:** Agent remains calm, empathetic, and solution-oriented without mirroring negative tone.