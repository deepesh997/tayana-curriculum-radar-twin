# Hands-On (`HO`) Course Template Specification

## Directory Layout
```text
<Course_Name>_Hands_On/
├── README.md
├── <Course_Name>_Hands_On_10_Projects_Tracker.xlsx
├── Project_1/
│   ├── concept_guide.md
│   ├── requirement_document.md
│   ├── implementation_plan.md
│   └── test_plan.md
└── Project_2/ ... Project_N/
```

## Required 4-Document Format Per Project

1. **`concept_guide.md`**
   * Title: `# 📘 Project {N}: {Title} ({AppName})`
   * `## Concept Document (\`concept_guide.md\`)`
   * Overview + Estimated Time + Mode/Model
   * `### 1. Core Concepts Taught` (bulleted)
   * `mermaid` `flowchart LR` diagram (quote node labels containing parentheses/brackets)

2. **`requirement_document.md`**
   * `### 1. Project Overview` (concise summary of what is being built, target users, ecosystem/platform, and expected outcome)
   * `### 2. Problem Statement` (specific business/practitioner pain point, why legacy approaches fail, and how this solution solves it)
   * `### 3. Project Scope`
   * `### 4. Functional & Non-Functional Requirements` table (`ID | Requirement | Priority | Acceptance Criteria`)
   * `### 5. Security, Privacy & Error-Handling Gates` (never hardcode API keys; input validation; safe JSON/DB rules)

3. **`implementation_plan.md`**
   * Strict chronological **"what to do first → next → last"** structure:
     * **Step 0:** Prerequisites & Low-Code Setup (e.g., AI Studio Plan Mode, OpenAI Codex + ChatGPT Plus plan / `.env`)
     * **Phase 1:** Starter Prompt / App Creation (with inline Base64 screenshots if provided for this project)
     * **Phase 2:** Structured JSON `responseSchema`, Grounding, or Data/Delegation Rules
     * **Phase 3:** Multiple Sequential Follow-Up Prompts (because the first build often misses requirements—provide 3–6 targeted prompts for validation, missing features, conversation guardrails, and UI polish)
     * **Phase 4:** Run, Test, GitHub Sync / Vercel Deploy (or local verification)
   * **Screenshot Rule:** Only embed Base64 screenshots belonging to **that specific project**, mapped inline directly below the step they illustrate.

4. **`test_plan.md`**
   * `### 1. QA Test Matrix` (`Test ID | Input / Scenario | Expected Result | Pass/Fail`)
   * `### 2. Common Troubleshooting Fixes`
   * `### 3. Marking Criteria (100 Marks)` (`Passing: >= 75 | Distinction: >= 90`)
   * `### 4. Submission Checklist`
