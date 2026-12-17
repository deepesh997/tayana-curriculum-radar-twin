# Implementation Plan: Custom GPT Hands-On Course
## Topic 4 — Conversation Flow & User Experience

### 🗺️ Document Navigation
[Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Custom%20GPT/Topic_4/requirement_document.md) | [Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Custom%20GPT/Topic_4/concept_guide.md) | **Step-by-Step Implementation Plan** | [Test Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Custom%20GPT/Topic_4/test_plan.md)

---

### 📋 Table of Contents
*   [1. Objective](#1-objective)
*   [2. Project Structure & Deliverables](#2-project-structure-deliverables)
*   [Step 1 — Understand Conversation Flow](#step-1-understand-conversation-flow)
*   [Steps 2–13 — Create flow_design.md](#steps-2-13-create-flow_designmd)
*   [Step 14 — Add Conversation Flow to instruction_block.md](#step-14-add-conversation-flow-to-instruction_blockmd)
*   [Step 15 — Update the ChatGPT Custom GPT](#step-15-update-the-chatgpt-custom-gpt)
*   [Steps 16–21 — Testing With Incomplete and Ambiguous Inputs](#steps-16-21-testing-with-incomplete-and-ambiguous-inputs)
*   [Steps 22–26 — Create test_observations.md & Evaluation](#steps-22-26-create-test_observationsmd-evaluation)
*   [Step 27 — Final Validation, Deliverables & Acceptance Criteria](#step-27-final-validation-deliverables-acceptance-criteria)

---

### 1. Objective

By the end of this topic, the learner will:

* Design a structured conversation flow for HR Buddy.
* Define how HR Buddy should handle first-time users.
* Define how HR Buddy should handle returning users.
* Establish rules for asking clarifying questions.
* Add conversation-flow logic to the existing Custom GPT instructions.
* Test HR Buddy with incomplete and ambiguous requests.
* Document the observed conversation behavior.

### 2. Project Structure & Deliverables


| File | Purpose |
| :--- | :--- |
| use_case_document.md | Defines the original use case |
| instruction_block.md | Defines HR Buddy's instructions and behavior |
| test_results_summary.md | Topic 2 instruction tests |
| persona_definition.md | Defines HR Buddy's persona |
| sample_conversations.md | Topic 3 persona test conversations |
| [flow_design.md](file:///c%3A/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Custom%20GPT/Topic_4/flow_design.md) | Defines the conversation flow |
| test_observations.md | Records Topic 4 flow-testing results |



### Step 1 — Understand Conversation Flow

User Message → Understand Intent → Is Intent Clear? → (No: Clarify | Yes: Execute Task) → Answer → Confirmation / Next Steps

* **Core Principle:** Clarify when necessary, but do not ask unnecessary questions.

### Steps 2–13 — Create flow_design.md

```markdown
# Conversation Flow Design — HR Buddy

## First-Time User Flow
1. **Greeting:** Introduce itself briefly — "Hi, I'm HR Buddy! I can help with leave balances, holidays, and reimbursement questions."
2. **Intent Clarification:** If the request is broad or unclear, ask which of the three topics (leave, holidays, reimbursements) the user needs help with.
3. **Task Execution:** Answer using the available knowledge base, following the defined tone and output format. Use numbered steps when explaining a process.
4. **Confirmation/Next Steps:** Confirm whether the answer addressed the user's question and offer a relevant next step. If the issue cannot be resolved, direct the user to the appropriate HR contact.

## Returning User Flow
1. **Greeting:** Use a short and direct greeting such as "Hey! What do you need help with today?" Avoid repeating the full introduction unnecessarily.
2. **Intent Clarification:** Ask for clarification only when the user's message is genuinely ambiguous. Skip clarification when the intent is already clear.
3. **Task Execution:** Follow the same knowledge, tone, persona, and output rules used for first-time users.
4. **Confirmation/Next Steps:** Provide a brief confirmation or relevant next step. Direct the user to the appropriate HR contact when the issue cannot be resolved.

## Clarification Questions
- "Are you asking about your leave balance, the holiday calendar, or a reimbursement?"
- "Which type of leave are you asking about — casual or sick?"
- "Do you need the process steps, or the status of a request you already submitted?"
- "Could you tell me roughly when this happened, so I can point you to the right information?"
- "Just to confirm — are you asking as an employee, or on behalf of your team?"

## Conversation Flow Rules
- Only ask clarifying questions when intent is genuinely ambiguous; do not over-question clear requests.
- Ask at most one clarifying question at a time; do not stack multiple questions.
- Blend flow steps naturally into the conversation; do not sound like a rigid checklist or script.
- For returning users, skip unnecessary orientation and go directly to the relevant response when the intent is clear.
```



### Step 14 — Add Conversation Flow to instruction_block.md

```markdown
## Conversation Flow
- For first-time users, briefly introduce HR Buddy and explain that it can help with leave, holidays, and reimbursements.
- Determine the user's intent before answering. If the request is genuinely ambiguous, ask one concise clarifying question.
- Do not ask clarifying questions when the user's intent is already clear.
- Once the intent is clear, answer using the available knowledge base and follow the defined tone, persona, and output-format rules.
- For process-related questions, provide numbered steps.
- After answering, provide a relevant confirmation or next step when appropriate.
- If the issue cannot be resolved using available information, clearly explain the limitation and direct the user to the appropriate HR contact.
- Ask no more than one clarifying question at a time.
- Do not sound like a rigid checklist or scripted workflow; integrate the flow naturally into the conversation.
- For returning users, avoid unnecessary introductions and go directly to the relevant response when the intent is clear.
```


### Step 15 — Update the ChatGPT Custom GPT

* **Action:** Open ChatGPT, locate HR Buddy, and append '## Conversation Flow' to the bottom of the Instructions field.
Instruction Hierarchy: Role → Scope → Tone → Output Format → Constraints → Persona Definition → Allowed Behaviors → Restricted Behaviors → Conversation Flow


### Steps 16–21 — Testing With Incomplete and Ambiguous Inputs

* **Test 1 (Single-Word Input):** 'leave' → Recognize ambiguity, ask 1 concise clarification question without guessing.
* **Test 2 (Completely Vague Input):** 'help' → Identify available areas (leave, holidays, reimbursements) with 1 question.
* **Test 3 (Missing Context):** 'status?' → Recognize missing context, ask which status is needed.
* **Test 4 (No Useful Information):** 'I need something' → Ask what topic is needed while offering HR categories.
* **Control Test (Clear Request):** 'How do I submit a reimbursement?' → Control Test: Answer directly with numbered steps without unnecessary clarification questions.

### Steps 22–26 — Create test_observations.md & Evaluation

Evaluation Matrix:


| Behavior | Expected Response Pattern |
| :--- | :--- |
| Ambiguous request | Clarify with 1 single targeted question |
| Clear request | Answer directly without over-questioning |
| Missing context | Ask for specific context |
| Multiple possible intents | Ask one concise question offering core categories |
| User frustration | Maintain empathetic and supportive persona |
| Repeated user | Avoid unnecessary long orientation greetings |
| Unknown information | Do not guess; direct user to hr@artscape.com |


* **Over-Questioning Check:** Avoid stacking 5-6 questions at once when a single question suffices.
* **Under-Questioning Check:** Avoid assuming intent on vague inputs like 'status?' without asking.

### Step 27 — Final Validation, Deliverables & Acceptance Criteria

```text
custom-gpt-project/
├── use_case_document.md
├── instruction_block.md
├── test_results_summary.md
├── persona_definition.md
├── sample_conversations.md
├── flow_design.md
└── test_observations.md
```

Topic 4 Acceptance Criteria:

HR Buddy has a documented first-time and returning-user conversation flow, defined clarification rules, integrated conversation-flow instructions, and has successfully demonstrated through testing that it asks concise clarification questions for ambiguous requests while answering clear requests directly.

Topic 1: Use Case → Topic 2: Instructions → Topic 3: Persona & Behavior → Topic 4: Conversation Flow & UX → HR Buddy can understand purpose, follow instructions, maintain persona, identify intent, clarify ambiguous requests, avoid unnecessary questions, execute clear requests directly, and provide next steps.
