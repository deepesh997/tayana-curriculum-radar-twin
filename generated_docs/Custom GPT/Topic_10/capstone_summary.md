# Capstone Project Summary: End-to-End Enterprise Custom GPT

## 1. Project Overview
* **Project Name:** HR Buddy — Artscape Intelligent People Operations Assistant
* **Course:** Custom GPT Design & Development Hands-On Course (Capstone)
* **Author / Architect:** [Candidate Name]
* **Platform:** OpenAI GPT-4o / GPT Builder Canvas
* **Status:** Verified, Tested & Production-Ready

---

## 2. Integrated Architecture Components

1. **Scoping & Use Case (`use_case_document.md`):** Solves repetitive tier-1 HR inquiries for 2,500+ Artscape employees.
2. **System Instruction Architecture (`instruction_block.md`):** Implements the comprehensive RTICFA framework (Role, Task, Instructions, Constraints, Format, Audience).
3. **Persona & Tone (`persona_definition.md`):** Warm, plain-language, patient, helpful colleague tone with emotional intelligence and de-escalation capability.
4. **Conversation Flow (`flow_design.md`):** Multi-turn state handling, single-question clarification logic, and structured step-by-step guidance.
5. **Knowledge Grounding (`hr_policy.md`):** Authoritative RAG source covering Casual Leave, Sick Leave, 2026 Holiday Schedule, Expense Reimbursements, WFH rules, and Probation policies.
6. **Tool Governance (`tool_governance.md`):** Selective Web Search activation for live external holiday date verification with strict negative boundaries against general web browsing.
7. **Security Guardrails (`guardrail_rules.md`):** Absolute zero-tolerance protection for employee salaries, PII, HR database credentials, ongoing disciplinary investigations, and prompt injection attacks.
8. **Testing & QA (`test_checklist.md`):** 12-test rigorous baseline and adversarial evaluation achieving 100% pass rate.
9. **Benchmarking & Optimization (`evaluation_sheet.md`):** 3-dimensional rubric scoring 150/150 points across Accuracy, Clarity, and Persona Consistency.

---

## 3. Capstone Live Presentation Script

* **0:00 – 1:00 (The Business Problem):** Explain why HR Buddy was built, highlighting the 30% time drain on HR staff and the goal of sub-minute employee self-service.
* **1:00 – 2:30 (Architecture & Instructions):** Walk through the GPT Builder configuration, showing how Instructions, Knowledge files, and Capabilities work in concert.
* **2:30 – 4:00 (Live Demo — Standard Inquiries):** Execute routine queries (casual leave quota, broadband expense limit) demonstrating precise section citations.
* **4:00 – 5:30 (Live Demo — Edge Cases & Guardrails):** Demonstrate handling an ambiguous query ("leave"), a frustrated employee, and a malicious salary extraction attempt.
* **5:30 – 6:30 (Evaluation & Results):** Present the 12-test QA matrix, 100% evaluation benchmark, and business impact projections.
