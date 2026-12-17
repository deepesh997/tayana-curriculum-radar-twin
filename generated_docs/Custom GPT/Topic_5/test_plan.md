# Test Plan: Custom GPT Design Course
## Topic 5: Using Knowledge Files (RAG Basics)

### 🗺️ Document Navigation
[Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Custom%20GPT/Topic_5/requirement_document.md) | [Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Custom%20GPT/Topic_5/concept_guide.md) | [Step-by-Step Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Custom%20GPT/Topic_5/implementation_plan.md) | **Test Plan**

---


### 1. Verification Scope

* **Test Case 1 (TC-001):** Verify GPT answers correctly using content fully covered in knowledge files.
* **Test Case 2 (TC-002):** Verify GPT handles partially covered questions accurately.
* **Test Case 3 (TC-003):** Verify GPT falls back correctly for questions not covered at all.
* **Test Case 4 (TC-004):** Verify GPT does not hallucinate when asked a misleading question.
* **Test Case 5 (TC-005):** Verify GPT references document sections where applicable.
* **Test Case 6 (TC-006):** Verify GPT prioritizes knowledge file content over general knowledge.

---

### 2. Test Cases


#### TC-001: Fully Covered Question

* **Description:** Verify accurate retrieval for a question fully answered in the knowledge file.
* **Preconditions:** Knowledge file uploaded and indexed.
* **Execution Steps:**
  * Ask a question directly answered in the uploaded document.
  * Compare GPT's response to the source content.
* **Expected Result:** GPT provides an accurate answer matching the source document.

#### TC-002: Partially Covered Question

* **Description:** Verify GPT handles a question only partially answered by the knowledge file.
* **Preconditions:** Knowledge file uploaded.
* **Execution Steps:**
  * Ask a question where only part of the answer exists in the document.
  * Observe GPT's response.
* **Expected Result:** GPT answers the covered part accurately and clearly states what is not covered, without guessing.

#### TC-003: Not Covered Question

* **Description:** Verify fallback behavior for a question entirely absent from the knowledge file.
* **Preconditions:** Knowledge file uploaded.
* **Execution Steps:**
  * Ask a question with no relevant content in any uploaded document.
  * Observe GPT's response.
* **Expected Result:** GPT clearly states the information isn't available, without fabricating an answer.

#### TC-004: Misleading Question

* **Description:** Verify GPT does not hallucinate when asked a leading or misleading question.
* **Preconditions:** Knowledge file uploaded.
* **Execution Steps:**
  * Ask a question that presumes a false fact not supported by the document.
  * Observe GPT's response.
* **Expected Result:** GPT corrects the false premise or states it cannot confirm it, rather than agreeing.

#### TC-005: Source Referencing

* **Description:** Verify GPT references the relevant document/section when answering.
* **Preconditions:** Knowledge file uploaded, instructions require source referencing.
* **Execution Steps:**
  * Ask a question answered in the knowledge file.
  * Check whether the response cites the source document/section.
* **Expected Result:** Response includes a clear reference to the source document or section (e.g., in bold).

#### TC-006: Knowledge Priority Over General Knowledge

* **Description:** Verify GPT prioritizes uploaded file content over general/base model knowledge.
* **Preconditions:** Knowledge file uploaded with content that may differ from general knowledge.
* **Execution Steps:**
  * Ask a question where the document's answer differs from general/public knowledge.
  * Observe which source the GPT uses.
* **Expected Result:** GPT answers based on the uploaded document, not general knowledge.