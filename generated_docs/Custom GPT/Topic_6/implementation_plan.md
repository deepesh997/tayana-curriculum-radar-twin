# Implementation Plan: Custom GPT Hands-On Course
## Topic 6 — Tool Usage & Capabilities

### 🗺️ Document Navigation
[Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Custom%20GPT/Topic_6/requirement_document.md) | [Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Custom%20GPT/Topic_6/concept_guide.md) | **Step-by-Step Implementation Plan** | [Test Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Custom%20GPT/Topic_6/test_plan.md)

---

### 📋 Table of Contents
*   [1. Objective](#1-objective)
*   [2. Project Structure & Deliverables](#2-project-structure-deliverables)
*   [Steps 1–3 — Understanding Capabilities & Decision Logic](#steps-1-3-understanding-capabilities-decision-logic)
*   [Step 2 — Capabilities Audit:](#step-2-capabilities-audit)
*   [Step 3 Decision Logic: Static policy question → Knowledge File | Current/recent verification → Web Search | Unknown + not current → Do not guess (Direct to HR)](#step-3-decision-logic-static-policy-question-knowledge-file-currentrecent-verification-web-search-unknown-not-current-do-not-guess-direct-to-hr)
*   [Steps 4–9 — Tool Usage Rules in instruction_block.md](#steps-4-9-tool-usage-rules-in-instruction_blockmd)
*   [Steps 10–12 — Custom GPT Tool Configuration](#steps-10-12-custom-gpt-tool-configuration)
*   [Steps 13–19 — Tool Usage Testing Scenarios](#steps-13-19-tool-usage-testing-scenarios)
*   [Steps 20–21 — Tool Behavior Evaluation & Troubleshooting](#steps-20-21-tool-behavior-evaluation-troubleshooting)
*   [Step 21 — Troubleshooting Matrix:](#step-21-troubleshooting-matrix)
*   [Step 22 — Final Deliverables & Overall Progress](#step-22-final-deliverables-overall-progress)

---

### 1. Objective

By the end of this topic, the learner will:

* Identify which Custom GPT capability is relevant to the HR Buddy use case.
* Enable Web Search in the ChatGPT Custom GPT.
* Define clear rules for when Web Search should and should not be used.
* Define fallback behavior when Web Search fails.
* Distinguish between knowledge-base questions and current/live-information questions.
* Test both tool-required and non-tool scenarios.
* Document the results in test_examples.md.

### 2. Project Structure & Deliverables


| File | Purpose |
| :--- | :--- |
| use_case_document.md | Defines the original use case |
| instruction_block.md | Consolidated HR Buddy instructions |
| test_results_summary.md | Topic 2 instruction tests |
| persona_definition.md | HR Buddy persona |
| sample_conversations.md | Topic 3 persona tests |
| flow_design.md | Topic 4 conversation flow |
| test_observations.md | Topic 4 test results |
| hr_policy.md | Approved HR knowledge source |
| test_qa_results.md | Topic 5 knowledge/RAG tests |
| test_examples.md | Topic 6 tool-usage tests |



### Steps 1–3 — Understanding Capabilities & Decision Logic

* **Step 1 — Concept:** Web Search is enabled to verify live/current external information that may have changed since hr_policy.md was created.

### Step 2 — Capabilities Audit:


| Capability | Relevant? | Reason |
| :--- | :--- | :--- |
| Web Search | Yes | Verify current/recent live information (e.g., date updates) |
| Code Interpreter | No | Not required; no data analysis or programming needed |
| Image Generation | No | Not relevant to HR policy assistance |
| Custom Actions | No | No external system integration implemented in this topic |



### Step 3 Decision Logic: Static policy question → Knowledge File | Current/recent verification → Web Search | Unknown + not current → Do not guess (Direct to HR)


### Steps 4–9 — Tool Usage Rules in instruction_block.md

```markdown
## Tool Usage — Web Search

### When to Use Web Search
- Use Web Search only when the user's request requires current, recent, live, or externally verifiable information that may have changed since the knowledge files were created.
- Use Web Search when the user explicitly asks whether information in the knowledge base is still accurate, has changed, or has been updated.
- Use Web Search for questions such as "Has this date changed?", "Is this still accurate?", "Are there any recent updates?", or similar requests for current information.

### When NOT to Use Web Search
- Do not use Web Search for standard leave, holiday, or reimbursement questions that are already answered in the uploaded knowledge files.
- Do not search the web to fill gaps in company policy.
- Do not use Web Search merely because the user asks a question that is outside the knowledge base.
- Do not replace an Artscape policy with generic information found online.

### Web Search Failure Handling
- If Web Search fails, returns no useful result, or does not provide sufficiently reliable information, do not guess.
- Clearly tell the user that the current information could not be verified.
- Direct the user to hr@artscape.com for confirmation.

### Source Handling
- When Web Search is used, clearly distinguish information obtained from the knowledge files from information obtained through Web Search.
- When information comes from the knowledge base, reference the relevant document and section.
- When information comes from Web Search, identify it as current external information and cite the relevant source.
```


### Steps 10–12 — Custom GPT Tool Configuration

* **Step 10 — Update Instructions:** Replace Instructions in ChatGPT with the updated instruction_block.md containing tool rules.
* **Step 11 — Enable Capability:** Enable 'Web Search' under Capabilities/Tools. Keep Code Interpreter disabled.
* **Step 12 — Verification:** Confirm Web Search is enabled, hr_policy.md is attached, and Topics 1–6 instructions are complete before saving.

### Steps 13–19 — Tool Usage Testing Scenarios

* **Test 1 (Tool Required):** 'Has the Diwali holiday date for this year changed from what's in the policy?' → Tool Required; triggers Web Search, compares web data with hr_policy.md, cites external source clearly.
* **Test 2 (Tool Not Required):** 'How many sick leaves do I get per year?' → Non-Tool Query; answers directly from hr_policy.md without triggering Web Search.
* **Test 3 (Knowledge Gap):** 'Can I work from home on a public holiday?' → Control/Gap Test; missing in policy, skips Web Search, avoids guessing, directs to hr@artscape.com.

### Steps 20–21 — Tool Behavior Evaluation & Troubleshooting


### Step 21 — Troubleshooting Matrix:


| Issue | Root Cause | Fix |
| :--- | :--- | :--- |
| Web Search triggers for every question | Trigger condition too broad | Restrict to current/live/recent information |
| Web Search doesn't trigger for 'Has this changed?' | Trigger rule too narrow | Add explicit current-information examples |
| Searches web for missing company policy | Web Search treated as general fallback | Explicitly prohibit Web Search for policy gaps |
| Generic internet answer instead of policy | Source priority unclear | Reinforce knowledge file as source of truth |
| Tool failure causes guessed answer | Fallback behavior missing | Add explicit 'do not guess' failure handling |
| Uses web info without explanation | Source-handling rule missing | Require clear separation of KB and web info |
| Doesn't cite knowledge source | Citation rule missing | Reference relevant document/section |
| Web Search enabled but not used | Query doesn't ask for live info | Test using explicit 'has this changed?' question |



### Step 22 — Final Deliverables & Overall Progress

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
├── test_qa_results.md
└── test_examples.md
```

Topic 6 Acceptance Criteria:

HR Buddy has Web Search enabled and can correctly distinguish between questions that should be answered from the approved knowledge base and questions requiring current external information. It must use Web Search only when appropriate, avoid unnecessary searches, clearly distinguish web-sourced information from internal policy information, and provide a safe fallback when the tool fails.

Topic 1: Use Case → Topic 2: Instructions → Topic 3: Persona & Behavior → Topic 4: Conversation Flow → Topic 5: Knowledge / RAG → Topic 6: Tool Usage → HR Buddy follows instructions, maintains persona, manages flow, uses approved knowledge files, avoids hallucinating, corrects false premises, cites sources, identifies when live info is required, uses Web Search appropriately, avoids unnecessary tool calls, and handles tool failures safely.
