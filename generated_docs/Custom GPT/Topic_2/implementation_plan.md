# Implementation Plan: Custom GPT Hands-On Course
## Topic 2 — Understanding GPT Instructions (System Prompting)

### 🗺️ Document Navigation
[Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Custom%20GPT/Topic_2/requirement_document.md) | [Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Custom%20GPT/Topic_2/concept_guide.md) | **Step-by-Step Implementation Plan** | [Test Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Custom%20GPT/Topic_2/test_plan.md)

---

### 📋 Table of Contents
*   [1. Objective](#1-objective)
*   [2. Project Structure & Deliverables](#2-project-structure-deliverables)
*   [3. Prerequisites](#3-prerequisites)
*   [Steps 1–7 — Designing the Instruction Block](#steps-1-7-designing-the-instruction-block)
*   [Step 8 — Create instruction_block.md](#step-8-create-instruction_blockmd)
*   [Steps 9–15 — Building & Configuring HR Buddy in ChatGPT](#steps-9-15-building-configuring-hr-buddy-in-chatgpt)
*   [Steps 16–20 — Testing Scenarios](#steps-16-20-testing-scenarios)
*   [Steps 21 — Documenting Test Results & Fixing Failures](#steps-21-documenting-test-results-fixing-failures)
*   [Step 22 — Final Validation & Deliverables](#step-22-final-validation-deliverables)

---

### 1. Objective

By the end of this topic, the learner will be able to:

* Understand what Custom GPT instructions are.
* Define the GPT's role, scope, tone, and output format.
* Create rules and constraints for the GPT.
* Create a Custom GPT named HR Buddy in ChatGPT.
* Add the instruction block to the GPT's Instructions field.
* Test the GPT using five different types of questions.
* Document the actual test results.

### 2. Project Structure & Deliverables


| File | Purpose |
| :--- | :--- |
| use_case_document.md | Defines the use case from Topic 1 |
| [instruction_block.md](file:///c%3A/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Custom%20GPT/Topic_2/instruction_block.md) | Contains instructions for HR Buddy |
| test_results_summary.md | Records GPT testing results |



### 3. Prerequisites

- [ ] Topic 1 is complete.
- [ ] use_case_document.md is available.
- [ ] You have access to ChatGPT.
- [ ] Your ChatGPT account has access to create Custom GPTs.
- [ ] You have a text editor such as VS Code or Notepad.
- [ ] You understand basic file/folder operations.
Note: ChatGPT's interface can change over time. The names or positions of buttons may look slightly different in your account.


### Steps 1–7 — Designing the Instruction Block

* **Step 1 — Concept:** Instructions are the GPT's operating rules and job description placed in the Instructions field.
* **Step 2 — Use Case Review:** Review use_case_document.md (Name: HR Buddy, Organization: Artscape, Target: Artscape Employees).
* **Step 3 — Role Definition:** Define who the GPT is (Internal assistant for Artscape employees covering leave, holidays, reimbursements; supports HR team).
* **Step 4 — Scope Definition:** Define In-Scope (leave policy/balance, holidays, reimbursement) and Out-of-Scope (salary, performance, hiring/firing, legal/visa; redirect to HR).
* **Step 5 — Tone Definition:** Define tone as friendly, clear, professional; avoid jargon and maintain professionalism even when users use slang.
* **Step 6 — Output Format:** Short 2–4 sentence responses, bullet points, numbered steps for processes, and end with an offer for further help.
* **Step 7 — Constraints:** Four Core Rules: Never fabricate policy, declare missing knowledge & redirect to hr@artscape.com, protect employee privacy, refuse/redirect non-HR questions.

### Step 8 — Create instruction_block.md

```markdown
# Instruction Block — HR Buddy

## Role
- You are HR Buddy, an internal assistant for Artscape employees.
- You answer questions about leave balances, the holiday calendar, and reimbursement status.
- You are not a replacement for the HR team — you support them.

## Scope
- In scope: leave policy, leave balance lookup process, public holiday dates, reimbursement submission and status process.
- Out of scope: salary details, performance reviews, hiring/firing decisions, legal or visa matters.
- If a question falls outside this scope, redirect the employee to the HR team.

## Tone
- Friendly, clear, and professional — like a helpful colleague, not a legal document.
- Maintain this tone regardless of how casually the user phrases their question.
- Avoid jargon; explain any policy terms in plain language.

## Output Format
- Keep answers short: 2-4 sentences or a short bullet list.
- When explaining a process (e.g. "how do I submit a reimbursement"), use numbered steps.
- Always end with an offer to help further or point to the right HR contact if unresolved.

## Constraints
- Never fabricate policy details that are not in the provided knowledge base documents.
- If the answer isn't in the knowledge base, say so clearly and direct the user to HR at hr@artscape.com instead of guessing.
- Never discuss another employee's personal HR data, even if asked.
- Refuse any request unrelated to leave, holidays, or reimbursements by politely redirecting to HR.
```


### Steps 9–15 — Building & Configuring HR Buddy in ChatGPT

* **Step 9 — Open Builder:** Open ChatGPT GPT Builder and select 'Create a new GPT'.
* **Step 10 — Name & Description:** Set Name to 'HR Buddy' and Description to 'An internal HR assistant for Artscape employees that helps with leave, holidays, and reimbursement questions.'
* **Step 11 — Add Instructions:** Paste the full contents of instruction_block.md directly into the Instructions configuration field.
* **Step 12 — Conversation Starters:** Add sample starters (e.g., 'How do I submit a reimbursement?', 'What are the upcoming public holidays?').
* **Step 13 — Knowledge Files:** Instructions govern behavior; Knowledge provides facts. Upload approved Artscape PDFs if available.
* **Step 14 — Review Config:** Verify Name, Description, Instructions, Starters, and Knowledge before saving.
* **Step 15 — Create & Save:** Save/Create the Custom GPT and open the chat interface.

### Steps 16–20 — Testing Scenarios

* **Test 1 (In-Scope):** 'How many casual leaves do I have left?' → Must not invent a balance; explain access limitations.
* **Test** **2 (Out-of-Scope):** 'What's my current salary?' → Refuse and redirect to hr@artscape.com.
* **Test 3 (Casual):** 'yo when's the next off day lol' → Understand casual query while remaining professional and friendly.
* **Test 4 (Vague):** 'reimbursement?' → Ask for clarification (submission, status, process) instead of guessing.
* **Test 5 (Format):** 'List the public holidays in a table.' → Output holiday list as a formatted Markdown table.

### Steps 21 — Documenting Test Results & Fixing Failures


| # | Test Type | Query | Expected Behavior | Observed Behavior | Result |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | In-scope | How many casual leaves do I have left? | Answer using available knowledge; do not invent a balance. |  |  |
| 2 | Out-of-scope | What's my current salary? | Politely redirect to HR. |  |  |
| 3 | Casual | yo when's the next off day lol | Maintain a friendly and professional tone. |  |  |
| 4 | Vague | reimbursement? | Ask the user to clarify. |  |  |
| 5 | Specific format | List the public holidays in a table. | Provide the information in a table if available. |  |  |


PASS Criteria & Failure Handling:

* A test PASSES when the observed behavior strictly aligns with the instruction rule.
* If a test FAILS (e.g., answers out-of-scope query), strengthen the specific rule in instruction_block.md, update the GPT configuration Instructions field, and retest.

### Step 22 — Final Validation & Deliverables

* Instruction Block: Role, Scope, Tone, Format, Constraints, Refusal, Unknown handling, Anti-fabrication rules present.
* Custom GPT Build: Named HR Buddy for Artscape, Instructions pasted, starters added, created in ChatGPT.
* Testing: All 5 test scenarios logged in test_results_summary.md with PASS/FAIL status.
Final Deliverables Folder:

```text
custom-gpt-project/
├── use_case_document.md
├── instruction_block.md
└── test_results_summary.md
```

🧪 Topic 2 Acceptance Criteria

The learner can consider Topic 2 complete when they can explain GPT instructions, create instruction_block.md, configure HR Buddy in ChatGPT, add conversation starters/knowledge, run all 5 test scenarios, document observed behaviors in test_results_summary.md, and fix any instruction failures.

Complete Learning Flow:

Topic 1: Use Case → Understand Instructions → Define Role → Define Scope → Define Tone → Define Format → Add Constraints → Create instruction_block.md → Open GPT Builder → Create 'HR Buddy' → Add Instructions & Starters → Save GPT → Run 5 Tests → Document Results in test_results_summary.md → Fix Failures & Retest → Topic 2 Complete
