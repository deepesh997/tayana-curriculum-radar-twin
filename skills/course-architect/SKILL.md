---
name: course-architect
description: >-
  Master skill for designing, generating, and verifying structured AI & Low-Code
  courses in two modes: Hands-On (HO) project packs (4-doc format per project)
  and Knowledge Universe (KU) module guides, complete with inline Base64
  screenshots, master README index, and Excel (.xlsx-only) curriculum trackers.
  Use when asked to create a course, HO projects, KU modules, curriculum tracker,
  or convert PDFs/videos/screenshots into a standardized course pack.
---

# Course Architect (Master Skill: HO & KU)

Use this master skill to build repeatable, production-grade **Hands-On (HO)** and **Knowledge Universe (KU)** courses from PDFs, DOCX specs, videos, or screenshots.

---

## 1. Choose the Course Mode First

Determine whether the user wants **HO**, **KU**, or **Both**:

| Mode | Output Folder Pattern | Unit Structure | Detailed Spec |
| :--- | :--- | :--- | :--- |
| **Hands-On (`HO`)** | `generated_docs/<Course>_Hands_On/` | **Projects only** (`Project_1`..`Project_N`), 4 `.md` files per project | [HO Template](./references/ho-template.md) |
| **Knowledge Universe (`KU`)** | `generated_docs/<Course>_Knowledge_Universe/` | **Modules/Lessons** (`Module_1`..`Module_N`), theory + console tour + lab walkthroughs | [KU Template](./references/ku-template.md) |

> **Critical Rule for `HO`:** Never put lesson summaries inside an `HO` course—`HO` folders must contain **buildable projects only**.

---

## 2. Standard Workflow (Step-by-Step)

1. **Inspect Source Material First:**
   * Read any uploaded PDFs, DOCX files, transcripts, or screenshots before authoring.
   * Preserve exact app names, starter prompts, JSON `responseSchema` blocks, test cases, and repo names from source specs.
2. **Plan Before Generating (When Scope Is Large):**
   * Present a concise plan showing the folder path, exact project/module list, and deliverables.
3. **Author Course Documents:**
   * Follow [HO Template](./references/ho-template.md) for `HO` projects or [KU Template](./references/ku-template.md) for `KU` modules.
   * For low-code / AI-builder courses (e.g., Google AI Studio Build Mode, OpenAI Codex `@OpenAI Developers` / ChatGPT Plus plan), include **sequential copy-pasteable prompts** (Starter → Schema/Grounding → Step-by-Step Feature & Guardrail Prompts → Test & Fix) rather than manual boilerplate coding.
4. **Embed Screenshots Properly (Base64 + Inline + Project-Isolated):**
   * Embed screenshots as **Base64** (`<p align="center"><img src="data:image/png;base64,..." alt="..." /></p>` or `image/jpeg`) directly **inline with the exact text step** they illustrate.
   * **Never** copy Project 1's screenshots into Projects 2–10. Keep `Project_2`–`Project_10` text-only unless project-specific screenshots are provided.
   * Exclude timeout/error-debugging screenshots if the user requests clean happy-path instructions.
5. **Create Master Index & Excel Tracker (`.xlsx` Only):**
   * Generate `README.md` with clickable links to every project/module document.
   * Generate a styled `.xlsx` workbook following [Excel Tracker Spec](./references/excel-tracker-spec.md). **Never generate `.csv` files** unless explicitly asked.
6. **Verify Before Finishing:**
   * Run [verify_course.py](./scripts/verify_course.py) on the generated course folder and confirm zero `.csv` files, valid `.xlsx`, exact file counts, and inline Base64 integrity.
