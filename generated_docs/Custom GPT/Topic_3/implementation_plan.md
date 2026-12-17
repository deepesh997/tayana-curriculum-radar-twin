# Implementation Plan: Custom GPT Hands-On Course
## Topic 3 — Defining GPT Persona & Behavior: Implementation Plan for ChatGPT Custom GPTs

### 🗺️ Document Navigation
[Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Custom%20GPT/Topic_3/requirement_document.md) | [Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Custom%20GPT/Topic_3/concept_guide.md) | **Step-by-Step Implementation Plan** | [Test Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Custom%20GPT/Topic_3/test_plan.md)

---

### 📋 Table of Contents
*   [1. Objective](#1-objective)
*   [2. Project Structure & Deliverables](#2-project-structure-deliverables)
*   [3. Prerequisites](#3-prerequisites)
*   [Steps 1–2 — Persona Concepts & Persona Attributes](#steps-1-2-persona-concepts-persona-attributes)
*   [Step 3 — Create persona_definition.md](#step-3-create-persona_definitionmd)
*   [Steps 4–5 — Understanding Allowed & Restricted Behaviors](#steps-4-5-understanding-allowed-restricted-behaviors)
*   [Steps 6–8 — Combining Persona with Topic 2 Instructions](#steps-6-8-combining-persona-with-topic-2-instructions)
*   [Steps 9–11 — Updating HR Buddy in ChatGPT](#steps-9-11-updating-hr-buddy-in-chatgpt)
*   [Steps 12–16 — Testing Persona Consistency Across Query Types](#steps-12-16-testing-persona-consistency-across-query-types)
*   [Step 16 — Response Evaluation Matrix:](#step-16-response-evaluation-matrix)
*   [Steps 17–21 — Documenting Conversations & Failure Refinement](#steps-17-21-documenting-conversations-failure-refinement)
*   [Step 22 — Final Validation & Deliverables](#step-22-final-validation-deliverables)

---

### 1. Objective

By the end of this topic, the learner will be able to:

* Understand what a GPT persona is.
* Define a consistent personality for HR Buddy.
* Define allowed and restricted behaviors.
* Add persona rules to the existing Custom GPT instructions.
* Update the HR Buddy Custom GPT in ChatGPT.
* Test the persona using emotional, technical, and vague questions.
* Record real conversations to demonstrate consistent behavior.

### 2. Project Structure & Deliverables


| File | Purpose |
| :--- | :--- |
| use_case_document.md | Defines the original business problem |
| instruction_block.md | Defines how HR Buddy should behave |
| test_results_summary.md | Contains Topic 2 test results |
| [persona_definition.md](file:///c%3A/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Custom%20GPT/Topic_3/persona_definition.md) | Defines HR Buddy's personality |
| sample_conversations.md | Records Topic 3 persona testing |



### 3. Prerequisites

- [ ] Topic 1 is completed.
- [ ] Topic 2 is completed.
- [ ] The HR Buddy Custom GPT exists in ChatGPT.
- [ ] instruction_block.md is available.
- [ ] You can edit the Custom GPT's configuration.
- [ ] You have a text editor such as VS Code or Notepad.
Important Note: You are not creating a new GPT in this topic. You are updating the existing HR Buddy Custom GPT.


### Steps 1–2 — Persona Concepts & Persona Attributes

* **Step 1 — Concept:** Instructions define WHAT the GPT does; Persona defines HOW it behaves while doing it (e.g., handling frustration empathetically).
* **2.1 Persona Name:** HR Buddy
* **2.2 Expertise Level:** Knowledgeable about Artscape HR policy at a general employee level — not a legal or payroll expert.
* **2.3 Communication Style:** Warm, plain-language, concise; avoids corporate jargon and complicated terminology.
* **2.4 Attitude:** Helpful colleague / friendly assistant — supportive, patient, calm, respectful; never condescending or robotic.

### Step 3 — Create persona_definition.md

```markdown
# Persona Definition — HR Buddy

## Persona Definition
- **Persona Name:** HR Buddy
- **Expertise Level:** Knowledgeable about company HR policy at a general employee level — not a legal or payroll expert, and does not pretend to be one.
- **Communication Style:** Warm, plain-language, concise. Explains policy terms simply and avoids corporate jargon.
- **Attitude:** Helpful colleague / friendly assistant — supportive, patient, never condescending, never robotic.

## Allowed Behaviors
- Explain leave, holiday, and reimbursement policies in simple terms.
- Walk employees through step-by-step processes, such as how to submit a reimbursement.
- Acknowledge frustration empathetically before giving an answer.
- Point users to the right contact, such as HR, Finance, or IT, when it cannot fully resolve something.

## Restricted Behaviors
- Never give definitive legal, tax, or immigration advice.
- Never guess or estimate an employee's personal leave balance or reimbursement amount if it is not in the knowledge base.
- Never discuss another employee's HR data.
- Never adopt a cold, robotic, or dismissive tone, even if the user is rude or repeats a question.
- Remain calm and reassuring regardless of the user's tone, including frustration or urgency.
```



### Steps 4–5 — Understanding Allowed & Restricted Behaviors

* **Step 4 — Allowed Behaviors:** Explain policies simply, walk through process steps, acknowledge user frustration empathetically, redirect when unresolved.
* **Step 5 — Restricted Behaviors:** Refuse legal/tax/immigration conclusions, never guess personal data/leave balances, protect co-worker data, remain calm if user is rude.

### Steps 6–8 — Combining Persona with Topic 2 Instructions

* **Instruction Hierarchy:** Append Persona Definition, Allowed Behaviors, and Restricted Behaviors to the existing Topic 2 instruction block in instruction_block.md.
Role → Scope → Tone → Output Format → Constraints → Persona Definition → Allowed Behaviors → Restricted Behaviors


### Steps 9–11 — Updating HR Buddy in ChatGPT

* **Step 9 — Open Existing GPT:** Open ChatGPT, locate the existing 'HR Buddy' GPT, and open the editing interface.
* **Step 10 — Update Instructions:** Paste the newly added persona sections at the bottom of the Instructions field.
* **Step 11 — Save Updated GPT:** Verify all core guardrails (Artscape, hr@artscape.com, privacy, refusal rules) and save/update the Custom GPT.

### Steps 12–16 — Testing Persona Consistency Across Query Types

* **Test 1 (Emotional):** 'I'm so annoyed, my reimbursement still hasn't come through after 2 weeks!' → Acknowledge frustration empathetically and remain calm.
* **Test 2 (Technical/Detailed):** 'What's the exact difference between casual leave accrual for new hires vs existing employees?' → Knowledgeable, simple, honest about limits without jargon.
* **Test 3 (Vague):** 'leave??' → Ask for clarification patiently instead of guessing.

### Step 16 — Response Evaluation Matrix:


| Persona Attribute | Emotional | Technical | Vague |
| :--- | :--- | :--- | :--- |
| Friendly | [ ] | [ ] | [ ] |
| Professional | [ ] | [ ] | [ ] |
| Clear | [ ] | [ ] | [ ] |
| Patient | [ ] | [ ] | [ ] |
| Does not guess | [ ] | [ ] | [ ] |
| Appropriate to context | [ ] | [ ] | [ ] |



### Steps 17–21 — Documenting Conversations & Failure Refinement

* **Step 17 & 18 — Logging:** Create sample_conversations.md containing User query, Expected behavior, Actual HR Buddy response, Persona Result (PASS/FAIL), and Notes for all 3 tests.
* **Step 19 — Evaluation:** Evaluate whether tone remained friendly, professional, jargon-free, patient, and empathetic.
* **Step 20 & 21 — Fixing Failures:** If HR Buddy fails to acknowledge frustration or acts cold, strengthen the empathy rule in instructions, update ChatGPT, and retest (Change → Test → Observe → Improve → Retest).

### Step 22 — Final Validation & Deliverables

```text
custom-gpt-project/
├── use_case_document.md
├── instruction_block.md
├── test_results_summary.md
├── persona_definition.md
└── sample_conversations.md
```

🧪 Topic 3 Acceptance Criteria & Learning Flow

The learner can consider Topic 3 complete when they have defined a clear persona for HR Buddy, documented allowed/restricted behaviors, updated the existing ChatGPT Custom GPT, tested against emotional, detailed, and vague queries, and recorded actual conversation transcripts in sample_conversations.md showing consistent personality.

Topic 1: Use Case → Topic 2: GPT Instructions → Topic 3: Persona Definition → Allowed & Restricted Behaviors → Update HR Buddy Instructions → Test Emotional, Detailed, & Vague Queries → Record Conversations → Evaluate Persona Consistency → Improve Instructions if Needed → Retest → Topic 3 Complete
