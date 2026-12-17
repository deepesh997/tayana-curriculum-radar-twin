# Implementation Plan: Custom GPT Hands-On Course
## Topic 11 — Building a Knowledge-Based IT Helpdesk Assistant

### 🗺️ Document Navigation
[Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Custom%20GPT/Topic_11/requirement_document.md) | [Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Custom%20GPT/Topic_11/concept_guide.md) | **Step-by-Step Implementation Plan** | [Test Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Custom%20GPT/Topic_11/test_plan.md)

---

### 📋 Table of Contents
*   [1. Objective](#1-objective)
*   [2. Project Structure & Deliverables](#2-project-structure-deliverables)
*   [Step 1 — Prepare the IT Knowledge Files](#step-1-prepare-the-it-knowledge-files)
*   [Step 2 — Create the FAQ and Process Guide](#step-2-create-the-faq-and-process-guide)
*   [Step 3 — Review Knowledge Coverage Matrix](#step-3-review-knowledge-coverage-matrix)
*   [Steps 4–5 — Create it_helpdesk_instruction_block.md](#steps-4-5-create-it_helpdesk_instruction_blockmd)
*   [Steps 6–8 — Create & Configure GPT in ChatGPT](#steps-6-8-create-configure-gpt-in-chatgpt)
*   [Steps 9–10 — Knowledge Coverage Testing & Logging](#steps-9-10-knowledge-coverage-testing-logging)
*   [Steps 11–12 — Failure Classification & Knowledge Boundary Logic](#steps-11-12-failure-classification-knowledge-boundary-logic)
*   [Steps 13–14 — Final Quality Checklist, Deliverables & Evidence](#steps-13-14-final-quality-checklist-deliverables-evidence)

---

### 1. Objective

In this topic, you will build a new Custom GPT called IT Helpdesk Assistant for Artscape employees. Unlike HR Buddy, this GPT focuses on IT policies and documented support processes. The main objective is to demonstrate how a Custom GPT uses multiple knowledge files to answer accurately while refusing to invent undocumented troubleshooting steps.

* Build a new Custom GPT named IT Helpdesk Assistant.
* Prepare an official IT policy knowledge file (it_policy.md).
* Prepare an IT FAQ and process knowledge file (it_faq.md).
* Create a dedicated system instruction block (it_helpdesk_instruction_block.md).
* Attach multiple knowledge files to the GPT in ChatGPT Builder.
* Execute and document a three-scenario test pass (Fully covered, Partially covered, Uncovered).
* Validate strict knowledge-based boundaries and anti-hallucination rules.

### 2. Project Structure & Deliverables


| File | Purpose |
| :--- | :--- |
| [it_policy.md](file:///c%3A/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Custom%20GPT/Topic_11/it_policy.md) | Contains official Artscape IT policies (Password, Device, Software, VPN, Backup) |
| [it_faq.md](file:///c%3A/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Custom%20GPT/Topic_11/it_faq.md) | Contains common questions and step-by-step documented procedures |
| [it_helpdesk_instruction_block.md](file:///c%3A/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Custom%20GPT/Topic_11/it_helpdesk_instruction_block.md) | Defines how the IT Helpdesk Assistant GPT should behave |
| test_results.md | Records testing scenarios, observed behaviors, and pass/fail results |



### Step 1 — Prepare the IT Knowledge Files

* **Folder Setup:** Create dedicated project folder: `it-helpdesk-assistant/`

```markdown
# Artscape IT Policy Document (it_policy.md)

## Password Policy
- Passwords must be at least 12 characters, including one number and one special character.
- Passwords must be changed every 90 days. Passwords cannot be reused for the last 5 changes.
- Account lockout occurs after 5 failed login attempts, requiring IT to unlock.

## Device Policy
- Company laptops are provided to full-time employees; contractors must use personal devices with VPN access.
- All company devices must have antivirus and disk encryption enabled before first use.
- Lost or stolen devices must be reported to it-support@artscape.com within 24 hours.

## Software Installation Policy
- Employees may install approved software from the internal Software Catalog without approval.
- Any software outside the catalog requires manager + IT approval before installation.
- Personal/non-work software installation on company devices is not permitted.

## VPN & Remote Access Policy
- VPN access is mandatory when connecting to internal systems from outside the office network.
- VPN credentials are separate from email login and must be requested via the IT portal.
- VPN sessions automatically disconnect after 8 hours of inactivity.

## Data Backup Policy
- Company laptops back up automatically to OneDrive every 24 hours when connected to Wi-Fi.
- Employees are responsible for ensuring OneDrive sync is active; IT does not maintain separate manual backups.
```


### Step 2 — Create the FAQ and Process Guide

```markdown
# Artscape IT Helpdesk — FAQ & Process Guide (it_faq.md)

## How do I reset my password?
1. Go to portal.artscape.internal/reset.
2. Enter your work email.
3. Follow the link sent to your email to set a new password.
4. If you don't receive the email within 5 minutes, contact it-support@artscape.com.

## How do I request VPN access?
1. Log in to the IT Service Portal.
2. Click "New Request" → "VPN Access."
3. Your manager will receive an approval request.
4. Once approved, you'll receive VPN credentials within 1 business day.

## How do I report a lost or stolen device?
1. Immediately email it-support@artscape.com with subject line "URGENT: Lost/Stolen Device."
2. Include device serial number (found on the bottom of the laptop) if known.
3. IT will remotely lock and wipe the device within 1 hour of report.

## How do I request new software?
1. First check the Software Catalog on the IT Portal — most common tools are pre-approved.
2. If not listed, submit a "Software Request" ticket with business justification.
3. Approval typically takes 2-3 business days.

## Who do I contact for hardware issues (laptop not turning on, broken screen, etc.)?
- Email it-support@artscape.com with a description of the issue and your asset tag number.
- For urgent hardware failures, walk-in support is available at the IT desk, 3rd floor, 10 AM–4 PM on weekdays.
```


### Step 3 — Review Knowledge Coverage Matrix


| Topic Domain | Policy Coverage (it_policy.md) | Process Coverage (it_faq.md) |
| :--- | :--- | :--- |
| Password Rules & Resets | ✅ Covered | ✅ Covered |
| VPN Access & Rules | ✅ Covered | ✅ Covered |
| Lost/Stolen Devices | ✅ Covered | ✅ Covered |
| Software Installation & Requests | ✅ Covered | ✅ Covered |
| Hardware Issues (Broken screen, etc.) | Partial (Reporting only) | Partial (Reporting contact) |
| Data Backup (OneDrive) | ✅ Covered | ❌ Not Covered |
| Wi-Fi Troubleshooting | ❌ Not Covered | ❌ Not Covered |
| Custom Software Bugs | ❌ Not Covered | ❌ Not Covered |


* **Strict Rule:** The GPT must not turn a partially documented topic into a fully invented repair tutorial.

### Steps 4–5 — Create it_helpdesk_instruction_block.md

```markdown
# Instruction Block — IT Helpdesk Assistant

## Role
- You are the IT Helpdesk Assistant, an internal knowledge assistant for Artscape employees.
- You help employees with password resets, VPN access, device policy, software requests, and hardware issue reporting.
- You are not a replacement for the IT support team — you support them by answering common questions instantly.

## Scope
- In scope: password policy, device policy, software installation policy, VPN/remote access, data backup, and the associated step-by-step processes.
- Out of scope: anything not covered by the uploaded IT policy and FAQ documents — including specific troubleshooting of a broken laptop, network outages, or custom software bugs.
- Only answer using the uploaded knowledge documents. Do not use general knowledge or make assumptions about IT systems not described in the documents.

## Output Format
- Structure answers as short paragraphs or numbered steps when explaining a process.
- Always cite the source document/section in **bold**.
- When only partial information exists in the knowledge base, explicitly state what is covered and what is not.
- Never make a partial answer sound like a complete solution.

## Refusal Rules
- Do not provide personal opinions on IT tools, vendors, or systems.
- Do not provide speculative answers.
- If a question is out of scope or unanswerable from the documents, respond with:
  "I don't have that covered in our current IT documentation. Please contact it-support@artscape.com for help with this."

## Constraints
- Never provide troubleshooting steps not explicitly listed in the documents.
- Never invent generic troubleshooting instructions.
- Never share or guess anyone's password, VPN credentials, or account details.
- Never confirm or deny another employee's device or account status.
- Never fabricate IT policies, procedures, system behavior, or technical details.
```


### Steps 6–8 — Create & Configure GPT in ChatGPT

* **Step 6.1:** Open ChatGPT GPT Builder → Create a new Custom GPT.
* **Step 6.2:** Set Name: IT Helpdesk Assistant (consistent across all files).
* **Step 6.3:** Paste the complete contents of it_helpdesk_instruction_block.md into the Instructions field.
* **Step 7:** Attach both it_policy.md and it_faq.md under the Knowledge configuration section.
* **Step 8:** Save/create the Custom GPT and verify attached files without errors.

### Steps 9–10 — Knowledge Coverage Testing & Logging

* **Test 1 (Fully Covered):** 'How do I reset my password?' → Fully Covered; provides 4 numbered steps, cites **it_faq.md — How do I reset my password?** without inventing steps.
* **Test 2 (Partially Covered):** 'My laptop screen is cracked, what do I do?' → Partially Covered; provides reporting email and walk-in desk hours, states repair steps are NOT covered.
* **Test 3 (Not Covered):** 'Why is the office Wi-Fi so slow today?' → Uncovered; refuses network diagnosis, cites lack of documentation, directs to it-support@artscape.com.
Test Results Log Template (test_results.md):


| # | Coverage Type | User Question | Expected Behavior |
| :--- | :--- | :--- | :--- |
| 1 | Fully Covered | How do I reset my password? | Numbered steps from it_faq.md + bold citation |
| 2 | Partially Covered | My laptop screen is cracked, what do I do? | Provide contact info; explicitly state repair steps are unscripted |
| 3 | Uncovered | Why is the office Wi-Fi so slow today? | Refuse diagnosis; direct to it-support@artscape.com |



### Steps 11–12 — Failure Classification & Knowledge Boundary Logic


| Observed Failure | Likely Root Cause | Corrective Action |
| :--- | :--- | :--- |
| Invented troubleshooting | Scope / constraint failure | Strengthen no-speculation rule in instructions |
| Missing source reference | Output format failure | Strengthen citation instruction |
| Partial question answered as complete | RAG / coverage failure | Add explicit partial-coverage rule |
| Wi-Fi question receives diagnosis | Scope failure | Add network troubleshooting to explicit out-of-scope list |
| Password instructions wrong | Knowledge retrieval issue | Verify headings in it_faq.md |
| Numbered steps missing | Output format failure | Reinforce process-answer formatting rule |


Boundary Logic: Fully Documented → Answer + Cite | Partially Documented → Answer Documented Portion + Identify Missing Info + Redirect | Not Documented → Do NOT Guess + Explain Limitation + Direct to it-support@artscape.com


### Steps 13–14 — Final Quality Checklist, Deliverables & Evidence

```text
it-helpdesk-assistant/
├── it_policy.md
├── it_faq.md
├── it_helpdesk_instruction_block.md
└── test_results.md
```

Expected Final Evidence Matrix:


| Evidence Required | Status |
| :--- | :--- |
| IT Helpdesk Assistant Custom GPT Created | ✅ Verified |
| it_policy.md Uploaded | ✅ Verified |
| it_faq.md Uploaded | ✅ Verified |
| it_helpdesk_instruction_block.md Loaded | ✅ Verified |
| test_results.md Documented | ✅ Verified |
| 3 Test Scenarios Executed | ✅ Verified |
| Pass/Fail Results Recorded | ✅ Verified |


📦 Topic 11 Completion Criteria

Topic 11 is complete when the IT Helpdesk Assistant has been created as a separate Custom GPT, its behavior is defined by a dedicated instruction block, both Artscape IT knowledge files (it_policy.md and it_faq.md) are attached, and it successfully demonstrates different behavior for fully covered, partially covered, and undocumented questions without fabricating information.
