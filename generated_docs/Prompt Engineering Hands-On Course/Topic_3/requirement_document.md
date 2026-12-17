# Requirement Document: Prompt Engineering Hands-On Course
## Topic 3: Customer Support Prompting Architecture & Empathy Modeling

### 🗺️ Document Navigation
[Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt%20Engineering%20Hands-On%20Course/Topic_3/concept_guide.md) | **Requirement Document** | [Step-by-Step Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt%20Engineering%20Hands-On%20Course/Topic_3/implementation_plan.md) | [Test Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt%20Engineering%20Hands-On%20Course/Topic_3/test_plan.md)

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 3 - Customer Support Prompting Architecture & Empathy Modeling |
| **Course** | Project 2 - Prompt Engineering Hands-On Course |
| **Target Audience** | Learner / Trainee |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | August 1, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The main objective of this learning module is to guide learners through designing, testing, and documenting a multi-stage customer support prompt chain in **ChatGPT**. Learners will apply advanced prompting techniques—including persona priming, prompt chaining, empathy modeling, and reflection loops—to build a secure, compliant support agent, delivering their project via a public GitHub repository and a recorded walkthrough presentation.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Designing a multi-stage **Prompt Chain** containing three distinct execution stages:
        1. **Intent Classification Prompt:** Parses queries and categorizes them into Billing, Technical Support, Account Management, General Inquiries, or Escalation.
        2. **Empathy-Driven Responder Prompt:** Generates B2B/B2C replies based on strict company policy rules, utilizing the **CARE** framework.
        3. **Verification/Reflection Prompt:** Automatically audits the draft response to ensure no sensitive prompts are leaked and no incorrect facts are stated.
    *   Implementing specific rules to handle **angry or frustrated customers** using empathetic validation and conflict-resolution copy.
    *   Designing an **Escalation Ticket Prompt** that formats a standardized summary (Issue, Order/Ticket ID, History, Reason for Escalation) when human intervention is needed.
    *   Designing a **CRM Summarization Prompt** that converts final customer conversations into a structured Markdown or JSON log for help desks.
    *   Compiling all prompts into a **Support Prompt Library** and creating a **Chatbot Documentation Manual**.
    *   Recording a **Loom video walkthrough** (minimum 3 minutes) displaying the prompt chain in action.
    *   Publishing all deliverables to a structured public **GitHub Repository**.
*   **Out of Scope:**
    *   Writing backend software code (e.g., Python, Node.js, PHP).
    *   Integrating live webhooks, chat widgets, or connecting to external live database systems.
    *   Purchasing paid developer API credits.

---

### 3. Target Audience Requirements (Pre-requisites)
To successfully complete this project, learners must have:
*   An active internet connection and access to a web browser.
*   A free OpenAI account to access ChatGPT.
*   A free GitHub account to publish the assignment.
*   A free Loom account (or alternative screen recorder) to create the project walkthrough video.

---

### 4. Functional Requirements

Below are the key functional requirements that the learner's project submission must satisfy.

| Requirement ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **REQ-001** | Intent Classifier | The system (prompt) shall classify incoming support queries into Billing, Tech Support, Account, General Info, or Escalation. | High |
| **REQ-002** | Policy Responder | The system (prompt) shall craft replies utilizing the CARE framework, matching responses to corporate policy and declining out-of-scope inquiries. | High |
| **REQ-003** | Empathy Guardrails | The system (prompt) shall handle frustrated or angry inputs without defensive language, validating the user's emotion. | High |
| **REQ-004** | Reflection Loop | The system (prompt) shall self-verify the drafted response against policy guidelines, editing out errors prior to delivery. | High |
| **REQ-005** | Escalation Protocol | If an escalation trigger is detected (e.g. system bugs, supervisor requests), the system shall format a standardized human support ticket. | High |
| **REQ-006** | Summarization Log | The system (prompt) shall convert the completed chat history into a structured CRM summary block. | High |
| **REQ-007** | GitHub Submission | The learner shall organize the Prompt Library, sample conversations, and chatbot manuals in a public GitHub repository. | High |
| **REQ-008** | Loom Presentation | The learner shall submit a Loom video showing a live demonstration of the prompt chain and explaining their security guardrails. | High |

---

### 5. Technical Requirements

| ID | Technical Requirement | Details |
| :--- | :--- | :--- |
| **TR-001** | Repository Structure | The GitHub repository must contain: `README.md`, `support_prompt_library.md`, `conversations_portfolio.md`, and `chatbot_documentation.md`. |
| **TR-002** | Chain Sequencing | The Prompt Library must demonstrate prompt chaining: passing the output variables of the classifier prompt directly into the input parameters of the responder. |
| **TR-003** | Markdown Diagrams | The `chatbot_documentation.md` manual must include a **Mermaid.js diagram** illustrating the intent routing and escalation flow. |
| **TR-004** | Variable Standardization | Prompts must use parameter-driven brackets, e.g., `[Insert Customer Query]`, `[Insert Active Category]`, and `[Insert Company Policy]`. |

---

### 6. Stakeholders and Personas

| Persona | Role | Need |
| :--- | :--- | :--- |
| **Learner / Trainee** | Student | Needs a structured, intermediate project to learn complex prompt chaining, conflict-handling protocols, and self-auditing AI loops. |
| **Customer Support Lead** | Operations Manager | Needs to ensure AI support assistants represent the brand professionally, adhere strictly to policies, and handle complaints without escalation. |
| **Grading Assessor** | Course Instructor | Needs standardized deliverables (conversational transcripts, system documentation, and Loom walk-through) to grade prompt structure and boundary security. |

---

### 7. User Stories

| ID | User Story | Acceptance Criteria | Priority | Linked Req |
| :--- | :--- | :--- | :--- | :--- |
| **US-001** | As a customer support lead, I want the bot to classify intents accurately, so that it retrieves the correct refund or shipping policy rules. | **Given** a query about a billing dispute, **When** the classifier prompt runs, **Then** it outputs `Category: Billing` and retrieves the billing rules. | High | `REQ-001`, `REQ-002` |
| **US-002** | As an operations manager, I want the bot to review its own draft output, so that it catches policy hallucinations before they are shown to the client. | **Given** a draft email offering a $100 credit, **When** the reflection prompt runs against a $20 limit, **Then** it corrects the draft to a $20 voucher. | High | `REQ-004` |
| **US-003** | As a support agent, I want a standardized escalation ticket when the bot fails, so that I can see the conversation history and core issue at a glance. | **Given** a customer asking for supervisor escalation, **When** the flow escalates, **Then** the bot generates a ticket with Category, Sentiment, and History. | High | `REQ-005`, `REQ-006` |

---

### 8. Assumptions & Constraints

*   **Assumption 1 (ASM-001):** The learner's testing queries include both standard resolution paths and adversarial attempts to bypass bot policies (jailbreaks).
*   **Constraint 1 (CON-001):** System response latency is not an issue since prompts are tested in the ChatGPT web interface.
*   **Constraint 2 (CON-002):** The prompt chain must be tested against simulated angry users to verify empathy modeling constraints.
*   **Constraint 3 (CON-003):** The chatbot documentation must clearly outline the system instructions to prevent accidental leaks of customer personal details (PII).
