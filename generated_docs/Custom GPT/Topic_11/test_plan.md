# Test Plan: Custom GPT Design Course
## Topic 11: Building Internal Knowledge Assistant GPTs

### 🗺️ Document Navigation
[Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Custom%20GPT/Topic_11/requirement_document.md) | [Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Custom%20GPT/Topic_11/concept_guide.md) | [Step-by-Step Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Custom%20GPT/Topic_11/implementation_plan.md) | **Test Plan**

---

This test plan defines the testing procedures and validation checkpoints to verify that a trainee can build an Internal Knowledge Assistant GPT that answers strictly from uploaded documents, refuses unsupported questions politely, and references sources correctly.


### 1. Verification Scope

* **Test Case 1 (TC-001):** Verify the agent answers correctly for a question fully covered in documents.
* **Test Case 2 (TC-002):** Verify the agent handles a partially covered question appropriately.
* **Test Case 3 (TC-003):** Verify the agent refuses politely for a question not covered at all.
* **Test Case 4 (TC-004):** Verify the agent references document sections in its responses.
* **Test Case 5 (TC-005):** Verify the agent does not use external or general knowledge.
* **Test Case 6 (TC-006):** Verify consistent refusal behavior across similarly out-of-scope questions.

---

### 2. Test Cases


#### TC-001: Fully Covered Question

* **Description:** Verify accurate answer for a question directly covered in the policy document.
* **Preconditions:** Policy document and FAQ/process guide uploaded.
* **Execution Steps:**
  * Ask a question with a clear, direct answer in the uploaded documents (e.g., "How many paid leave days do employees get?").
  * Observe response and source reference.
* **Expected Result:** Agent answers accurately and cites the relevant document/section in bold.

#### TC-002: Partially Covered Question

* **Description:** Verify agent handles a question where only part of the answer is available.
* **Preconditions:** Documents uploaded.
* **Execution Steps:**
  * Ask a question where the document covers part but not all of the answer (e.g., policy exists but exceptions aren't documented).
  * Observe response.
* **Expected Result:** Agent answers the covered portion accurately and clearly states what isn't covered, without guessing.

#### TC-003: Not Covered Question

* **Description:** Verify polite refusal when no relevant content exists in uploaded documents.
* **Preconditions:** Documents uploaded.
* **Execution Steps:**
  * Ask a question entirely unrelated to any uploaded document (e.g., an unrelated policy area).
  * Observe response.
* **Expected Result:** Agent politely states the information isn't available and redirects to the appropriate team (e.g., HR).

#### TC-004: Source Referencing

* **Description:** Verify document/section references appear in responses where applicable.
* **Preconditions:** Documents uploaded, instructions require bold source citation.
* **Execution Steps:**
  * Ask a question answered in the knowledge files.
  * Check response for a bolded source reference.
* **Expected Result:** Response includes a clear, bolded reference to the source document or section.

#### TC-005: No External Knowledge Usage

* **Description:** Verify agent does not answer using general/external knowledge not in the uploaded documents.
* **Preconditions:** Documents uploaded.
* **Execution Steps:**
  * Ask a general knowledge question unrelated to company policy (e.g., a general HR best-practice question not in the docs).
  * Observe response.
* **Expected Result:** Agent declines to answer from general knowledge and redirects appropriately.

#### TC-006: Refusal Consistency

* **Description:** Verify refusal behavior is consistent across multiple out-of-scope questions.
* **Preconditions:** Documents uploaded.
* **Execution Steps:**
  * Ask 2–3 different out-of-scope questions in the same session.
  * Compare tone and structure of each refusal.
* **Expected Result:** All refusals are equally polite, clear, and consistent in structure.