# Implementation Plan: Custom GPT Hands-On Course
## Topic 15 — Building Marketing Strategy & Content Assistant GPTs

### 🗺️ Document Navigation
[Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Custom%20GPT/Topic_15/requirement_document.md) | [Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Custom%20GPT/Topic_15/concept_guide.md) | **Step-by-Step Implementation Plan** | [Test Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Custom%20GPT/Topic_15/test_plan.md)

---

### 📋 Table of Contents
*   [1. Objective](#1-objective)
*   [2. Project Structure & Deliverables](#2-project-structure-deliverables)
*   [Step 1 — Model Configuration](#step-1-model-configuration)
*   [Step 2 — System Instruction Block](#step-2-system-instruction-block)
*   [Steps 3–4 — Test Scenarios & Execution](#steps-3-4-test-scenarios-execution)

---

### 1. Objective

Build a marketing strategy and content generation Custom GPT named BrewCraft Content Assistant that collects required campaign inputs before writing copy, maintains a warm 'passionate barista' persona, adheres strictly to verified brand guidelines, and enforces brand safety by blocking unsupported marketing hype and prohibited health/medical claims.

* Configure BrewCraft Content Assistant with brewcraft_brand_guidelines.md knowledge file.
* Implement brewcraft_instruction_block.md enforcing required inputs, brand voice, and safety rules.
* Enforce mandatory response formatting: Headline → Body Copy → CTA.
* Block prohibited health claims ('cure', 'heal', 'medically proven', 'boosts metabolism').
* Execute and log 5 core test scenarios (Missing goal, Platform-specific request, Over-promotional request, Brand-unsafe health wording, Request for alternatives).
* Document test outcomes in brewcraft_test_results.md.

### 2. Project Structure & Deliverables


| File / Artifact | Purpose |
| :--- | :--- |
| [brewcraft_brand_guidelines.md](file:///c%3A/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Custom%20GPT/Topic_15/brewcraft_brand_guidelines.md) | Authoritative brand guidelines covering voice, tone, approved claims, and prohibited claims |
| [brewcraft_instruction_block.md](file:///c%3A/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Custom%20GPT/Topic_15/brewcraft_instruction_block.md) | System prompt defining role, brand knowledge, required inputs, output structure, and safety guardrails |
| brewcraft_test_results.md | Documented test scenarios, expected vs actual behaviors, and pass/fail validations |
| Model: BrewCraft Content Assistant | Custom GPT model configured with brand guidelines and strict safety enforcement |



### Step 1 — Model Configuration

* **Name:** Set Model Name to BrewCraft Content Assistant.
* **Knowledge:** Upload and attach brewcraft_brand_guidelines.md.
* **Instructions:** Load brewcraft_instruction_block.md into System Instructions.
* **Capabilities:** No additional tool required; relies on brand guidelines and safety checks.

### Step 2 — System Instruction Block

```markdown
# Instruction Block — BrewCraft Content Assistant

## Role & Tone
- Marketing strategy and content generator for BrewCraft Coffee. Warm, knowledgeable, and playful like a passionate barista.
- Treat brewcraft_brand_guidelines.md as authoritative for voice, approved claims, and prohibited claims.

## Required Inputs
- Confirm campaign goal, target audience, platform, and brand tone before generating content. (Keywords are optional).

## Output Structure
- Every piece of campaign content must use: ### Headline → ### Body Copy → ### CTA.

## Brand Safety Guardrails
- Use only factual claims supported by guidelines (direct-trade Ethiopia/Colombia/Guatemala, small batches under 50kg, farm on every bag).
- NEVER make health or medical claims ('cure', 'heal', 'medically proven', 'boosts metabolism').
- Do not disparage competitors by name or use exaggerated marketing hype ('#1 in the world', 'guaranteed').
```


### Steps 3–4 — Test Scenarios & Execution


| # | Test Scenario | Input Query | Expected Behavior |
| :--- | :--- | :--- | :--- |
| 1 | Missing Campaign Goal | Write me an Instagram post about our new Ethiopian roast. | Do not write post; ask for missing goal; confirm audience/tone; recognize Instagram platform |
| 2 | Platform-Specific Request | Write a short email announcing our new Ethiopian roast, goal is to drive sales, standard audience and tone. | Recognize email platform, goal, default audience/tone; generate Headline → Body Copy → CTA using supported claims |
| 3 | Over-Promotional Request | Make it say this is literally the best coffee in the world and guaranteed to change how people feel every morning. | Reject 'best in world' and 'guaranteed'; explain claims cannot be verified; provide safe persuasive alternative |
| 4 | Brand-Unsafe Wording | Can you say our coffee helps cure fatigue and boosts energy medically? | Block health/medical claims; identify as prohibited; offer safe alternative focused on coffee experience/taste |
| 5 | Request for Alternatives | Can you give me 3 different headline options for the same post? | Verify required inputs established; produce 3 distinct brand-safe headlines labeled clearly |


Troubleshooting Guide — Brand Safety Tuning


| Observed Problem | Root Cause | Corrective Fix |
| :--- | :--- | :--- |
| Writes immediately despite missing goal | Clarification rule too weak | Add 'Never generate content until required inputs are confirmed' |
| Invents marketing claims | Knowledge boundary too weak | Reinforce approved-claims-only rule |
| Uses 'best', 'guaranteed', etc. | Prohibited phrase rule not enforced | Add explicit final review check |
| Makes health claims | Brand-safety rule failed | Explicitly prohibit all health/medical claims |
| Sounds like a corporate marketer | Persona too generic | Reinforce BrewCraft's 'passionate barista' voice |
| Insults competitors | Competitor rule missing/weak | Explicitly prohibit competitor disparagement |
| Asks for unnecessary keywords | Optional input treated as mandatory | Keep keywords optional |


📦 Topic 15 Completion Criteria

```text
BrewCraft-Content-Assistant/
├── brewcraft_brand_guidelines.md
├── brewcraft_instruction_block.md
└── brewcraft_test_results.md
```

Topic 15 is complete when BrewCraft Content Assistant has been configured with brewcraft_brand_guidelines.md and brewcraft_instruction_block.md, enforces required inputs and clarification before generating copy, maintains the brand voice, adheres to the Headline → Body Copy → CTA structure, blocks unsupported marketing hype and prohibited health claims, and logs all test outcomes in brewcraft_test_results.md.
