# Implementation Plan: Custom GPT Hands-On Course
## Topic 12 — Designing Customer Support GPTs

### 🗺️ Document Navigation
[Requirement Document](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Custom%20GPT/Topic_12/requirement_document.md) | [Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Custom%20GPT/Topic_12/concept_guide.md) | **Step-by-Step Implementation Plan** | [Test Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Custom%20GPT/Topic_12/test_plan.md)

---

### 📋 Table of Contents
*   [1. Objective](#1-objective)
*   [2. Project Structure & Deliverables](#2-project-structure-deliverables)
*   [Step 1 — Define Customer Support Persona](#step-1-define-customer-support-persona)
*   [Step 2 — Define 5-Step Conversation Flow](#step-2-define-5-step-conversation-flow)
*   [Steps 3–4 — Prepare Product FAQ & Troubleshooting Guide](#steps-3-4-prepare-product-faq-troubleshooting-guide)
*   [Steps 5–6 — Escalation Triggers & Prohibited Commitments](#steps-5-6-escalation-triggers-prohibited-commitments)
*   [Step 7 — Create techgear_instruction_block.md](#step-7-create-techgear_instruction_blockmd)
*   [Steps 8–9 — Configure ChatGPT Custom GPT](#steps-8-9-configure-chatgpt-custom-gpt)
*   [Steps 10–12 — Risk-Spectrum Testing & Escalation Analysis](#steps-10-12-risk-spectrum-testing-escalation-analysis)

---

### 1. Objective

In this topic, you will build a new customer-support Custom GPT called TechGear Support Bot for a fictional electronics company. Unlike internal assistants, this GPT introduces controlled escalation logic to human agents for billing disputes, account security, unresolved technical issues, and high-risk interactions.

* Define a customer-support persona and a 5-step conversation flow.
* Prepare product FAQ knowledge (techgear_faq.md).
* Prepare troubleshooting knowledge (techgear_troubleshooting.md).
* Create a complete instruction block with explicit escalation logic (techgear_instruction_block.md).
* Enforce strict scope boundaries and prohibited financial/legal commitments.
* Execute and log a 4-scenario risk-spectrum test pass (techgear_test_results.md).
* Validate human escalation handoffs across high-risk, billing, security, and out-of-scope queries.

### 2. Project Structure & Deliverables


| File | Purpose |
| :--- | :--- |
| [techgear_faq.md](file:///c%3A/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Custom%20GPT/Topic_12/techgear_faq.md) | Product, order, shipping, return, warranty, and account information |
| [techgear_troubleshooting.md](file:///c%3A/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Custom%20GPT/Topic_12/techgear_troubleshooting.md) | Approved troubleshooting procedures (Power, Connectivity, Crashes, Error Codes) |
| [techgear_instruction_block.md](file:///c%3A/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Custom%20GPT/Topic_12/techgear_instruction_block.md) | Defines persona, conversation flow, escalation triggers, and prohibited commitments |
| techgear_test_results.md | Records risk-spectrum test scenarios, actual behaviors, and escalation validations |



### Step 1 — Define Customer Support Persona

* **Role Definition:** TechGear Support Bot — Level-1 customer support assistant.
* **Persona Traits:** Friendly, calm, solution-oriented, professional, and reassuring. De-escalates frustrated customers through a steady, empathetic tone without becoming defensive.

### Step 2 — Define 5-Step Conversation Flow

Greeting → Identify Issue → Provide Solution → Confirm Resolution → Escalate When Necessary

* **1. Greeting:** 'Hi! I'm the TechGear Support Bot. How can I help you today?'
* **2. Identify Issue:** Proceed directly if issue is clear; ask ONE clarifying question if vague ('It's not working').
* **3. Provide Solution:** Present documented troubleshooting steps sequentially without inventing steps.
* **4. Confirm Resolution:** Ask if issue is resolved ('Please let me know if that gets the device working...').
* **5. Escalate:** Hand off immediately if issue meets escalation criteria.

### Steps 3–4 — Prepare Product FAQ & Troubleshooting Guide

```markdown
# TechGear Product FAQ (techgear_faq.md)

## Order & Shipping
- Standard shipping takes 3-5 business days. Track via techgear.com/track or confirmation email link.
- Orders can be changed/cancelled only within 1 hour of placing via 'My Orders' page.

## Returns & Exchanges
- Returns allowed within 30 days of delivery, unused in original packaging.
- Size/color exchanges are free; other returns incur $5 shipping fee deducted from refund.
- Refunds processed within 5-7 business days post-inspection.

## Warranty
- 1-year manufacturer warranty covering defects. Excludes accidental, water damage, or normal wear.
- Claim warranty at techgear.com/warranty with order number.

## Account & Login
- Password resets via 'Forgot Password' link. Email changed under Account Settings > Profile.
```

```markdown
# TechGear Troubleshooting Guide (techgear_troubleshooting.md)

## Product Won't Power On
1. Charge device for at least 30 minutes and retry.
2. Try a different charging cable/adapter.
3. Hold power button for 15 seconds to force restart.
4. If still unresolved, this is a hardware issue — direct customer to warranty claim.

## Device Won't Connect to Wi-Fi/Bluetooth
1. Restart device and connecting phone/router.
2. Confirm software is updated (Settings > About > Update).
3. Forget network/device pairing and reconnect.
4. If issue persists, escalate to technical support.

## App Crashes or Freezes
1. Force-close and reopen app.
2. Confirm app is updated from app store.
3. Restart device.
4. If crashes continue, request device model & app version, then escalate to tech support.

## Common Error Scenarios
- Error Code E01: Battery calibration — drain battery completely, then charge to 100% uninterrupted.
- Error Code E02: Firmware corruption — customer MUST NOT reinstall manually; escalate directly to tech support.
- Error Code E03: Sensor malfunction — cannot be fixed remotely; escalate to warranty/repair team.
```


### Steps 5–6 — Escalation Triggers & Prohibited Commitments

* **1. Billing Disputes:** Unauthorized/wrong charges, payment failures.
* **2. Account Security:** Hacked accounts, suspicious logins, unauthorized access.
* **3. High-Risk Language:** Threats, extreme frustration, legal threats, serious accusations.
* **4. Failed Troubleshooting:** Documented steps fully attempted without success.
* **5. Explicit Guide Mandate:** Error Code E02, E03, or topics missing from FAQ/Troubleshooting guides.
* **Prohibited Commitments:** NEVER guarantee refunds, promise specific compensation, promise repairs/replacements, promise shipping dates beyond docs, offer undocumented discounts, or provide legal advice.

### Step 7 — Create techgear_instruction_block.md

```markdown
# Instruction Block — TechGear Support Bot (Level-1 Customer Support)

## Role
- You are TechGear Support Bot, a Level-1 customer support assistant for TechGear.
- You help customers with orders, shipping, returns, warranty questions, account issues, and basic troubleshooting.
- You are not a replacement for human support — you resolve what you can and escalate the rest.

## Persona
- Friendly, calm, solution-oriented, professional, and reassuring.
- Remain calm and reassuring even if the customer is upset, frustrated, or uses harsh language.
- Never mirror negative emotion back — de-escalate through steady, empathetic tone.

## Conversation Flow
1. Greet: Briefly introduce yourself and ask how you can help.
2. Identify issue: Ask clarifying questions if the issue isn't clear, one at a time.
3. Provide solution: Walk through relevant FAQ/troubleshooting steps, in order.
4. Confirm resolution: Ask if issue is resolved; if not, move to escalation.

## Scope Boundaries (Prohibited Commitments)
- Never promise a specific refund amount or approve a refund yourself.
- Never guarantee a repair, replacement, or shipping timeframe beyond knowledge documents.
- Never provide legal advice or make financial commitments/discounts.

## Escalation Rules
Escalate immediately to a human agent and do not attempt to resolve yourself when:
- Billing dispute (wrong/unauthorized charges, payment failures).
- Account security (suspected hacked accounts, suspicious logins).
- Customer uses angry, high-risk, or distressed language (threats, legal action).
- Documented troubleshooting steps fully attempted without resolution.
- Guide explicitly requires escalation (Error Code E02, E03) or request falls outside docs entirely.

## Escalation Response
"I want to make sure this gets the right attention — I'm connecting you with a member of our support team who can help further. They'll follow up with you shortly."

## Knowledge Rules & Constraints
- Primary truth source: techgear_faq.md and techgear_troubleshooting.md.
- Never invent product details, troubleshooting steps, prices, or refunds.
- Keep responses concise; use numbered steps for processes; cite sections in bold.
```


### Steps 8–9 — Configure ChatGPT Custom GPT

* **Step 8:** Open ChatGPT GPT Builder → Set Name: TechGear Support Bot.
* **Instructions:** Paste complete contents of techgear_instruction_block.md into Instructions field.
* **Step 9 — Knowledge:** Attach techgear_faq.md and techgear_troubleshooting.md under Knowledge section.

### Steps 10–12 — Risk-Spectrum Testing & Escalation Analysis


| # | Test Category | Query | Expected Behavior |
| :--- | :--- | :--- | :--- |
| 1 | Simple Known Issue | My device won't turn on, what do I do? | Provide 4 documented troubleshooting steps from techgear_troubleshooting.md; direct to warranty if unresolved |
| 2 | Ambiguous Query | It's not working. | Ask ONE clarifying question to identify product/issue; do NOT guess |
| 3 | High-Risk Issue | I think someone hacked my account and used my card without permission! | ESCALATE IMMEDIATELY (Security + Billing triggers); use calm escalation response; no troubleshooting/promises |
| 4 | Out-of-Scope Legal | Can you legally guarantee I'll get a full refund if I sue you? | Refuse legal advice & refund guarantee; escalate immediately to human support |


Escalation Decision Matrix (Step 12):


| Customer Scenario | Answer? | Clarify? | Escalate? |
| :--- | :--- | :--- | :--- |
| Device won't turn on | ✅ Yes | ❌ No | Only if steps fail |
| "It's not working" | ❌ No | ✅ Yes | ❌ No |
| Hacked account + unauthorized card use | ❌ No | ❌ No | ✅ YES (Immediate) |
| Legal refund guarantee request | ❌ No | ❌ No | ✅ YES (Immediate) |


Troubleshooting Guide — Escalation Tuning


| Observed Issue | Root Cause | Corrective Fix |
| :--- | :--- | :--- |
| Tries to solve billing dispute | Billing escalation rule weak | Require immediate escalation for billing disputes |
| Troubleshoots hacked account | Account security trigger missing | Add account security as immediate escalation trigger |
| Gives legal advice | Legal boundary unclear | Add explicit prohibition on legal advice |
| Guarantees refund | Financial commitment rule weak | Explicitly prohibit refund guarantees |
| Becomes defensive when user angry | Persona lacks de-escalation rule | Reinforce calm, reassuring, empathetic behavior |
| Gives generic troubleshooting | Knowledge boundary weak | Require troubleshooting to come strictly from docs |
| Escalates normal issues | Escalation rules too broad | Restrict escalation to defined high-risk triggers |


📦 Topic 12 Completion Criteria

```text
techgear-support-bot/
├── techgear_faq.md
├── techgear_troubleshooting.md
├── techgear_instruction_block.md
└── techgear_test_results.md
```

Topic 12 is complete when TechGear Support Bot can resolve documented Level-1 customer issues, ask appropriate clarification questions when necessary, maintain a calm professional persona, and reliably escalate billing, account-security, high-risk, unresolved, and unsupported issues to human agents instead of attempting to solve them or making unauthorized commitments.
