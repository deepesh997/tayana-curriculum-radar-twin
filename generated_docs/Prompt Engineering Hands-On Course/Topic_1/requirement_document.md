# Requirement Document: Prompt Engineering Hands-On Course
## Topic 1: Introduction to ChatGPT & Prompting Basics

### 🗺️ Document Navigation
[Concept Guide](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt%20Engineering%20Hands-On%20Course/Topic_1/concept_guide.md) | **Requirement Document** | [Step-by-Step Implementation Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt%20Engineering%20Hands-On%20Course/Topic_1/implementation_plan.md) | [Test Plan](file:///c:/Users/user/Downloads/deepesh/content-requirements-generator%202/generated_docs/Prompt%20Engineering%20Hands-On%20Course/Topic_1/test_plan.md)

---

### 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | Requirement Document: Topic 1 - Introduction to ChatGPT & Prompting Basics |
| **Course** | Project 1 - Prompt Engineering Hands-On Course |
| **Target Audience** | Learner / Trainee |
| **Version** | 1.0 |
| **Status** | Approved |
| **Last Updated** | August 1, 2026 |

---

### 2. Objectives & Scope

#### 2.1 Course Objective
The main objective of this learning module is to guide learners through setting up their primary prompt engineering environment, navigating the user interface, understanding token limits, executing five basic text operations in **ChatGPT**, and establishing their portfolio delivery systems using **GitHub** and **Loom**.

#### 2.2 Learning Scope
*   **In Scope:**
    *   Registering for a free account on the OpenAI ChatGPT platform.
    *   Navigating the ChatGPT interface: managing settings, clearing thread history, and creating clean workspace contexts.
    *   Writing and executing **5 foundational prompts** covering core text operations:
        1. **Summarization Prompt:** Summarizing a text block into a concise list.
        2. **Information Extraction Prompt:** Extracting specific data (e.g. emails, dates) from unstructured paragraphs.
        3. **Formatting Conversion Prompt:** Converting paragraphs into Markdown lists or tables.
        4. **Text Editing Prompt:** Rewriting copy to change tone (e.g., casual to professional).
        5. **Constraint-Driven Prompt:** Limiting output length (e.g., under 50 words) or formatting structures.
    *   Creating a **Basic Prompt Log** markdown portfolio containing the input prompts and raw ChatGPT responses.
    *   Recording a **Loom video walkthrough** (minimum 1.5 minutes) introducing the learner, showing their account settings sidebar, and running one prompt live on screen.
    *   Publishing all deliverables to a public **GitHub Repository**.
*   **Out of Scope:**
    *   Designing advanced prompt structures (Role prompting, Few-Shot examples, RGCCO layout) which are covered in Lesson 2.
    *   Implementing prompt chains or self-reflecting loops (covered in Lesson 3).
    *   Paying for premium subscriptions or running developer APIs.

---

### 3. Target Audience Requirements (Pre-requisites)
To successfully complete this project, learners must have:
*   An active internet connection and access to a web browser.
*   A valid email address to complete OpenAI signup.
*   A free GitHub account.
*   A free Loom account (or screen recorder).

---

### 4. Functional Requirements

Below are the key functional requirements that the learner's project submission must satisfy.

| Requirement ID | Section | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| **REQ-001** | Account Registration | The learner shall register and access the free web interface of ChatGPT. | High |
| **REQ-002** | Foundational Tasks | The learner shall execute 5 direct-instruction prompts covering summarization, extraction, formatting, editing, and constraints. | High |
| **REQ-003** | Prompt Log File | The learner shall compile their 5 prompts and outputs into a markdown portfolio file. | High |
| **REQ-004** | GitHub Setup | The learner shall initialize a public GitHub repository to store their markdown deliverables. | High |
| **REQ-005** | Loom Introduction | The learner shall record a Loom video showing their active profile, introducing themselves, and demonstrating a live prompt execution. | High |

---

### 5. Technical Requirements

| ID | Technical Requirement | Details |
| :--- | :--- | :--- |
| **TR-001** | Repository Structure | The GitHub repository must be named `prompt-engineering-basics` and contain a root `README.md` and `basic_prompt_log.md`. |
| **TR-002** | Markdown Structure | The `basic_prompt_log.md` file must organize the 5 tasks using clean Markdown headers (H2, H3) and code blocks for raw prompt text. |
| **TR-003** | Link Accessibility | The GitHub link must be set to public and the Loom URL must have public sharing permissions active. |

---

### 6. Stakeholders and Personas

| Persona | Role | Need |
| :--- | :--- | :--- |
| **Learner / Trainee** | Student | Needs a clear setup process and simple tasks to gain confidence in using LLM web interfaces and writing direct instructions. |
| **Grading Assessor** | Course Instructor | Needs a quick, standardized way to verify that a student has set up their accounts, understands prompt variables, and knows how to push files to GitHub. |

---

### 7. User Stories

| ID | User Story | Acceptance Criteria | Priority | Linked Req |
| :--- | :--- | :--- | :--- | :--- |
| **US-001** | As a beginner prompt engineer, I want to learn the difference between conversational and direct instructions, so that I can draft concise, structured prompts. | **Given** a text block to summarize, **When** I use a direct command prompt, **Then** ChatGPT returns only the summary without conversational fluff. | High | `REQ-002` |
| **US-002** | As an assessor, I want a Loom video showing the student's profile sidebar, so that I can confirm the student is executing the prompts themselves. | **Given** a student submission, **When** I play the Loom video, **Then** I see the presenter's face, their ChatGPT sidebar, and a live prompt run. | High | `REQ-005` |

---

### 8. Assumptions & Constraints

*   **Assumption 1 (ASM-001):** The OpenAI ChatGPT free tier remains open to new registrations without requiring a paid subscription.
*   **Constraint 1 (CON-001):** Non-determinism means that if the grader runs the student's prompt, the text might vary slightly. Success is measured by prompt formatting and functional goal achievement.
*   **Constraint 2 (CON-002):** The student must use clean, public repositories to ensure external assessors can review the documents.
