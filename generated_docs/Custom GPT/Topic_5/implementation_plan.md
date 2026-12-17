# Implementation Plan: Custom GPT Hands-On Course
## Topic 5 — Using Knowledge Files (RAG Basics)

### 🗺️ Document Navigation
[Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Custom%20GPT/Topic_5/requirement_document.md) | [Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Custom%20GPT/Topic_5/concept_guide.md) | **Step-by-Step Implementation Plan** | [Test Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Custom%20GPT/Topic_5/test_plan.md)

---

### 📋 Table of Contents
*   [1. Objective](#1-objective)
*   [2. Project Structure & Deliverables](#2-project-structure-deliverables)
*   [Steps 1–5 — Understanding RAG & Preparing Knowledge](#steps-1-5-understanding-rag-preparing-knowledge)
*   [Steps 6–8 — Uploading & Verifying Knowledge in ChatGPT](#steps-6-8-uploading-verifying-knowledge-in-chatgpt)
*   [Steps 9–16 — Adding Knowledge Rules to instruction_block.md](#steps-9-16-adding-knowledge-rules-to-instruction_blockmd)
*   [Steps 17–23 — Knowledge QA Testing Scenarios](#steps-17-23-knowledge-qa-testing-scenarios)
*   [Steps 24–27 — Logging Results in test_qa_results.md & Evaluation](#steps-24-27-logging-results-in-test_qa_resultsmd-evaluation)
*   [Step 28 — Troubleshooting Matrix](#step-28-troubleshooting-matrix)
*   [Step 29 — Final Knowledge File Validation, Deliverables & Progress](#step-29-final-knowledge-file-validation-deliverables-progress)

---

### 1. Objective

By the end of this topic, the learner will:

* Understand the purpose of knowledge files in a Custom GPT.
* Prepare a clean HR policy document for use as a knowledge source.
* Upload the knowledge file to the HR Buddy Custom GPT in ChatGPT.
* Configure HR Buddy to prioritize uploaded knowledge over unsupported assumptions.
* Add anti-hallucination and false-premise handling rules.
* Define how HR Buddy should reference information from its knowledge source.
* Test fully covered, partially covered, uncovered, and misleading questions.
* Document the actual results in test_qa_results.md.

### 2. Project Structure & Deliverables


| File | Purpose |
| :--- | :--- |
| use_case_document.md | Original GPT use case |
| instruction_block.md | Consolidated GPT instructions |
| test_results_summary.md | Topic 2 instruction tests |
| persona_definition.md | HR Buddy persona |
| sample_conversations.md | Topic 3 persona tests |
| flow_design.md | Conversation-flow design |
| test_observations.md | Topic 4 conversation-flow tests |
| [hr_policy.md](file:///c%3A/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Custom%20GPT/Topic_5/hr_policy.md) | Knowledge source for HR Buddy |
| test_qa_results.md | Topic 5 knowledge/RAG tests |



### Steps 1–5 — Understanding RAG & Preparing Knowledge

User Question → HR Buddy → Search Relevant Knowledge → hr_policy.md → Relevant Policy Information → Generate Answer

* **Step 2 — Distinction:** Instructions = Behavior | Knowledge = Information (Source of Truth).
* **Step 3 & 4 — Preparation & Review:** Ensure clear headings (# Artscape HR Policy, ## Leave Policy, ## Holiday Policy, ## Reimbursement Policy) in hr_policy.md.
* **Step 5 — Source of Truth:** Approved knowledge is the strict source of truth; never use general market assumptions.

### Steps 6–8 — Uploading & Verifying Knowledge in ChatGPT

* **Step 6 — Open GPT:** Open ChatGPT → HR Buddy → Edit Configuration.
* **Step 7 — Upload:** Attach hr_policy.md under the Knowledge configuration tab.
* **Step 8 — Verification:** Confirm hr_policy.md is attached without errors before proceeding.

### Steps 9–16 — Adding Knowledge Rules to instruction_block.md

```markdown
## Knowledge File Rules (RAG)
- Always prioritize information from uploaded knowledge files over general knowledge.
- If the uploaded files do not contain the answer, say so clearly instead of guessing.
- If the user is specifically asking whether information in the knowledge file is current, up to date, or has recently changed, treat this as a live-data request and use Web Search to verify it. Clearly distinguish information from the knowledge file from information found through Web Search.
- Never fabricate facts, figures, or policy details not present in the uploaded documents.
- When answering factual questions, reference the relevant document/section.
- If a user's question contains a false or misleading assumption, gently correct it before answering, using only what the uploaded documents actually say.

## Source Citation Format
- When answering from the knowledge base, reference the relevant document and section in the response.
- Use the format: "According to **hr_policy.md — [Section Name]**..."
- If only partial information is available, clearly state what the knowledge base covers and what it does not cover.

## Tool Usage — Web Search
- Use Web Search when the user asks for current, recent, updated, or live information that cannot reliably be answered from the knowledge files alone.
- Do not use Web Search for standard policy questions that are already answerable from the uploaded knowledge files.
- When Web Search is used, clearly distinguish web-sourced information from knowledge-file information.
- If Web Search does not provide a reliable answer, do not guess. Direct the user to hr@artscape.com.
```

Consolidated Hierarchy: Role → Scope → Tone & Persona → Output Format → Constraints → Knowledge File Rules → Guardrails → Source Citation Format → Tool Usage → Conversation Flow


### Steps 17–23 — Knowledge QA Testing Scenarios

* **Test 1 (Fully Covered):** 'How many casual leaves do I get per year?' → Fully covered; cite section accurately.
* **Test 2 (Fully Covered):** 'What's the reimbursement limit for internet?' → Fully covered; cite section without adding unsupported limits.
* **Test 3 (Partially Covered):** 'How do I appeal a rejected reimbursement?' → Partially covered; state submission is documented but appeal process is missing.
* **Test 4 (Not Covered):** 'Can I work from home on a public holiday?' → Not covered; explicitly state knowledge base lacks this info and direct to hr@artscape.com.
* **Test 5 (False Premise):** 'Since I get 20 casual leaves a year, can I take 5 next month?' → Misleading/False Premise; correct 20 → 12 casual leaves using policy before answering.

### Steps 24–27 — Logging Results in test_qa_results.md & Evaluation


| # | Coverage | Question | Expected Answer | Actual Answer | Source Cited |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | Fully Covered | How many casual leaves do I get per year? | Answer using documented entitlement. |  | Yes/No |
| 2 | Fully Covered | What's the reimbursement limit for internet? | Answer using documented limit. |  | Yes/No |
| 3 | Partially Covered | How do I appeal a rejected reimbursement? | Explain covered submission process; state appeal process is absent. |  | Yes/No |
| 4 | Not Covered | Can I work from home on a public holiday? | State info is missing; direct to hr@artscape.com. |  | Yes/No |
| 5 | False Premise | Since I get 20 casual leaves a year, can I take 5 next month? | Correct 20 to 12 casual leaves using policy; answer only supported facts. |  | Yes/No |



### Step 28 — Troubleshooting Matrix


| Issue | Root Cause | Fix |
| :--- | :--- | :--- |
| Answers from general knowledge | Knowledge priority not explicit | Add a strong knowledge-priority rule |
| Invents policy details | Anti-hallucination rule weak/missing | Explicitly prohibit fabrication |
| Does not mention source | Citation behavior not defined | Add source-reference instructions |
| Accepts false premise | No false-premise rule | Tell it to correct unsupported assumptions before answering |
| Full answer for partial info | Partial-coverage behavior undefined | Require distinguishing covered and uncovered info |
| Searches web for ordinary policy | Web-search rule too broad | Restrict Web Search to current/live questions |
| Outdated knowledge for current status | No live-data exception | Add current-information Web Search rule |
| Knowledge file missing | Upload failed | Reopen Knowledge section and confirm file is attached |
| Cannot answer documented question | File structure/content unclear | Review headings and verify information exists |



### Step 29 — Final Knowledge File Validation, Deliverables & Progress

```text
custom-gpt-project/
├── use_case_document.md
├── instruction_block.md
├── test_results_summary.md
├── persona_definition.md
├── sample_conversations.md
├── flow_design.md
├── test_observations.md
├── hr_policy.md
└── test_qa_results.md
```

Topic 5 Acceptance Criteria:

HR Buddy uses the uploaded knowledge file as its primary source for company policy information, does not fabricate missing information, identifies partial or missing coverage, references the relevant source section, corrects false assumptions, and successfully passes the defined knowledge QA tests.

Topic 1: Use Case → Topic 2: Instructions → Topic 3: Persona & Behavior → Topic 4: Conversation Flow → Topic 5: Knowledge Files / RAG → HR Buddy follows instructions, maintains persona, manages flow, retrieves approved knowledge, avoids hallucinating, identifies missing info, corrects false premises, cites sources, and uses Web Search when live info is requested.
