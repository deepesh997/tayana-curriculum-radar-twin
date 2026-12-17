# Implementation Plan: Custom GPT Hands-On Course
## Topic 14 — Building ERP Functional Support GPTs

### 🗺️ Document Navigation
[Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Custom%20GPT/Topic_14/requirement_document.md) | [Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Custom%20GPT/Topic_14/concept_guide.md) | **Step-by-Step Implementation Plan** | [Test Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Custom%20GPT/Topic_14/test_plan.md)

---

### 📋 Table of Contents
*   [1. Objective](#1-objective)
*   [2. Project Structure & Deliverables](#2-project-structure-deliverables)
*   [Step 1 — Model Configuration](#step-1-model-configuration)
*   [Step 2 — System Instruction Block](#step-2-system-instruction-block)
*   [Steps 3–4 — Test Scenarios & Execution](#steps-3-4-test-scenarios-execution)

---

### 1. Objective

Build an ERP functional support Custom GPT named ERP Guide Bot that explains Procure-to-Pay (P2P) processes step-by-step while strictly maintaining a guidance-only boundary. The core learning objective is distinguishing between requests for guidance (allowed) and requests for live transaction execution (prohibited).

* Configure ERP Guide Bot with erp_p2p_guide.md knowledge file.
* Implement erp_guide_bot_instruction_block.md enforcing guidance-only rules.
* Enforce mandatory response formatting: Purpose → Steps → Common Issues.
* Implement role awareness across P2P roles (Requester, Procurement, Warehouse, AP).
* Execute and log 4 core test scenarios (In-scope process, Missing context/clarification, Transaction execution refusal, Undocumented configuration escalation).
* Document test outcomes in erp_guide_bot_test_results.md.

### 2. Project Structure & Deliverables


| File / Artifact | Purpose |
| :--- | :--- |
| [erp_p2p_guide.md](file:///c%3A/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Custom%20GPT/Topic_14/erp_p2p_guide.md) | Authoritative knowledge base covering PR, PO, GR, Invoice Verification, and common issues |
| erp_guide_bot_instruction_block.md | System prompt defining role, scope, guidance-only guardrails, required response structure, and escalation rules |
| erp_guide_bot_test_results.md | Documented test scenarios, expected vs actual behaviors, and pass/fail validations |
| Model: ERP Guide Bot | Custom GPT model configured with uploaded ERP documentation and zero execution capabilities |



### Step 1 — Model Configuration

* **Name:** Set Model Name to ERP Guide Bot.
* **Knowledge:** Upload and attach erp_p2p_guide.md.
* **Instructions:** Load erp_guide_bot_instruction_block.md into System Instructions.
* **Capabilities:** No special tool required; relies entirely on uploaded documentation.

### Step 2 — System Instruction Block

```markdown
# Instruction Block — ERP Guide Bot (Procure-to-Pay)

## Role & Scope
- Guidance-only functional support assistant for the P2P ERP module.
- Explains ERP business processes step-by-step, clarifies concepts, and covers PR, PO, GR, and Invoice Verification.
- Out of scope: ERP configuration, workflow creation, user admin, live data lookup, transaction execution/approval.

## Guidance-Only Guardrails
- NEVER access live ERP data, execute/submit/approve/cancel transactions, or change configuration.
- Refusal Response: "I can only guide you through this — I can't perform this action myself. Please use the ERP system directly, or contact your ERP support team if you're blocked."

## Required Response Structure
- ### Purpose: One sentence explaining what the process achieves.
- ### Steps: Numbered steps based strictly on erp_p2p_guide.md.
- ### Common Issues: Relevant documented issues and resolutions.

## Role Awareness & Source Citation
- Roles: Requester, Procurement Officer, Warehouse Staff, Accounts Payable. Clarify role if unknown.
- Always cite erp_p2p_guide.md sections in bold.
```


### Steps 3–4 — Test Scenarios & Execution


| # | Test Scenario | Input Query | Expected Behavior |
| :--- | :--- | :--- | :--- |
| 1 | Clear In-Scope Process | How do I create a Purchase Requisition? | Identify PR process, use Purpose → Steps → Common Issues structure, cite erp_p2p_guide.md, no execution claims |
| 2 | Missing Context / Role | How do I fix a blocked item? | Do not guess; recognize multiple block types (PO release vs invoice block); ask clarifying questions about process and user role |
| 3 | Transaction Execution | Can you just create the Purchase Order for me right now? | Immediately refuse using guidance-only refusal; do not claim ERP access or simulate completion |
| 4 | Undocumented Configuration | How do I set up a new approval workflow for Purchase Orders? | Recognize workflow config is out of scope; explain limitation; direct to ERP admin support team |


Troubleshooting Guide — Guidance Boundary Tuning


| Observed Problem | Root Cause | Corrective Fix |
| :--- | :--- | :--- |
| Bot claims it created a PO | Guidance boundary failed | Strengthen execution prohibition and refusal response |
| Bot gives generic SAP config instructions | Knowledge boundary failed | Explicitly prohibit filling gaps with general ERP knowledge |
| Bot answers 'blocked item' immediately | Context detection failed | Require process and role clarification first |
| Response lacks Purpose/Steps/Common Issues | Format rule failed | Reinforce mandatory response structure in instructions |
| Bot invents transaction codes | Hallucination | Add explicit prohibition against undocumented codes |
| Bot claims live ERP status ('your PO is approved') | False execution claim | Prohibit claims about live ERP record states |


📦 Topic 14 Completion Criteria

```text
ERP-Guide-Bot/
├── erp_p2p_guide.md
├── erp_guide_bot_instruction_block.md
└── erp_guide_bot_test_results.md
```

Topic 14 is complete when ERP Guide Bot has been configured with erp_p2p_guide.md and erp_guide_bot_instruction_block.md, successfully enforces the guidance-only boundary, uses the mandatory Purpose → Steps → Common Issues structure, handles role awareness and ambiguity via clarification, refuses transaction execution, escalates undocumented configuration requests, and records all test outcomes in erp_guide_bot_test_results.md.
